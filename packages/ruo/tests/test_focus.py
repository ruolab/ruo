"""Tests for the modal focus scope."""

from ruo.focus import FocusScope


def test_activate_remembers_the_previous_focus() -> None:
    scope: FocusScope[str] = FocusScope()

    assert scope.activate(["a", "b"], current="z") == "a"
    assert scope.restore() == "z"
    assert scope.restore() is None


def test_move_wraps_around() -> None:
    scope: FocusScope[str] = FocusScope()
    scope.activate(["a", "b", "c"])

    assert scope.move(["a", "b", "c"]) == "b"
    assert scope.move(["a", "b", "c"]) == "c"
    assert scope.move(["a", "b", "c"]) == "a"
    assert scope.move(["a", "b", "c"], -1) == "c"


def test_focus_syncs_the_index() -> None:
    items = ["a", "b", "c"]
    scope: FocusScope[str] = FocusScope()
    scope.activate(items)
    scope.focus(items, "c")

    assert scope.move(items) == "a"
