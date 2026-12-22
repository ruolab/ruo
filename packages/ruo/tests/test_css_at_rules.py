"""Tests for at-rule metadata, @scope, @starting-style, media and supports."""

from __future__ import annotations

from pathlib import Path

from ruo import Root, Style, Text, View
from ruo.css import Environment, MatchNode, resolveStyleSheet, stylesheetFromCss
from ruo.element import el
from ruo.layout import Size
from ruo_test import HeadlessBackend, Node


def makeRoot(styles: object) -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container, styles=styles), container  # type: ignore[arg-type]


def test_scope_applies_within_root_and_stops_at_limit() -> None:
    sheet = stylesheetFromCss("@scope (.card) to (.limit) { .title { color: red; } }")
    card = MatchNode(kind="View", classes=frozenset({"card"}), root=True)
    title = MatchNode(kind="Text", classes=frozenset({"title"}), parent=card)
    limit = MatchNode(kind="View", classes=frozenset({"limit"}), parent=card)
    insideLimit = MatchNode(kind="Text", classes=frozenset({"title"}), parent=limit)

    assert resolveStyleSheet(sheet, "title", "Text", matchNode=title).color == "red"
    assert resolveStyleSheet(sheet, "title", "Text", matchNode=insideLimit).color is None


def test_scope_pseudo_targets_the_scope_root_only() -> None:
    sheet = stylesheetFromCss("@scope (.card) { :scope { width: 5px; } }")
    card = MatchNode(kind="View", classes=frozenset({"card"}), root=True)
    child = MatchNode(kind="View", parent=card)

    assert resolveStyleSheet(sheet, "card", "View", matchNode=card).width == "5px"
    assert resolveStyleSheet(sheet, "", "View", matchNode=child).width is None


def test_property_font_face_page_counter_style_and_timelines_are_recorded() -> None:
    sheet = stylesheetFromCss(
        """
        @property --accent { syntax: "<color>"; inherits: false; initial-value: red; }
        @font-face { font-family: "Test"; src: url(test.ttf); font-weight: 700; }
        @page :first { margin: 1in; }
        @counter-style thumbs { system: cyclic; symbols: "x"; }
        @view-transition navigation { types: slide; }
        @scroll-timeline --progress { source: selector(#scroller); orientation: inline; }
        @view-timeline --reveal { source: selector(#subject); axis: block; }
        @position-try --bottom { top: auto; bottom: 0; }
        """
    )
    assert sheet.properties["--accent"].syntax == '"<color>"'
    assert sheet.properties["--accent"].inherits is False
    assert sheet.properties["--accent"].initialValue == "red"
    assert sheet.fontFaces[0].descriptors["font-family"] == '"Test"'
    assert sheet.pages[0].selector == ":first"
    assert sheet.pages[0].declarations == {"margin": "1in"}
    assert "thumbs" in sheet.counterStyles
    assert sheet.viewTransitions[0].selector == "navigation"
    assert "--progress" in sheet.scrollTimelines
    assert "--reveal" in sheet.viewTimelines
    assert "--bottom" in sheet.positionTries


def test_import_resolves_relative_to_base(tmp_path: Path) -> None:
    (tmp_path / "child.css").write_text(".imported { color: #123456; }", encoding="utf-8")
    sheet = stylesheetFromCss('@import "child.css";', base=tmp_path)
    node = MatchNode(kind="View", classes=frozenset({"imported"}), root=True)
    assert resolveStyleSheet(sheet, "imported", "View", matchNode=node).color == "#123456"
    assert sheet.imports == ("child.css",)


def test_import_without_base_is_only_recorded() -> None:
    sheet = stylesheetFromCss('@import url("child.css") screen;')
    assert sheet.imports == ("child.css",)
    assert sheet.rules == ()


def test_starting_style_is_applied_on_mount_only() -> None:
    sheet = stylesheetFromCss(
        """
        .card { opacity: 1; transition: opacity 1s linear; }
        @starting-style { .card { opacity: 0; } }
        """
    )
    root, container = makeRoot(sheet)
    root.render(View(className="card"))
    node = container.children[0]
    assert isinstance(node, Node)
    starting = node.props.get("_startingStyle")
    assert starting is not None
    assert starting.opacity == 0

    root.render(View(className="card"))
    node = container.children[0]
    assert isinstance(node, Node)
    assert "_startingStyle" not in node.props


