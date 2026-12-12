"""Opt-in atomic motion props for host components."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from typing import Any

from ruo.css import STYLE_ALIASES, STYLE_FIELDS, Keyframe, Keyframes
from ruo.style import Style, replaceStyle

__all__ = ["expandAnimate"]

GeneratedKeyframes = list[tuple[str, Keyframes]]

ANIMATION_DURATION = ".2s"
ANIMATION_TIMING = "ease"


def _keyframeValue(value: Any, *, prop: str) -> str:
    if value is None or isinstance(value, bool):
        raise ValueError(f"animate[{prop!r}] must be a string or number, got {value!r}")
    if isinstance(value, str):
        return value
    if isinstance(value, (int, float)):
        return str(value)
    raise ValueError(f"animate[{prop!r}] must be a string or number, got {value!r}")


def _startingValue(prop: str, target: Any, current: Any) -> Any:
    if current is not None:
        return current
    if prop == "opacity":
        return 1
    return target


def expandAnimate(
    props: Mapping[str, Any],
    *,
    currentStyle: Style | None = None,
    mounted: bool = False,
    keyframesSupported: bool = True,
) -> tuple[dict[str, Any], GeneratedKeyframes]:
    """Expand ``animate`` into a generated one-shot keyframes animation.

    ``animate`` is opt-in. Values are targets for existing Ruo ``Style`` fields
    (or CSS aliases). The targets are always merged into ``style`` so renderers
    reach the final state; renderers exposing ``defineKeyframes`` also receive
    a short generated ``.2s ease both`` animation. ``initial`` may provide
    explicit starting values on mount.
    """
    result = dict(props)
    rawAnimate = result.pop("animate", None)
    rawInitial = result.pop("initial", None)
    if rawAnimate is None:
        return result, []
    if not isinstance(rawAnimate, Mapping):
        raise ValueError("animate must be a mapping of style property names to targets")
    if rawAnimate == {}:
        return result, []
    if rawInitial is not None and not isinstance(rawInitial, Mapping):
        raise ValueError("initial must be a mapping of style property names to values")

    targets: dict[str, Any] = {}
    for rawName, value in rawAnimate.items():
        if not isinstance(rawName, str):
            raise ValueError("animate keys must be strings")
        prop = STYLE_ALIASES.get(rawName, rawName)
        if prop not in STYLE_FIELDS:
            raise ValueError(f"unsupported animate key {rawName!r}; expected a Ruo style field")
        _keyframeValue(value, prop=prop)
        targets[prop] = value

    initialTargets: dict[str, Any] = {}
    if mounted and isinstance(rawInitial, Mapping):
        for rawName, value in rawInitial.items():
            if isinstance(rawName, str):
                prop = STYLE_ALIASES.get(rawName, rawName)
                if prop in targets:
                    initialTargets[prop] = value

    fromDeclarations: dict[str, str] = {}
    toDeclarations: dict[str, str] = {}
    for prop, target in targets.items():
        currentValue = getattr(currentStyle, prop, None) if currentStyle is not None else None
        startValue = initialTargets.get(prop, _startingValue(prop, target, currentValue))
        fromDeclarations[prop] = _keyframeValue(startValue, prop=prop)
        toDeclarations[prop] = _keyframeValue(target, prop=prop)

    digest = hashlib.sha256(
        json.dumps(toDeclarations, sort_keys=True, default=str).encode("utf-8")
    ).hexdigest()[:16]
    name = f"ruo-animate-{digest}"

    style = result.get("style")
    if style is None:
        outputStyle: Any = dict(targets)
    elif isinstance(style, Style):
        outputStyle = replaceStyle(style, **targets)
    elif isinstance(style, Mapping):
        outputStyle = {**style, **targets}
    else:
        raise TypeError("style must be a Style, a mapping, or None")

    if not keyframesSupported:
        result["style"] = outputStyle
        return result, []

    animationValue = f"{name} {ANIMATION_DURATION} {ANIMATION_TIMING} both"
    if isinstance(style, Style):
        result["style"] = replaceStyle(outputStyle, animation=animationValue)
    elif isinstance(style, Mapping):
        result["style"] = {**outputStyle, "animation": animationValue}
    else:  # pragma: no cover - checked above
        result["style"] = {**outputStyle, "animation": animationValue}

    keyframes = Keyframes(
        name,
        (
            Keyframe(offset=0.0, declarations=fromDeclarations),
            Keyframe(offset=1.0, declarations=toDeclarations),
        ),
    )
    return result, [(name, keyframes)]
