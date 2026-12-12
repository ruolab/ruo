"""Opt-in atomic motion props for host components."""

from __future__ import annotations

import hashlib
import json
import math
from collections.abc import Mapping, Sequence
from typing import Any

from ruo.css import STYLE_ALIASES, STYLE_FIELDS, Keyframe, Keyframes
from ruo.style import Style, replaceStyle

__all__ = ["expandAnimate", "m", "motion", "motionComponent"]

GeneratedKeyframes = list[tuple[str, Keyframes]]
Scalar = str | int | float

ANIMATION_DURATION = ".2s"
ANIMATION_TIMING = "ease"

_SHORTHAND_TRANSFORMS = (
    "x",
    "y",
    "scale",
    "scaleX",
    "scaleY",
    "rotate",
    "skewX",
    "skewY",
)
_SHORTHAND_IDENTITY = {
    "x": 0,
    "y": 0,
    "scale": 1,
    "scaleX": 1,
    "scaleY": 1,
    "rotate": 0,
    "skewX": 0,
    "skewY": 0,
}


def _scalar(value: Any, *, prop: str) -> str:
    if value is None or isinstance(value, bool):
        raise ValueError(f"animate[{prop!r}] must be a string or number, got {value!r}")
    if isinstance(value, str):
        return value
    if isinstance(value, (int, float)):
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"animate[{prop!r}] must be finite, got {value!r}")
        return str(value)
    raise ValueError(f"animate[{prop!r}] must be a string or number, got {value!r}")


def _isKeyframeArray(value: Any) -> bool:
    return isinstance(value, Sequence) and not isinstance(value, str) and bool(value)


def _valueFrames(value: Scalar | Sequence[Scalar]) -> list[Scalar]:
    if isinstance(value, Sequence) and not isinstance(value, str):
        return list(value)
    return [value]


def _validateTarget(value: Any, *, prop: str) -> None:
    if _isKeyframeArray(value):
        frames = list(value)
        for item in frames:
            _scalar(item, prop=prop)
        return
    _scalar(value, prop=prop)