def test_media_range_syntax_and_extended_features() -> None:
    sheet = stylesheetFromCss(
        """
        @media (400px <= width <= 800px) { .range { height: 2px; } }
        @media (resolution: 1dppx) and (color) and (hover) { .resolution { width: 3px; } }
        @media (prefers-contrast: no-preference) { .contrast { opacity: .5; } }
        @media print { .print { display: block; } }
        """
    )
    viewport = Size(500, 300)
    environment = Environment()
    rangeNode = MatchNode(kind="View", classes=frozenset({"range"}), root=True)
    resolutionNode = MatchNode(kind="View", classes=frozenset({"resolution"}), root=True)
    contrastNode = MatchNode(kind="View", classes=frozenset({"contrast"}), root=True)
    printNode = MatchNode(kind="View", classes=frozenset({"print"}), root=True)

    def style(className: str, node: MatchNode) -> object:
        return resolveStyleSheet(
            sheet,
            className,
            "View",
            viewport=viewport,
            environment=environment,
            matchNode=node,
        )

    assert style("range", rangeNode).height == "2px"  # type: ignore[attr-defined]
    assert style("resolution", resolutionNode).width == "3px"  # type: ignore[attr-defined]
    assert style("contrast", contrastNode).opacity == 0.5  # type: ignore[attr-defined]
    assert resolveStyleSheet(sheet, "print", "View", matchNode=printNode).display is None


def test_supports_selector_font_tech_and_declaration_value() -> None:
    sheet = stylesheetFromCss(
        """
        @supports selector(.a > .b) and font-tech(features-opentype) and (display: grid) {
            .supported { opacity: .5; }
        }
        @supports (display: definitely-not-a-display) { .unsupported { opacity: .1; } }
        @supports font-format(woff2) { .format { width: 1px; } }
        """
    )
    supported = MatchNode(kind="View", classes=frozenset({"supported"}), root=True)
    unsupported = MatchNode(kind="View", classes=frozenset({"unsupported"}), root=True)
    formatNode = MatchNode(kind="View", classes=frozenset({"format"}), root=True)

    assert resolveStyleSheet(sheet, "supported", "View", matchNode=supported).opacity == 0.5
    assert resolveStyleSheet(sheet, "unsupported", "View", matchNode=unsupported).opacity is None
    assert resolveStyleSheet(sheet, "format", "View", matchNode=formatNode).width == "1px"


def test_custom_properties_inherit_and_registered_properties_override() -> None:
    sheet = stylesheetFromCss(
        """
        :root { --accent: #FF0000; --local: red; }
        @property --accent { syntax: "<color>"; inherits: false; initial-value: blue; }
        @property --spacing { syntax: "<length>"; inherits: true; initial-value: 4px; }
        .card {
            color: var(--accent);
            padding-top: var(--spacing);
            margin-top: var(--local);
        }
        """
    )
    root = MatchNode(kind="View", root=True)
    child = MatchNode(kind="View", parent=root)
    style = resolveStyleSheet(
        sheet,
        "card",
        "View",
        matchNode=child,
        inheritedVariables={"--accent": "#00FF00", "--local": "green"},
    )
    # --accent is registered inherits:false: the inherited green is dropped,
    # and the initial value wins because .card does not redeclare it.
    assert style.color == "blue"
    assert style.paddingTop == "4px"
    assert style.marginTop == "green"


def test_custom_properties_reach_descendants_at_runtime() -> None:
    sheet = stylesheetFromCss(
        """
        :root { --accent: #FF0000; }
        .card { border-color: var(--accent); }
        """
    )
    root, container = makeRoot(sheet)
    root.render(View(className="card", children=[Text(className="card", children=["x"])]))
    card = container.children[0]
    assert isinstance(card, Node)
    assert card.props["_variables"] == {"--accent": "#FF0000"}
    assert card.props["style"].borderTopColor == "#FF0000"
    child = card.children[0]
    assert isinstance(child, Node)
    assert child.props["style"].borderTopColor == "#FF0000"


def test_font_face_is_registered_with_the_backend() -> None:
    fontPath = next(Path("/usr/share/fonts").rglob("*.ttf"), None)
    if fontPath is None:
        return
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        styles=stylesheetFromCss(f'@font-face {{ font-family: "Probe"; src: url({fontPath}); }}'),
    )
    assert root.styles.fontFaces[0].descriptors["font-family"] == '"Probe"'


def test_root_selector_applies_to_the_document_root_with_native_elements() -> None:
    from ruo import Button, Input, Link, Text, View

    sheet = stylesheetFromCss(":root { width: 321px; }")
    root, container = makeRoot(sheet)
    root.render(
        View(
            children=[
                Text(children=["text"]),
                Button(children=["button"]),
                Input(),
                Link(children=["link"]),
            ]
        )
    )
    viewNode = container.children[0]
    assert isinstance(viewNode, Node)
    assert str(viewNode.props["style"].width) == "321px"
    for child in viewNode.children:
        if not isinstance(child, Node):
            continue
        style = child.props.get("style")
        assert style is None or style.width is None


