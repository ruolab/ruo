"""Opt-in atomic motion props for host components."""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from collections.abc import Callable, Mapping, Sequence
from typing import Any

from ruo.css import STYLE_ALIASES, STYLE_FIELDS, Keyframe, Keyframes
from ruo.element import Element
from ruo.style import Style, replaceStyle

__all__ = [
    "AnimationControls",
    "LazyMotion",
    "MotionConfig",
    "MotionValue",
    "expandAnimate",
    "m",
    "motion",
    "motionComponent",
]

GeneratedKeyframes = list[tuple[str, Keyframes]]
Scalar = str | int | float

ANIMATION_DURATION = ".2s"
ANIMATION_TIMING = "ease"

_SHORTHAND_TRANSFORMS = (
    "x",
    "y",
    "z",
    "scale",
    "scaleX",
    "scaleY",
    "scaleZ",
    "rotate",
    "rotateX",
    "rotateY",
    "rotateZ",
    "skewX",
    "skewY",
)
_SHORTHAND_IDENTITY = {
    "x": 0,
    "y": 0,
    "z": 0,
    "scale": 1,
    "scaleX": 1,
    "scaleY": 1,
    "scaleZ": 1,
    "rotate": 0,
    "rotateX": 0,
    "rotateY": 0,
    "rotateZ": 0,
    "skewX": 0,
    "skewY": 0,
}
# Accepted motion-only keys; originZ needs a 3D renderer and is ignored.
_MOTION_ONLY_KEYS = frozenset({"transformPerspective", "originX", "originY", "originZ"})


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


def _valueFrames(value: Scalar | Sequence[Any]) -> list[Scalar]:
    if isinstance(value, Sequence) and not isinstance(value, str):
        return [_keyframeEntry(item, prop="value")[0] for item in value]
    return [value]


def _keyframeEntry(item: Any, *, prop: str) -> tuple[Scalar, float | None]:
    """(value, offset) for a scalar or an object keyframe."""
    if isinstance(item, Mapping):
        if "value" not in item:
            raise ValueError(f"animate[{prop!r}] keyframe object needs a 'value'")
        rawOffset = item.get("offset", item.get("at"))
        offset = None
        if rawOffset is not None:
            if not isinstance(rawOffset, (int, float)) or isinstance(rawOffset, bool):
                raise ValueError(f"animate[{prop!r}] keyframe offset must be a number")
            offset = float(rawOffset)
            if not 0.0 <= offset <= 1.0:
                raise ValueError(f"animate[{prop!r}] keyframe offset must be within 0..1")
        return item["value"], offset
    return item, None


def _validateTarget(value: Any, *, prop: str) -> None:
    if _isKeyframeArray(value):
        for item in value:
            frame, _offset = _keyframeEntry(item, prop=prop)
            _scalar(frame, prop=prop)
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
        case "z":
            return f"translateZ({_length(value)})"
        case "scale":
            return f"scale({value})"
        case "scaleX":
            return f"scaleX({value})"
        case "scaleY":
            return f"scaleY({value})"
        case "scaleZ":
            return f"scaleZ({value})"
        case "rotate":
            return f"rotate({_length(value, 'deg')})"
        case "rotateX":
            return f"rotateX({_length(value, 'deg')})"
        case "rotateY":
            return f"rotateY({_length(value, 'deg')})"
        case "rotateZ":
            return f"rotateZ({_length(value, 'deg')})"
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


def _arrayKeyframes(
    prop: str, values: Sequence[Any], transition: Mapping[str, Any] | None = None
) -> Keyframes:
    """Keyframes from scalars, ``{value, offset}`` objects or ``times`` stops."""
    entries = [_keyframeEntry(item, prop=prop) for item in values]
    rawTimes = (transition or {}).get("times")
    times: list[float] | None = None
    if isinstance(rawTimes, Sequence) and not isinstance(rawTimes, str):
        if len(rawTimes) != len(entries):
            raise ValueError(f"animate[{prop!r}] 'times' must have one entry per keyframe")
        try:
            times = [float(item) for item in rawTimes]
        except (TypeError, ValueError) as error:
            raise ValueError(f"animate[{prop!r}] 'times' must be numbers") from error
        if any(not 0.0 <= item <= 1.0 for item in times):
            raise ValueError(f"animate[{prop!r}] 'times' must be within 0..1")
        if any(left > right for left, right in itertools.pairwise(times)):
            raise ValueError(f"animate[{prop!r}] 'times' must be ascending")

    count = len(entries)
    offsets: list[float] = []
    for index, (_value, offset) in enumerate(entries):
        if times is not None:
            offsets.append(times[index])
        elif offset is not None:
            offsets.append(offset)
        else:
            offsets.append(0.0 if count == 1 else index / (count - 1))
    if offsets and offsets[0] > 0:
        offsets[0] = 0.0
    if offsets and offsets[-1] < 1:
        offsets[-1] = 1.0

    name = _name(
        prop,
        [[str(value), offset] for (value, _), offset in zip(entries, offsets, strict=True)],
    )
    frames = [
        Keyframe(offset=offset, declarations={prop: _scalar(value, prop=prop)})
        for (value, _entryOffset), offset in zip(entries, offsets, strict=True)
    ]
    if count == 1:
        frames.append(Keyframe(offset=1.0, declarations={prop: _scalar(entries[0][0], prop=prop)}))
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


