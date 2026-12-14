"""Tests for transform keyframe interpolation."""

from __future__ import annotations

from ruo_skia import _interpolatedValue


def test_atomic_transform_shorthands_interpolate() -> None:
    start = (
        "translateX(0px) translateY(0px) scaleX(1) scaleY(1) "
        "scaleX(1) scaleY(1) rotate(0deg) skewX(0deg) skewY(0deg)"
    )
    end = (
        "translateX(10px) translateY(20px) scaleX(2) scaleY(2) "
        "scaleX(1) scaleY(1) rotate(90deg) skewX(10deg) skewY(20deg)"
    )
    result = _interpolatedValue(start, end, 0.5)
    assert "translateX(5px)" in result
    assert "translateY(10px)" in result
    assert "scaleX(1.5)" in result
    assert "scaleY(1.5)" in result
    assert "rotate(45deg)" in result
    assert "skewX(5deg)" in result
    assert "skewY(10deg)" in result


def test_translate_axis_matching_does_not_duplicate_output() -> None:
    result = _interpolatedValue(
        "translateX(0px) translateY(0px)",
        "translateX(10px) translateY(10px)",
        0.5,
    )
    assert result.count("translateX(") == 1
    assert result.count("translateY(") == 1
    assert result.count("translate(") == 0
