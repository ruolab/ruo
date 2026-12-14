"""Tests for the Toga backend."""

from __future__ import annotations

import os

import pytest

pytestmark = pytest.mark.toga

if not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
    pytest.skip("requires a display", allow_module_level=True)

toga = pytest.importorskip("toga")

from ruo import Root, Text, View  # noqa: E402
from ruo.layout import Frame, Size  # noqa: E402
from ruo.style import Style  # noqa: E402
from ruo_toga import TogaBackend  # noqa: E402


def test_text_content_aggregates_and_updates() -> None:
    backend = TogaBackend()
    text = backend.createInstance("Text", {})
    first = backend.createText("Hello")
    second = backend.createText(" Ruo")
    backend.appendChild(text, first)
    backend.appendChild(text, second)
    label = text.children[0]
    assert label.text == "Hello Ruo"
    backend.updateText(first, "Hi")
    assert label.text == "Hi Ruo"
    backend.removeChild(text, second)
    assert label.text == "Hi"


def test_view_style_mapping() -> None:
    backend = TogaBackend()
    node = backend.createInstance(
        "View",
        {
            "style": Style(
                backgroundColor="#112233", gap=4, flexDirection="row", alignItems="center"
            )
        },
    )
    assert node.style.gap == 4
    assert node.style.direction == "row"
    assert node.style.align_items == "center"
    assert "17 34 51" in str(node.style.background_color)


def test_display_none() -> None:
    backend = TogaBackend()
    node = backend.createInstance("View", {"style": Style(display="none")})
    assert node.style.display == "none"

    backend.updateInstance(node, {"style": Style()}, {"style": Style(display="none")})
    assert node.style.display == "pack"


def test_user_select_toggles_native_label_selectability() -> None:
    backend = TogaBackend()
    node = backend.createInstance("Text", {"style": Style(userSelect="none")})
    label = node.children[0]
    native = label._impl.native
    assert native is not None
    assert not native.get_selectable()

    backend.updateInstance(node, {"style": Style(userSelect="text")}, {})
    assert native.get_selectable()


def test_set_frame_is_a_noop() -> None:
    backend = TogaBackend()
    node = backend.createInstance("View", {})
    backend.setFrame(node, Frame(10, 20, 100, 50))
    assert node.style.width == "none"
    assert node.style.height == "none"


def test_explicit_size_is_applied() -> None:
    backend = TogaBackend()
    node = backend.createInstance("View", {"style": Style(width=120, height=40)})
    assert node.style.width == 120
    assert node.style.height == 40


def test_measure_text() -> None:
    backend = TogaBackend()
    size = backend.measureText("hello", Style(fontSize=20), 0)
    assert size.width == pytest.approx(55)
    assert size.height == pytest.approx(28)
    wrapped = backend.measureText("a" * 100, Style(fontSize=10), 100)
    assert wrapped.width == 100
    assert wrapped.height > 14


def test_unknown_host_component() -> None:
    backend = TogaBackend()
    with pytest.raises(ValueError, match="unknown host component"):
        backend.createInstance("Canvas", {})


def test_root_mounts_on_toga() -> None:
    backend = TogaBackend()
    container = toga.Box()
    root = Root(backend, container, size=Size(300, 400))
    root.render(
        View(
            style=Style(padding=10),
            children=[Text(children=["Hi"])],
        )
    )
    assert len(container.children) == 1
    view = container.children[0]
    assert isinstance(view, toga.Box)
    text = view.children[0]
    assert isinstance(text, toga.Box)
    assert text.children[0].text == "Hi"


def test_press_attaches_a_gesture() -> None:
    backend = TogaBackend()
    pressed: list[bool] = []
    node = backend.createInstance("View", {"onPress": lambda: pressed.append(True)})
    gesture = backend._gestures.get(id(node))
    assert gesture is not None
    if hasattr(gesture, "emit"):
        gesture.emit("pressed", 1, 0.0, 0.0)
        assert pressed == [True]