def _isNumber(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _length(value: Scalar, unit: str = "px") -> str:
    if isinstance(value, str):
        return value
    return f"{value}{unit}"


def _shorthand(name: str, value: Scalar) -> str:
    match name:
        case "x":
            return f"translateX({_length(value)})"
        case "y":
            return f"translateY({_length(value)})"
        case "scale":
            return f"scale({value})"
        case "scaleX":
            return f"scaleX({value})"
        case "scaleY":
            return f"scaleY({value})"
        case "rotate":
            return f"rotate({_length(value, 'deg')})"
        case "skewX":
            return f"skewX({_length(value, 'deg')})"
        case "skewY":
            return f"skewY({_length(value, 'deg')})"
        case _:  # pragma: no cover
            raise ValueError(name)


def _transformText(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, Sequence):
        pieces: list[str] = []
        for item in value:
            if isinstance(item, str):
                pieces.append(item.strip())
            elif isinstance(item, Sequence) and len(item) == 2:
                pieces.append(f"{item[0]}({item[1]})")
            else:
                pieces.append(str(item))
        return " ".join(piece for piece in pieces if piece)
    return str(value).strip()


def _originalTransform(style: Style | Mapping[str, Any] | None) -> str:
    if style is None:
        return ""
    if isinstance(style, Style):
        return _transformText(style.transform)
    return _transformText(style.get("transform"))


def _joinTransform(original: Scalar | Sequence[Any] | None, additions: Sequence[str]) -> str:
    pieces = [_transformText(original), *(piece for piece in additions if piece)]
    return " ".join(piece for piece in pieces if piece)


def _resolveVariant(
    value: Any, variants: Mapping[str, Any]
) -> tuple[dict[str, Any], dict[str, Any]]:
    if isinstance(value, str):
        names = [value]
    elif _isKeyframeArray(value) and all(isinstance(item, str) for item in value):
        names = list(value)
    else:
        return {}, {}

    merged: dict[str, Any] = {}
    transition: dict[str, Any] = {}
    for name in names:
        if name not in variants:
            raise ValueError(f"unknown variant {name!r}")
        rawVariant = variants[name]
        if callable(rawVariant):
            rawVariant = rawVariant()
        if not isinstance(rawVariant, Mapping):
            raise ValueError(f"variant {name!r} must be a mapping")
        variantTransition = rawVariant.get("transition")
        if isinstance(variantTransition, Mapping):
            transition.update(variantTransition)
        merged.update(rawVariant)
    merged.pop("transition", None)
    return merged, transition


def _motionTransition(result: dict[str, Any]) -> dict[str, Any]:
    motionTransition = result.pop("motionTransition", None)
    transitionProp = result.get("transition")
    transition = dict(transitionProp) if isinstance(transitionProp, Mapping) else {}
    if isinstance(transitionProp, Mapping):
        result.pop("transition")
    if isinstance(motionTransition, Mapping):
        transition.update(motionTransition)
    return transition


def _seconds(value: Any, default: float = 0.2) -> float:
    if value is None:
        return default
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return max(0.0, float(value))
    if isinstance(value, str):
        text = value.strip().lower()
        try:
            if text.endswith("ms"):
                return max(0.0, float(text[:-2]) / 1000.0)
            if text.endswith("s"):
                return max(0.0, float(text[:-1]))
            return max(0.0, float(text))
        except ValueError:
            return default
    return default


def _duration(transition: Mapping[str, Any], default: float = 0.2) -> float:
    return _seconds(transition.get("duration"), default)


def _delay(transition: Mapping[str, Any]) -> float:
    return _seconds(transition.get("delay"), 0.0)


def _ease(transition: Mapping[str, Any]) -> str:
    raw = transition.get("ease", ANIMATION_TIMING)
    aliases = {
        "easeIn": "ease-in",
        "easeOut": "ease-out",
        "easeInOut": "ease-in-out",
        "ease-in-out": "ease-in-out",
        "linear": "linear",
        "ease": "ease",
    }
    if isinstance(raw, Sequence) and not isinstance(raw, str):
        if len(raw) == 4 and all(isinstance(item, (int, float)) for item in raw):
            return "cubic-bezier(" + ",".join(str(item) for item in raw) + ")"
        return ANIMATION_TIMING
    if isinstance(raw, str):
        return aliases.get(raw, raw)
    return ANIMATION_TIMING


def _repeat(transition: Mapping[str, Any]) -> str:
    raw = transition.get("repeat", 0)
    if raw == "infinite" or raw == "Infinity" or raw == float("inf"):
        return "infinite"
    try:
        return str(max(0, int(raw)) + 1)
    except (TypeError, ValueError, OverflowError):
        return "1"


def _direction(transition: Mapping[str, Any]) -> str:
    raw = transition.get("repeatType", transition.get("direction", "loop"))
    return {
        "loop": "normal",
        "mirror": "alternate",
        "reverse": "reverse",
        "normal": "normal",
        "alternate": "alternate",
        "alternate-reverse": "alternate-reverse",
    }.get(str(raw), "normal")


def _animationValue(
    name: str, transition: Mapping[str, Any], *, springSampled: bool = False
) -> str:
    defaultDuration = 0.5 if springSampled else _seconds(ANIMATION_DURATION, 0.2)
    duration = _duration(transition, defaultDuration)
    parts = [name, f"{duration}s", "linear" if springSampled else _ease(transition)]
    delay = _delay(transition)
    if delay:
        parts.append(f"{delay}s")
    repeat = _repeat(transition)
    if repeat != "1":
        parts.extend([repeat, _direction(transition)])
    parts.append(str(transition.get("fill", "both")))
    return " ".join(parts)


def _name(prop: str, payload: Any) -> str:
    digest = hashlib.sha256(
        json.dumps({"prop": prop, "payload": payload}, sort_keys=True, default=str).encode("utf-8")
    ).hexdigest()[:16]
    return f"ruo-animate-{digest}"


def _arrayKeyframes(prop: str, values: Sequence[Scalar]) -> Keyframes:
    name = _name(prop, list(values))
    count = len(values)
    frames = [
        Keyframe(
            offset=0.0 if count == 1 else index / (count - 1),
            declarations={prop: _scalar(value, prop=prop)},
        )
        for index, value in enumerate(values)
    ]
    if count == 1:
        frames.append(Keyframe(offset=1.0, declarations={prop: _scalar(values[0], prop=prop)}))
    return Keyframes(name, tuple(frames))


def _springSeries(
    start: float, end: float, transition: Mapping[str, Any], *, samples: int = 60
) -> list[float]:
    if start == end:
        return [start, end]
    duration = _duration(transition, 0.5) or 0.5
    stiffness = max(0.0, float(transition.get("stiffness", 100)))
    damping = max(0.0, float(transition.get("damping", 10)))
    mass = max(0.0001, float(transition.get("mass", 1)))
    velocity = float(transition.get("velocity", 0))
    if transition.get("bounce") is not None:
        bounce = max(0.0, min(1.0, float(transition["bounce"])))
        stiffness = float(transition.get("stiffness", 100 + 50 * bounce))
        damping = float(transition.get("damping", max(1.0, 18 * (1.0 - bounce))))
    value = start
    speed = velocity
    step = duration / samples
    output = [value]
    for _ in range(samples):
        acceleration = (-stiffness * (value - end) - damping * speed) / mass
        speed += acceleration * step
        value += speed * step
        output.append(value)
    output[-1] = end
    return output


def _springKeyframes(
    prop: str, start: float, end: float, transition: Mapping[str, Any]
) -> Keyframes:
    name = _name(prop, {"spring": [start, end], "transition": dict(transition)})
    series = _springSeries(start, end, transition)
    count = len(series)
    return Keyframes(
        name,
        tuple(
            Keyframe(offset=index / (count - 1), declarations={prop: str(value)})
            for index, value in enumerate(series)
        ),
    )


def _startingValue(prop: str, target: Any, current: Any, initial: Mapping[str, Any]) -> Any:
    if prop in initial:
        return initial[prop]
    if current is not None:
        return current
    if prop == "opacity":
        return 1
    return _valueFrames(target)[0]


def expandAnimate(
    props: Mapping[str, Any],
    *,
    currentStyle: Style | None = None,
    mounted: bool = False,
    keyframesSupported: bool = True,
    reducedMotion: bool = False,
) -> tuple[dict[str, Any], GeneratedKeyframes]:
    """Expand ``animate`` into generated per-property atomic keyframes."""
    result = dict(props)
    rawAnimate = result.pop("animate", None)
    rawInitial = result.pop("initial", None)
    rawVariants = result.pop("variants", None)
    transition = _motionTransition(result)
    if rawAnimate is None:
        return result, []

    variants = rawVariants if isinstance(rawVariants, Mapping) else {}
    variantTransition: dict[str, Any] = {}
    animateWasVariant = isinstance(rawAnimate, str) or (
        _isKeyframeArray(rawAnimate) and all(isinstance(item, str) for item in rawAnimate)
    )
    if animateWasVariant:
        rawAnimate, variantTransition = _resolveVariant(rawAnimate, variants)
        transition = {**variantTransition, **transition}
    if not isinstance(rawAnimate, Mapping):
        raise ValueError("animate must be a mapping, variant name, or list of variant names")
    if rawAnimate == {}:
        return result, []

    initialMapping: Mapping[str, Any] = {}
    if mounted:
        if rawInitial is None or rawInitial is False:
            initialMapping = {}
        elif isinstance(rawInitial, str) or (
            _isKeyframeArray(rawInitial) and all(isinstance(item, str) for item in rawInitial)
        ):
            initialMapping, initialTransition = _resolveVariant(rawInitial, variants)
            transition = {**initialTransition, **transition}
        elif isinstance(rawInitial, Mapping):
            initialMapping = rawInitial
        else:
            raise ValueError("initial must be a mapping, variant name, list of variants, or false")

    style = result.get("style")
    if style is None:
        originalStyle: Style | Mapping[str, Any] | None = None
    elif isinstance(style, (Style, Mapping)):
        originalStyle = style
    else:
        raise TypeError("style must be a Style, a mapping, or None")

    targets: dict[str, Any] = {}
    for rawName, value in rawAnimate.items():
        if not isinstance(rawName, str):
            raise ValueError("animate keys must be strings")
        prop = STYLE_ALIASES.get(rawName, rawName)
        if prop not in STYLE_FIELDS and prop not in _SHORTHAND_TRANSFORMS:
            raise ValueError(f"unsupported animate key {rawName!r}; expected a Ruo style field")
        _validateTarget(value, prop=prop)
        targets[prop] = value

    shorthands: dict[str, Scalar] = {}
    for name in _SHORTHAND_TRANSFORMS:
        if name in targets:
            value = targets.pop(name)
            if _isKeyframeArray(value):
                raise ValueError(
                    f"keyframes arrays for transform shorthand {name!r} are not supported"
                )
            shorthands[name] = value

    originalTransform = _originalTransform(originalStyle)
    if shorthands or "transform" in targets:
        transformBase = targets.pop("transform", originalTransform)
        if _isKeyframeArray(transformBase):
            raise ValueError("transform keyframes cannot be combined with transform shorthands")
        additions = [
            _shorthand(name, shorthands[name])
            for name in _SHORTHAND_TRANSFORMS
            if name in shorthands
        ]
        targets["transform"] = _joinTransform(transformBase, additions)

        initialShorthands = {
            name: initialMapping.get(name, _SHORTHAND_IDENTITY[name]) for name in shorthands
        }
        for name, value in initialShorthands.items():
            _scalar(value, prop=name)
        initialTransformBase = initialMapping.get("transform", originalTransform)
        initialMapping = {
            **initialMapping,
            "transform": _joinTransform(
                initialTransformBase,
                [
                    _shorthand(name, initialShorthands[name])
                    for name in _SHORTHAND_TRANSFORMS
                    if name in shorthands
                ],
            ),
        }

    arrayTargets: dict[str, list[Scalar]] = {}
    for prop, value in targets.items():
        if _isKeyframeArray(value):
            arrayTargets[prop] = _valueFrames(value)
    scalarTargets = {prop: value for prop, value in targets.items() if prop not in arrayTargets}
    outputTargets = {
        prop: _valueFrames(value)[-1] if prop in arrayTargets else value
        for prop, value in targets.items()
    }

    if style is None:
        outputStyle: Any = dict(outputTargets)
    elif isinstance(style, Style):
        outputStyle = replaceStyle(style, **outputTargets)
    elif isinstance(style, Mapping):
        outputStyle = {**style, **outputTargets}
    else:  # pragma: no cover
        outputStyle = style
    result["style"] = outputStyle

    if reducedMotion or not keyframesSupported or not targets:
        return result, []

    generated: GeneratedKeyframes = []
    animationNames: list[str] = []

    spring = transition.get("type") == "spring" or transition.get("spring") is True
    simpleTargets: dict[str, Any] = {}
    springTargets: list[tuple[str, float, float]] = []
    for prop, target in scalarTargets.items():
        if spring:
            currentValue = getattr(currentStyle, prop, None) if currentStyle is not None else None
            startValue = _startingValue(
                prop, target, currentValue, initialMapping if mounted else {}
            )
            if _isNumber(startValue) and _isNumber(target):
                springTargets.append((prop, float(startValue), float(target)))
                continue
        simpleTargets[prop] = target

    if simpleTargets:
        name = _name("multi", simpleTargets)
        fromDeclarations: dict[str, str] = {}
        toDeclarations: dict[str, str] = {}
        for prop, target in simpleTargets.items():
            currentValue = getattr(currentStyle, prop, None) if currentStyle is not None else None
            startValue = _startingValue(
                prop, target, currentValue, initialMapping if mounted else {}
            )
            fromDeclarations[prop] = _scalar(startValue, prop=prop)
            toDeclarations[prop] = _scalar(target, prop=prop)
        keyframes = Keyframes(
            name,
            (
                Keyframe(offset=0.0, declarations=fromDeclarations),
                Keyframe(offset=1.0, declarations=toDeclarations),
            ),
        )
        generated.append((name, keyframes))
        animationNames.append(_animationValue(name, transition))

    for prop, values in arrayTargets.items():
        keyframes = _arrayKeyframes(prop, values)
        generated.append((keyframes.name, keyframes))
        animationNames.append(_animationValue(keyframes.name, transition))

    for prop, start, end in springTargets:
        keyframes = _springKeyframes(prop, start, end, transition)
        generated.append((keyframes.name, keyframes))
        animationNames.append(_animationValue(keyframes.name, transition, springSampled=True))

    if animationNames:
        animationValue = ", ".join(animationNames)
        if isinstance(style, Style):
            result["style"] = replaceStyle(outputStyle, animation=animationValue)
        elif isinstance(style, Mapping):
            result["style"] = {**outputStyle, "animation": animationValue}
        else:
            result["style"] = {**outputStyle, "animation": animationValue}
    return result, generated


class MotionFactory:
    """Factory for motion host components; ``motion.View`` uses Ruo host kinds."""

    def __call__(self, component: Any) -> Any:
        return component

    def __getattr__(self, name: str) -> Any:
        from ruo.element import HostComponent

        return HostComponent(name)


motion = MotionFactory()
m = motion


def motionComponent(component: Any) -> Any:
    """Return *component*; custom components must accept and forward motion props."""
    return component