def springSeries(start: float, end: float, config: Mapping[str, Any] | None = None) -> list[float]:
    """Sample a spring from *start* to *end* for imperative motion values."""
    return _springSeries(start, end, config or {})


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


def _transitionFor(transition: Mapping[str, Any], prop: str) -> dict[str, Any]:
    """Merge a per-property transition (``transition={"opacity": {...}}``)."""
    base = {name: value for name, value in transition.items() if not isinstance(value, Mapping)}
    nested = transition.get(prop)
    if nested is None:
        for alias in (STYLE_ALIASES.get(prop, prop), prop):
            if isinstance(transition.get(alias), Mapping):
                nested = transition[alias]
                break
    if isinstance(nested, Mapping):
        base.update(nested)
    return base


def _repeatCount(transition: Mapping[str, Any]) -> int | None:
    raw = transition.get("repeat", 0)
    if raw in ("infinite", "Infinity") or raw == float("inf"):
        return None
    try:
        return max(0, int(raw))
    except (TypeError, ValueError, OverflowError):
        return 0


def _withRepeatDelay(
    keyframes: Keyframes, transition: Mapping[str, Any]
) -> tuple[Keyframes, dict[str, Any]]:
    """Expand finite repeats with a ``repeatDelay`` gap into one long timeline."""
    repeat = _repeatCount(transition)
    delay = _seconds(transition.get("repeatDelay"), 0.0)
    duration = _duration(transition)
    if repeat is None or repeat <= 0 or delay <= 0 or duration <= 0:
        return keyframes, dict(transition)
    total = repeat + 1
    cycle = duration + delay
    span = cycle * total
    frames: list[Keyframe] = []
    last = keyframes.frames[-1].declarations
    for index in range(total):
        base = index * cycle
        for frame in keyframes.frames:
            frames.append(Keyframe((base + frame.offset * duration) / span, frame.declarations))
        if index < total - 1:
            frames.append(Keyframe((base + duration) / span, last))
    updated = dict(transition)
    updated["duration"] = span
    updated["repeat"] = 0
    updated["repeatDelay"] = 0
    updated.setdefault("fill", "both")
    return Keyframes(f"{keyframes.name}-repeat", tuple(frames)), updated