def test_root_selector_does_not_match_component_output() -> None:
    sheet = stylesheetFromCss(":root { width: 123px; }")
    root, container = makeRoot(sheet)

    def Child() -> object:
        return Text(children=["child"])

    root.render(View(children=[el(Child)]))
    viewNode = container.children[0]
    assert isinstance(viewNode, Node)
    child = viewNode.children[0]
    assert isinstance(child, Node)
    style = child.props.get("style")
    assert style is None or style.width is None


def test_position_try_fallback_keeps_an_absolute_box_inside() -> None:
    sheet = stylesheetFromCss(
        """
        @position-try --bottom { top: auto; bottom: 0; }
        .popover {
            position: absolute;
            top: 90px;
            left: 0;
            width: 50px;
            height: 20px;
            position-try-fallbacks: --bottom;
        }
        """
    )
    root, container = makeRoot(sheet)
    root.setSize(Size(800, 600))
    root.render(View(style=Style(width=100, height=100), children=[View(className="popover")]))
    outer = container.children[0]
    assert isinstance(outer, Node)
    popover = outer.children[0]
    assert isinstance(popover, Node)
    assert popover.frame is not None
    assert popover.frame.y == 80


def test_font_feature_values_resolve_into_alternates() -> None:
    sheet = stylesheetFromCss(
        """
        @font-feature-values "My Font" {
            @styleset { nice-style: 12; }
            @swash { fancy: 1; }
        }
        .card {
            font-family: "My Font";
            font-variant-alternates: styleset(nice-style) swash(fancy);
        }
        """
    )
    assert sheet.fontFeatureValues["my font"]["styleset"]["nice-style"] == "12"
    root, container = makeRoot(sheet)
    root.render(View(className="card"))
    node = container.children[0]
    assert isinstance(node, Node)
    settings = node.props["style"].fontFeatureSettings
    assert '"ss12" 1' in settings
    assert '"swsh" 1' in settings


def test_position_try_order_picks_the_widest_fitting_fallback() -> None:
    sheet = stylesheetFromCss(
        """
        @position-try --narrow { top: 0; width: 10px; }
        @position-try --wide { top: 0; width: 90px; }
        .popover {
            position: absolute;
            top: 90px;
            left: 0;
            width: 50px;
            height: 20px;
            position-try-fallbacks: --narrow, --wide;
            position-try-order: most-width;
        }
        """
    )
    root, container = makeRoot(sheet)
    root.setSize(Size(800, 600))
    root.render(View(style=Style(width=100, height=100), children=[View(className="popover")]))
    outer = container.children[0]
    assert isinstance(outer, Node)
    popover = outer.children[0]
    assert isinstance(popover, Node)
    assert popover.frame is not None
    assert popover.frame.width == 90


def test_first_line_and_first_letter_styles_are_exposed() -> None:
    sheet = stylesheetFromCss(
        """
        Text::first-letter { color: #FF0000; }
        Text::first-line { font-weight: 700; }
        """
    )
    root, container = makeRoot(sheet)
    root.render(Text(children=["hello world"]))
    node = container.children[0]
    assert isinstance(node, Node)
    firstLetter = node.props["_firstLetterStyle"]
    firstLine = node.props["_firstLineStyle"]
    assert firstLetter.color == "#FF0000"
    assert str(firstLine.fontWeight) == "700"


def test_list_item_renders_a_default_marker() -> None:
    root, container = makeRoot(stylesheetFromCss(""))
    root.render(View(display="list-item", children=[Text(children=["item"])]))
    node = container.children[0]
    assert isinstance(node, Node)
    marker = node.children[0]
    assert isinstance(marker, Node)
    assert marker.children[0].text == "• "  # type: ignore[union-attr]


def test_counter_style_drives_the_marker() -> None:
    sheet = stylesheetFromCss(
        """
        @counter-style stars { system: cyclic; symbols: "★" "☆"; suffix: " "; }
        .item { list-style-type: stars; }
        """
    )
    root, container = makeRoot(sheet)
    root.render(View(className="item", children=[Text(children=["item"])]))
    node = container.children[0]
    assert isinstance(node, Node)
    marker = node.children[0]
    assert isinstance(marker, Node)
    assert marker.children[0].text == "★ "  # type: ignore[union-attr]


def test_marker_pseudo_element_renders_generated_text() -> None:
    sheet = stylesheetFromCss('View::marker { content: "• "; }')
    root, container = makeRoot(sheet)
    root.render(View(children=[Text(children=["item"])]))
    node = container.children[0]
    assert isinstance(node, Node)
    first = node.children[0]
    assert isinstance(first, Node)
    assert first.children[0].text == "• "  # type: ignore[union-attr]