def test_css_rules_map_text_decoration_and_word_spacing() -> None:
    backend = TogaBackend()
    rules = backend._cssRules(
        Style(
            textDecorationLine="underline",
            textDecorationStyle="dashed",
            textDecorationColor="#FF0000",
            wordSpacing="4px",
            fontStyle="italic",
            fontWeight="bold",
        )
    )
    joined = " ".join(rules)
    assert "text-decoration-line: underline;" in joined
    assert "text-decoration-style: dashed;" in joined
    assert "text-decoration-color: #FF0000;" in joined
    assert "word-spacing: 4px;" in joined
    assert "font-style: italic;" in joined
    assert "font-weight: bold;" in joined


def test_css_rules_map_per_side_borders() -> None:
    backend = TogaBackend()
    rules = backend._cssRules(
        Style(
            borderWidth=1,
            borderTopWidth=3,
            borderTopColor="#FF0000",
            borderRightStyle="dashed",
        )
    )
    joined = " ".join(rules)
    assert "border-top: 3px solid" in joined
    assert "border-right: 1px dashed" in joined


def test_empty_colors_are_ignored() -> None:
    backend = TogaBackend()
    node = backend.createInstance("View", {"style": Style(backgroundColor="", color="")})
    # Toga's defaults, not the empty strings that used to crash the mount.
    assert node.style.background_color is None


def test_removed_styles_return_to_the_defaults() -> None:
    backend = TogaBackend()
    styled = Style(backgroundColor="#112233", gap=4, margin=8, flexGrow=1, alignItems="center")
    node = backend.createInstance("View", {"style": styled})
    assert node.style.margin_top == 8

    # The class went away (state change, navigation, hot reload): no residue.
    backend.updateInstance(node, {"style": Style()}, {"style": styled})
    assert node.style.background_color is None
    assert node.style.margin_top == 0
    assert node.style.gap == 0
    assert node.style.flex == 0
    assert node.style.align_items is None
    assert node.style.direction == "column"


def test_text_style_resets_and_maps_logical_alignment() -> None:
    backend = TogaBackend()
    styled = Style(color="#ff0000", fontSize=20, textAlign="start")
    node = backend.createInstance("Text", {"style": styled})
    label = node.children[0]
    assert label.style.text_align == "left"
    assert label.style.font_size == 20

    backend.updateInstance(node, {"style": Style(textAlign="end")}, {"style": styled})
    assert label.style.text_align == "right"
    assert label.style.color is None


def test_invalid_values_reset_instead_of_crashing() -> None:
    backend = TogaBackend()
    node = backend.createInstance("Text", {"style": Style(fontFamily="")})
    assert node.children[0].style.font_family == ["system"]


def _margins(widget: object) -> tuple[int, int, int, int]:
    pack = widget.style  # type: ignore[attr-defined]
    return (pack.margin_top, pack.margin_right, pack.margin_bottom, pack.margin_left)


def test_padding_becomes_the_children_margins() -> None:
    backend = TogaBackend()
    column = backend.createInstance("View", {"style": Style(padding=8, paddingTop=4)})
    first = backend.createInstance("View", {"style": Style(margin=1)})
    second = backend.createInstance("View", {"style": Style()})
    backend.appendChild(column, first)
    assert _margins(first) == (5, 9, 9, 9)  # alone: first and last
    backend.appendChild(column, second)
    assert _margins(first) == (5, 9, 1, 9)
    assert _margins(second) == (0, 8, 8, 8)

    backend.removeChild(column, second)
    assert _margins(first) == (5, 9, 9, 9)

    # A row puts the main-axis padding left and right.
    backend.updateInstance(
        column, {"style": Style(padding=8, paddingTop=4, flexDirection="row")}, {}
    )
    assert _margins(first) == (5, 9, 9, 9)
    backend.appendChild(column, second)
    assert _margins(first) == (5, 1, 9, 9)
    assert _margins(second) == (4, 8, 8, 0)

    # Padding removed: only the children's own margins are left.
    backend.updateInstance(column, {"style": Style()}, {})
    assert _margins(first) == (1, 1, 1, 1)
    assert _margins(second) == (0, 0, 0, 0)


def test_text_padding_insets_its_label() -> None:
    backend = TogaBackend()
    node = backend.createInstance("Text", {"style": Style(paddingHorizontal=6)})
    assert _margins(node.children[0]) == (0, 6, 0, 6)