def _interactionTargets(mapping: Mapping[str, Any], base: Style) -> dict[str, Any]:
    """Style fields of a while* gesture mapping, merging transform shorthands."""
    targets: dict[str, Any] = {}
    additions: list[str] = []
    for rawName, value in mapping.items():
        if not isinstance(rawName, str) or rawName == "transition":
            continue
        prop = STYLE_ALIASES.get(rawName, rawName)
        if prop in _SHORTHAND_TRANSFORMS:
            _scalar(value, prop=prop)
            additions.append(_shorthand(prop, value))
        elif prop in STYLE_FIELDS:
            targets[prop] = value
    if additions:
        targets["transform"] = _joinTransform(base.transform, additions)
    return targets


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
    configTransition = result.pop("_motionConfigTransition", None)
    configReduced = result.pop("_motionConfigReduced", None)
    rawAnimate = result.pop("animate", None)
    if isinstance(rawAnimate, AnimationControls):
        rawAnimate = rawAnimate.current
    rawExit = result.pop("exit", None)
    rawInitial = result.pop("initial", None)
    rawVariants = result.pop("variants", None)
    transition = _motionTransition(result)
    if isinstance(configTransition, Mapping):
        transition = {**configTransition, **transition}
    if configReduced is not None:
        reducedMotion = bool(configReduced)
    if rawAnimate is None:
        if rawExit is None:
            return result, []
        rawAnimate = {}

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
    if rawAnimate == {} and rawExit is None:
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
    origins: dict[str, Any] = {}
    for rawName, value in rawAnimate.items():
        if not isinstance(rawName, str):
            raise ValueError("animate keys must be strings")
        prop = STYLE_ALIASES.get(rawName, rawName)
        if prop == "transformPerspective":
            _validateTarget(value, prop=prop)
            targets["perspective"] = value
            continue
        if prop in ("originX", "originY", "originZ"):
            _validateTarget(value, prop=prop)
            if prop != "originZ":  # originZ only matters for 3D transforms
                origins[prop] = value
            continue
        if prop not in STYLE_FIELDS and prop not in _SHORTHAND_TRANSFORMS:
            raise ValueError(f"unsupported animate key {rawName!r}; expected a Ruo style field")
        _validateTarget(value, prop=prop)
        targets[prop] = value

    if origins:
        baseOrigin = targets.get("transformOrigin")
        if not isinstance(baseOrigin, str):
            baseOrigin = getattr(originalStyle, "transformOrigin", None)
        tokens = str(baseOrigin or "50% 50%").split()
        while len(tokens) < 2:
            tokens.append("50%")
        for index, name in ((0, "originX"), (1, "originY")):
            if name in origins:
                raw = origins[name]
                tokens[index] = f"{raw}%" if isinstance(raw, (int, float)) else str(raw)
        targets["transformOrigin"] = " ".join(tokens)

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

    arrayTargets: dict[str, Sequence[Any]] = {}
    for prop, value in targets.items():
        if _isKeyframeArray(value):
            arrayTargets[prop] = value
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

    baseStyle = (
        outputStyle
        if isinstance(outputStyle, Style)
        else Style(**{name: value for name, value in outputStyle.items() if name in STYLE_FIELDS})
    )
    for whileName, propName in (
        ("whileHover", "_whileHoverStyle"),
        ("whileTap", "_whileTapStyle"),
        ("whileFocus", "_whileFocusStyle"),
        ("whileDrag", "_whileDragStyle"),
    ):
        rawWhile = result.pop(whileName, None)
        if rawWhile is None:
            continue
        whileMapping: dict[str, Any]
        if isinstance(rawWhile, str) or (
            _isKeyframeArray(rawWhile) and all(isinstance(item, str) for item in rawWhile)
        ):
            whileMapping, _ = _resolveVariant(rawWhile, variants)
        elif isinstance(rawWhile, Mapping):
            whileMapping = dict(rawWhile)
        else:
            raise ValueError(f"{whileName} must be a mapping or a variant name")
        interaction = _interactionTargets(whileMapping, baseStyle)
        if interaction:
            result[propName] = replaceStyle(baseStyle, **interaction)

    exitGenerated: GeneratedKeyframes = []
    if not reducedMotion and keyframesSupported and rawExit is not None:
        exitStyle, exitGenerated = _exitExpansion(
            rawExit, outputStyle, baseStyle, variants, transition, currentStyle
        )
        if exitStyle is not None:
            result["_exitStyle"] = exitStyle
            result["_exitDuration"] = _duration(transition)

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

    groups: dict[tuple[tuple[str, str], ...], tuple[dict[str, Any], dict[str, Any]]] = {}
    for prop, target in simpleTargets.items():
        propTransition = _transitionFor(transition, prop)
        signature = tuple(sorted((key, str(value)) for key, value in propTransition.items()))
        if signature not in groups:
            groups[signature] = (propTransition, {})
        groups[signature][1][prop] = target

    for groupTransition, groupTargets in groups.values():
        name = _name("multi", groupTargets)
        fromDeclarations: dict[str, str] = {}
        toDeclarations: dict[str, str] = {}
        for prop, target in groupTargets.items():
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
        keyframes, groupTransition = _withRepeatDelay(keyframes, groupTransition)
        generated.append((keyframes.name, keyframes))
        animationNames.append(_animationValue(keyframes.name, groupTransition))

    for prop, values in arrayTargets.items():
        propTransition = _transitionFor(transition, prop)
        keyframes = _arrayKeyframes(prop, values, propTransition)
        keyframes, propTransition = _withRepeatDelay(keyframes, propTransition)
        generated.append((keyframes.name, keyframes))
        animationNames.append(_animationValue(keyframes.name, propTransition))

    for prop, start, end in springTargets:
        propTransition = _transitionFor(transition, prop)
        keyframes = _springKeyframes(prop, start, end, propTransition)
        keyframes, propTransition = _withRepeatDelay(keyframes, propTransition)
        generated.append((keyframes.name, keyframes))
        animationNames.append(_animationValue(keyframes.name, propTransition, springSampled=True))

    if animationNames:
        animationValue = ", ".join(animationNames)
        if isinstance(style, Style):
            result["style"] = replaceStyle(outputStyle, animation=animationValue)
        elif isinstance(style, Mapping):
            result["style"] = {**outputStyle, "animation": animationValue}
        else:
            result["style"] = {**outputStyle, "animation": animationValue}
    generated.extend(exitGenerated)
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


