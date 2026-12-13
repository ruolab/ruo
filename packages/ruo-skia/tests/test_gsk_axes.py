from __future__ import annotations

from ruo_skia.gsk import _touchAxes


def test_touch_axes_pressure_maps_to_force() -> None:
    assert _touchAxes({"pressure": 0.8}) == {"force": 0.8}
    assert _touchAxes({"PRESSURE": 0.25}) == {"force": 0.25}


def test_touch_axes_rotation_maps_to_rotation() -> None:
    assert _touchAxes({"rotation": 45.0}) == {"rotation": 45.0}
    assert _touchAxes({"ROTATION": -10.0}) == {"rotation": -10.0}


def test_touch_axes_radius_fills_both_radii() -> None:
    assert _touchAxes({"radius": 3.0}) == {"radiusX": 3.0, "radiusY": 3.0}
    assert _touchAxes({"RADIUS": 2.0}) == {"radiusX": 2.0, "radiusY": 2.0}


def test_touch_axes_radius_x_and_y_are_independent() -> None:
    assert _touchAxes({"radiusX": 2.0}) == {"radiusX": 2.0}
    assert _touchAxes({"radiusy": 4.0}) == {"radiusY": 4.0}
    # An explicit per-axis radius wins over the single-radius fallback.
    assert _touchAxes({"radius": 1.0, "radiusX": 3.0}) == {"radiusX": 3.0, "radiusY": 1.0}


def test_touch_axes_accepts_enum_like_identifiers() -> None:
    class FakeAxis:
        name = "RADIUS"

    assert _touchAxes({FakeAxis(): 5.0}) == {"radiusX": 5.0, "radiusY": 5.0}


def test_touch_axes_ignores_unrelated_axes() -> None:
    assert _touchAxes({"x": 10.0, "y": 20.0, "wheel": 1.0}) == {}


def test_touch_axes_absence_keeps_zero_defaults() -> None:
    axes = _touchAxes({})
    assert axes == {}
    assert axes.get("rotation", 0.0) == 0.0
    assert axes.get("radiusX", 0.0) == 0.0
    assert axes.get("radiusY", 0.0) == 0.0