class MotionValue[T]:
    """A subscribable value that does not re-render on its own."""

    __slots__ = ("_destroyed", "_listeners", "_value")

    def __init__(self, value: T) -> None:
        self._value = value
        self._listeners: list[Callable[[T], None]] = []
        self._destroyed = False

    @property
    def value(self) -> T:
        return self._value

    def get(self) -> T:
        return self._value

    def set(self, value: T) -> None:
        if self._destroyed or value == self._value:
            return
        self._value = value
        for listener in list(self._listeners):
            listener(value)

    def update(self, updater: Callable[[T], T]) -> None:
        self.set(updater(self._value))

    def subscribe(self, listener: Callable[[T], None]) -> Callable[[], None]:
        if self._destroyed:
            return lambda: None
        self._listeners.append(listener)

        def unsubscribe() -> None:
            if listener in self._listeners:
                self._listeners.remove(listener)

        return unsubscribe

    def on(self, event: str, listener: Callable[[T], None]) -> Callable[[], None]:
        return self.subscribe(listener) if event == "change" else (lambda: None)

    def destroy(self) -> None:
        self._listeners.clear()
        self._destroyed = True

    def __repr__(self) -> str:
        return f"MotionValue({self._value!r})"


class AnimationControls:
    """Imperative controller for ``animate={controls}``."""

    def __init__(self) -> None:
        self.current: Mapping[str, Any] | str = {}
        self._listeners: list[Callable[[], None]] = []

    def subscribe(self, listener: Callable[[], None]) -> Callable[[], None]:
        self._listeners.append(listener)

        def unsubscribe() -> None:
            if listener in self._listeners:
                self._listeners.remove(listener)

        return unsubscribe

    def start(self, definition: Mapping[str, Any] | str) -> None:
        self.current = definition
        for listener in list(self._listeners):
            listener()

    def set(self, definition: Mapping[str, Any] | str) -> None:
        self.start(definition)

    def stop(self) -> None:
        self.current = {}
        for listener in list(self._listeners):
            listener()


def LazyMotion(children: Any = (), **_props: Any) -> Any:
    """Compatibility wrapper: motion features are always available here."""
    return children


def _withMotionConfig(value: Any, transition: Any, reducedMotion: Any) -> Any:
    if isinstance(value, Element):
        props = dict(value.props)
        if transition is not None:
            props.setdefault("_motionConfigTransition", transition)
        if reducedMotion is not None:
            props.setdefault("_motionConfigReduced", reducedMotion)
        return Element(
            value.type,
            props,
            _withMotionConfig(value.children, transition, reducedMotion),
        )
    if isinstance(value, Sequence) and not isinstance(value, str):
        return [_withMotionConfig(item, transition, reducedMotion) for item in value]
    return value


def MotionConfig(
    children: Any = (),
    transition: Mapping[str, Any] | None = None,
    reducedMotion: bool | str | None = None,
) -> Any:
    """Provide default motion ``transition`` / ``reducedMotion`` to a subtree."""
    return _withMotionConfig(
        children,
        dict(transition) if isinstance(transition, Mapping) else transition,
        reducedMotion,
    )


def _exitExpansion(
    rawExit: Any,
    outputStyle: Any,
    baseStyle: Style,
    variants: Mapping[str, Any],
    transition: Mapping[str, Any],
    currentStyle: Style | None,
) -> tuple[Style | None, GeneratedKeyframes]:
    """Style and keyframes of an ``exit`` prop, starting from the current look."""
    if isinstance(rawExit, str) or (
        _isKeyframeArray(rawExit) and all(isinstance(item, str) for item in rawExit)
    ):
        mapping, _ = _resolveVariant(rawExit, variants)
    elif isinstance(rawExit, Mapping):
        mapping = dict(rawExit)
    else:
        raise ValueError("exit must be a mapping or a variant name")
    if not mapping:
        return None, []
    exitProps, exitKeyframes = expandAnimate(
        {"animate": mapping, "style": outputStyle, "transition": dict(transition)},
        currentStyle=currentStyle or baseStyle,
        mounted=False,
        keyframesSupported=True,
    )
    style = exitProps.get("style")
    return (style if isinstance(style, Style) else None), exitKeyframes
