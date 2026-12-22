"""Tests for the CSS parser and cascade."""

from __future__ import annotations

import pytest

from ruo import Root, StyleSheet, Text, View
from ruo.css import (
    Environment,
    parseContainerQuery,
    parseCss,
    parseCssDocument,
    parseMediaQuery,
    parseSelector,
    resolveStyleAndVariables,
    resolveStyleSheet,
    styleFromMapping,
    stylesheetFromCss,
)
from ruo.layout import Frame, Size
from ruo.style import Style
from ruo_test import HeadlessBackend, Node


def test_style_from_mapping_expands_aliases_and_shorthands() -> None:
    style = styleFromMapping(
        {"style": {"background-color": "#FF0000", "margin": "8px 16px", "border": "1px solid red"}}
    )

    assert style is not None
    assert style.backgroundColor == "#FF0000"
    assert (style.marginTop, style.marginRight) == ("8px", "16px")
    assert style.borderWidth == "1px"
    assert style.borderStyle == "solid"
    assert style.borderColor == "red"


def test_style_from_mapping_keeps_corner_shape_shorthand() -> None:
    style = styleFromMapping({"style": {"corner-shape": "scoop notch"}})

    assert style is not None
    assert style.cornerShape == "scoop notch"


def test_style_from_mapping_memoizes_equal_dicts() -> None:
    first = styleFromMapping({"style": {"margin": "8px 16px", "color": "red"}})
    second = styleFromMapping({"style": {"color": "red", "margin": "8px 16px"}})

    assert first is not None and second is not None
    assert first is second
    assert first == Style(**vars(first))


def test_style_from_mapping_ignores_non_style_props() -> None:
    assert styleFromMapping({"className": "card", "onPress": object()}) is None


def test_gap_shorthand() -> None:
    single = styleFromMapping({"gap": "12px"})
    double = styleFromMapping({"gap": "12px 24px"})

    assert single is not None
    assert double is not None
    assert (single.rowGap, single.columnGap) == ("12px", "12px")
    assert (double.rowGap, double.columnGap) == ("12px", "24px")


def test_media_query_reflows_when_root_shrinks() -> None:
    def frameOf(child: Node) -> Frame:
        assert child.frame is not None
        return child.frame

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        size=Size(1000, 300),
        styles=stylesheetFromCss(
            """
            .card { display:flex; flex-direction:row; width:100%; gap:12px; }
            .child { width:100px; height:20px; }
            @media (max-width:600px) { .card { flex-direction:column; } }
            """
        ),
    )
    root.render(
        View(
            className="card",
            children=[View(className="child"), View(className="child")],
        )
    )
    card = container.children[0]
    assert isinstance(card, Node)
    children = [
        child for child in card.children if isinstance(child, Node) and child.kind != "#text"
    ]

    assert card.props["style"].flexDirection == "row"
    assert [frameOf(child).x for child in children] == [0.0, 112.0]
    assert [frameOf(child).y for child in children] == [0.0, 0.0]

    root.setSize(Size(400, 300))

    assert card.props["style"].flexDirection == "column"
    assert [frameOf(child).x for child in children] == [0, 0.0]
    assert [frameOf(child).y for child in children] == [0, 32.0]


def test_parse_selector() -> None:
    compound = parseSelector("View.card#main")
    assert compound is not None
    assert compound.tag == "View"
    assert compound.classes == frozenset({"card"})
    assert compound.elementId == "main"
    assert compound.specificity == (1, 1, 1)

    assert parseSelector("*") is not None
    assert parseSelector(":root") is not None
    combinator = parseSelector(".a .b")
    assert combinator is not None
    assert combinator.combinator == " "
    assert combinator.classes == frozenset({"b"})
    assert combinator.left is not None
    assert combinator.left.classes == frozenset({"a"})
    assert parseSelector(":hover") is not None


def test_parse_css_rules() -> None:
    rules = parseCss(
        """
        /* a comment */
        .card, View#main { color: red; margin: 4px; }
        @media (min-width: 600px) { .card { color: blue; } }
        .late { color: green !important; }
        """
    )

    assert len(rules) == 4
    assert rules[0].selector.classes == frozenset({"card"})
    assert rules[1].selector.tag == "View"
    assert rules[1].declarations["margin"] == "4px"
    assert rules[2].media is not None
    assert rules[3].important == frozenset({"color"})


def test_specificity_decides_the_cascade() -> None:
    sheet = stylesheetFromCss(
        """
        View { color: red; }
        .card { color: blue; }
        #main { color: green; }
        """
    )

    assert resolveStyleSheet(sheet, kind="View").color == "red"
    assert resolveStyleSheet(sheet, "card", "View").color == "blue"
    assert resolveStyleSheet(sheet, "card", "View", "main").color == "green"


def test_source_order_breaks_specificity_ties() -> None:
    sheet = stylesheetFromCss(
        """
        .card { color: red; }
        .card { color: blue; }
        """
    )

    assert resolveStyleSheet(sheet, "card").color == "blue"


def test_important_beats_specificity() -> None:
    sheet = stylesheetFromCss(
        """
        #main { color: green; }
        .card { color: blue !important; }
        """
    )

    assert resolveStyleSheet(sheet, "card", None, "main").color == "blue"


def test_compound_selectors_require_every_class() -> None:
    sheet = stylesheetFromCss(".card.primary { color: gold; } .card { color: gray; }")

    assert resolveStyleSheet(sheet, "card primary").color == "gold"
    assert resolveStyleSheet(sheet, "card").color == "gray"


def test_custom_properties_and_var() -> None:
    sheet = stylesheetFromCss(
        """
        :root { --accent: #FF0000; }
        .card { color: var(--accent); background-color: var(--missing, #00FF00); }
        """
    )

    style = resolveStyleSheet(sheet, "card")
    assert style.color == "#FF0000"
    assert style.backgroundColor == "#00FF00"


def test_combinator_selectors_are_accepted() -> None:
    rules = parseCss(".a .b { color: red; } .ok { color: blue; }")

    assert len(rules) == 2
    assert rules[0].selector.classes == frozenset({"b"})
    assert rules[0].selector.left is not None
    assert rules[0].selector.left.classes == frozenset({"a"})
    assert rules[1].selector.classes == frozenset({"ok"})


def test_root_applies_css_styles_to_elements() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        styles=stylesheetFromCss(".label { color: #ABCDEF; font-size: 18px; }"),
    )

    root.render(View(children=[Text(className="label", children=["hi"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#ABCDEF"
    assert text.props["style"].fontSize == 18


def test_legacy_class_map_and_css_rules_merge() -> None:
    sheet = StyleSheet(classes={"label": Style(color="#111111")})
    sheet = StyleSheet(
        classes=sheet.classes, rules=stylesheetFromCss(".label { fontSize: 20px; }").rules
    )

    style = resolveStyleSheet(sheet, "label")
    assert style.color == "#111111"
    assert style.fontSize == 20


def test_parse_media_query_condition() -> None:
    condition = parseMediaQuery("screen and (min-width: 600px)")
    assert condition is not None
    assert condition.test(Size(800, 600))
    assert not condition.test(Size(400, 600))


def test_media_queries_match_the_viewport() -> None:
    sheet = stylesheetFromCss(
        """
        .card { color: red; }
        @media (min-width: 600px) { .card { color: blue; } }
        @media (max-width: 400px) { .card { color: green; } }
        """
    )

    assert resolveStyleSheet(sheet, "card", viewport=Size(800, 600)).color == "blue"
    assert resolveStyleSheet(sheet, "card", viewport=Size(300, 600)).color == "green"


def test_media_type_and_orientation() -> None:
    sheet = stylesheetFromCss(
        """
        @media print { .card { color: red; } }
        @media screen and (orientation: landscape) { .card { color: blue; } }
        @media screen and (orientation: portrait) { .card { color: green; } }
        """
    )

    assert resolveStyleSheet(sheet, "card", viewport=Size(800, 600)).color == "blue"
    assert resolveStyleSheet(sheet, "card", viewport=Size(400, 600)).color == "green"


def test_media_requires_a_viewport() -> None:
    sheet = stylesheetFromCss("@media (min-width: 600px) { .card { color: blue; } }")

    assert resolveStyleSheet(sheet, "card").color is None


def test_per_side_border_properties_and_shorthands() -> None:
    sheet = stylesheetFromCss(
        """
        .card {
            border-width: 1px 2px 3px 4px;
            border-color: red green blue yellow;
            border-top-width: 5px;
            border-left-color: black;
        }
        """
    )

    style = resolveStyleSheet(sheet, "card")

    assert style.borderTopWidth == "5px"
    assert style.borderRightWidth == "2px"
    assert style.borderBottomWidth == "3px"
    assert style.borderLeftWidth == "4px"
    assert style.borderTopColor == "red"
    assert style.borderRightColor == "green"
    assert style.borderBottomColor == "blue"
    assert style.borderLeftColor == "black"


def test_unknown_media_features_are_skipped() -> None:
    rules = parseCss("@media (unknown-feature: 1) { .card { color: red; } }")

    assert rules == []


def test_supports_conditions() -> None:
    sheet = stylesheetFromCss(
        """
        @supports (display: grid) { .card { color: blue; } }
        @supports (not-a-property: 1) { .card { color: red; } }
        @supports not (not-a-property: 1) { .card { font-size: 12px; } }
        """
    )

    style = resolveStyleSheet(sheet, "card", viewport=Size(800, 600))
    assert style.color == "blue"
    assert style.fontSize == 12


def test_nested_media_blocks() -> None:
    sheet = stylesheetFromCss(
        """
        .card { color: green; }
        @media (min-width: 600px) {
            .card { color: red; }
            @media (orientation: landscape) { .card { color: blue; } }
        }
        """
    )

    assert resolveStyleSheet(sheet, "card", viewport=Size(800, 600)).color == "blue"
    assert resolveStyleSheet(sheet, "card", viewport=Size(400, 600)).color == "green"
    assert resolveStyleSheet(sheet, "card", viewport=Size(800, 300)).color == "blue"
    assert resolveStyleSheet(sheet, "card", viewport=Size(400, 300)).color == "green"


def test_media_query_follows_the_root_size() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        size=Size(800, 600),
        styles=stylesheetFromCss(
            """
            @media (min-width: 600px) { .label { color: #111111; } }
            @media (max-width: 599px) { .label { color: #222222; } }
            """
        ),
    )
    root.render(View(children=[Text(className="label", children=["hi"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#111111"

    root.setSize(Size(400, 600))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#222222"


def test_media_not() -> None:
    condition = parseMediaQuery("not (min-width: 600px)")
    assert condition is not None
    assert condition.test(Size(400, 600))
    assert not condition.test(Size(800, 600))


def test_keyframes_are_parsed() -> None:
    sheet = stylesheetFromCss(
        """
        @keyframes spin {
            from { transform: rotate(0deg); opacity: 0; }
            50% { opacity: 0.5; }
            to { transform: rotate(360deg); opacity: 1; }
        }
        .card { animation: spin 1s linear infinite; }
        """
    )

    keyframes = sheet.keyframes["spin"]
    assert [frame.offset for frame in keyframes.frames] == [0.0, 0.5, 1.0]
    assert keyframes.frames[0].declarations["opacity"] == "0"
    assert keyframes.frames[-1].declarations["transform"] == "rotate(360deg)"
    assert len(sheet.rules) == 1


def test_keyframes_accept_multiple_offsets() -> None:
    _rules, keyframes = parseCssDocument(
        "@keyframes pulse { 0%, 100% { opacity: 1 } 50% { opacity: 0.2 } }"
    )

    assert [frame.offset for frame in keyframes["pulse"].frames] == [0.0, 0.5, 1.0]


def test_background_gradient_maps_to_background_image() -> None:
    style = styleFromMapping({"style": {"background": "linear-gradient(red, blue)"}})
    assert style is not None
    assert style.backgroundImage == "linear-gradient(red, blue)"
    assert style.backgroundColor is None

    color = styleFromMapping({"style": {"background": "red"}})
    assert color is not None
    assert color.backgroundColor == "red"


def test_environment_media_features() -> None:
    sheet = stylesheetFromCss(
        """
        .card { color: black; }
        @media (prefers-color-scheme: dark) { .card { color: white; } }
        @media (hover: none) { .card { background-color: gray; } }
        @media (pointer: coarse) { .card { font-size: 20px; } }
        @media (prefers-reduced-motion: reduce) { .card { opacity: 0.5; } }
        """
    )
    environment = Environment(colorScheme="dark", hover=False, pointer="coarse", reducedMotion=True)

    style = resolveStyleSheet(sheet, "card", viewport=Size(800, 600), environment=environment)
    assert style.color == "white"
    assert style.backgroundColor == "gray"
    assert style.fontSize == 20
    assert style.opacity == 0.5

    light = resolveStyleSheet(sheet, "card", viewport=Size(800, 600), environment=Environment())
    assert light.color == "black"
    assert light.backgroundColor is None
    assert light.fontSize is None
    assert light.opacity is None


def test_boolean_environment_feature() -> None:
    condition = parseMediaQuery("(hover)")
    assert condition is not None

    assert condition.test(Size(100, 100), Environment(hover=True))
    assert not condition.test(Size(100, 100), Environment(hover=False))
    # Without an environment the feature cannot be evaluated.
    assert not condition.test(Size(100, 100))


def test_root_environment_drives_media_queries() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        size=Size(800, 600),
        environment=Environment(colorScheme="dark"),
        styles=stylesheetFromCss(
            "@media (prefers-color-scheme: dark) { .label { color: #FFFFFF; } }"
        ),
    )
    root.render(View(children=[Text(className="label", children=["hi"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#FFFFFF"


def test_parse_container_query() -> None:
    query = parseContainerQuery("card (min-width: 400px)")

    assert query is not None
    assert query.name == "card"
    assert query.condition.test(Size(500, 100))
    assert not query.condition.test(Size(300, 100))


def test_container_query_matches_size() -> None:
    sheet = stylesheetFromCss(
        """
        .card { color: black; }
        @container (min-width: 400px) { .card { color: red; } }
        """
    )

    assert resolveStyleSheet(sheet, "card", container=Size(500, 300)).color == "red"
    assert resolveStyleSheet(sheet, "card", container=Size(300, 300)).color == "black"
    # Without a container the rule cannot match.
    assert resolveStyleSheet(sheet, "card").color == "black"


def test_container_query_name_and_inline_size() -> None:
    sheet = stylesheetFromCss("@container card (inline-size > 400px) { .card { color: red; } }")

    assert (
        resolveStyleSheet(
            sheet, "card", container=Size(500, 100), containerNames=frozenset({"card"})
        ).color
        == "red"
    )
    assert (
        resolveStyleSheet(
            sheet, "card", container=Size(500, 100), containerNames=frozenset({"other"})
        ).color
        is None
    )
    assert (
        resolveStyleSheet(
            sheet, "card", container=Size(300, 100), containerNames=frozenset({"card"})
        ).color
        is None
    )


def test_root_container_query_after_layout() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        size=Size(800, 600),
        styles=stylesheetFromCss("@container (min-width: 400px) { .label { color: #FFFFFF; } }"),
    )
    root.render(
        View(
            children=[
                View(
                    style=Style(width=500, height=100, containerType="inline-size"),
                    children=[Text(className="label", children=["hi"])],
                )
            ]
        )
    )

    def labelColor() -> str | None:
        page = container.children[0]
        assert isinstance(page, Node)
        inner = page.children[0]
        assert isinstance(inner, Node)
        text = inner.children[0]
        assert isinstance(text, Node)
        color: str | None = text.props["style"].color
        return color

    # The container frame is only known after the first layout.
    assert labelColor() is None
    root.setSize(Size(800, 600))
    assert labelColor() == "#FFFFFF"


def test_layer_declaration_order() -> None:
    sheet = stylesheetFromCss(
        """
        @layer base, components;
        @layer components { .card { color: green; } }
        @layer base { .card { color: blue; } }
        """
    )

    assert resolveStyleSheet(sheet, "card").color == "green"


def test_unlayered_styles_win_over_layers() -> None:
    sheet = stylesheetFromCss(
        """
        @layer base { .card { color: blue; } }
        .card { color: red; }
        """
    )

    assert resolveStyleSheet(sheet, "card").color == "red"


def test_specificity_applies_within_a_layer() -> None:
    sheet = stylesheetFromCss(
        """
        @layer base {
            .card { color: blue; }
            #main { color: green; }
        }
        """
    )

    assert resolveStyleSheet(sheet, "card", None, "main").color == "green"


def test_important_reverses_layer_order() -> None:
    sheet = stylesheetFromCss(
        """
        @layer base { .card { color: blue !important; } }
        @layer components { .card { color: green !important; } }
        .card { color: red !important; }
        """
    )

    # Important layered beats important unlayered, and the first layer wins.
    assert resolveStyleSheet(sheet, "card").color == "blue"


def test_nested_layers() -> None:
    sheet = stylesheetFromCss(
        """
        @layer components {
            @layer buttons { .card { color: green; } }
        }
        @layer components { .card { color: blue; } }
        """
    )

    # A nested layer is declared after its parent, so it wins.
    assert resolveStyleSheet(sheet, "card").color == "green"


def test_root_body_explicit_min_height_and_overflow_are_preserved() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(400, 300))
    root.render(
        View(
            style=Style(
                minHeight="50dvh",
                overflowX="hidden",
                overflowY="scroll",
            )
        )
    )

    rootBox = root._rootBox
    assert rootBox is not None
    pageBox = rootBox.children[0]
    assert pageBox.style.minHeight == "50dvh"
    assert pageBox.style.overflowX == "hidden"
    assert pageBox.style.overflowY == "scroll"


def test_root_min_height_dvh_and_overflow_track_window_resize() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(400, 300))
    root.render(View(children=[View(style=Style(width=100, height=100))]))

    page = container.children[0]
    assert isinstance(page, Node)
    rootBox = root._rootBox
    assert rootBox is not None
    assert rootBox.style.minHeight == "100dvh"
    assert rootBox.style.overflowX == "auto"
    assert rootBox.style.overflowY == "auto"
    assert root.contentSize.width >= 400
    assert root.contentSize.height >= 300

    root.setSize(Size(800, 600))
    assert root.contentSize.width >= 800
    assert root.contentSize.height >= 600
    root.setSize(Size(400, 300))
    assert root.contentSize.width >= 400
    assert root.contentSize.height >= 300

    # flexShrink 0: overflow content keeps its size, as on the web.
    root.render(View(children=[View(style=Style(width=2000, height=2000, flexShrink=0))]))
    assert root.contentSize.width >= 2000
    assert root.contentSize.height >= 2000
    root.setSize(Size(800, 600))
    assert root.contentSize.width >= 2000
    assert root.contentSize.height >= 2000
    root.render(View(children=[View(style=Style(width=100, height=100))]))
    assert root.contentSize.width < 2000
    assert root.contentSize.height < 2000


def test_apply_expands_utilities_inside_layers() -> None:
    sheet = stylesheetFromCss(
        """
        @layer utilities {
            .flex { display: flex; }
            .p-4 { padding: 16px; }
        }
        @layer components {
            .button { @apply flex p-4; }
        }
        """
    )

    style = resolveStyleSheet(sheet, "button")

    assert style.display == "flex"
    assert style.paddingTop == "16px"
    assert style.paddingLeft == "16px"


def test_corner_radius_shorthands() -> None:
    style = styleFromMapping({"borderRadius": 4, "borderTopRadius": 12})
    assert style is not None
    assert (style.borderTopLeftRadius, style.borderTopRightRadius) == (12, 12)
    assert style.borderBottomLeftRadius is None and style.borderBottomRightRadius is None

    pair = styleFromMapping({"border-top-radius": "8px 16px"})
    assert pair is not None
    assert (pair.borderTopLeftRadius, pair.borderTopRightRadius) == ("8px", "16px")

    bottom = styleFromMapping({"borderBottomRadius": 6})
    assert bottom is not None
    assert (bottom.borderBottomRightRadius, bottom.borderBottomLeftRadius) == (6, 6)


def test_color_scheme_alias() -> None:
    style = styleFromMapping({"color-scheme": "dark"})
    assert style is not None
    assert style.colorScheme == "dark"


def _selectorClasses(text: str) -> frozenset[str]:
    selector = parseSelector(text)
    assert selector is not None
    return selector.classes


def test_selector_escapes_are_unescaped() -> None:
    assert _selectorClasses(r".gap-1\.5") == frozenset({"gap-1.5"})
    assert _selectorClasses(r".bg-muted\/50") == frozenset({"bg-muted/50"})
    assert _selectorClasses(r".\31 0") == frozenset({"10"})


def test_root_pseudo_has_class_specificity() -> None:
    rootSelector = parseSelector(":root")
    assert rootSelector is not None
    assert rootSelector.specificity == (0, 1, 0)
    darkSelector = parseSelector(".dark")
    assert darkSelector is not None
    assert darkSelector.specificity == (0, 1, 0)


def test_dark_class_overrides_root_variables() -> None:
    sheet = stylesheetFromCss(":root { --primary: #18181B; } .dark { --primary: #FAFAFA; }")
    _style, variables = resolveStyleAndVariables(sheet, "dark", "View")
    assert variables["--primary"] == "#FAFAFA"


def test_escaped_class_names_resolve() -> None:
    # Tailwind writes fractional utilities as `.h-1\.5`; the selector parser
    # must unescape the name so the element's class "h-1.5" matches.
    sheet = stylesheetFromCss(".h-1\\.5 { height: 6px; }\n.w-1\\/2 { width: 50%; }")
    assert resolveStyleSheet(sheet, "h-1.5").height == "6px"
    assert resolveStyleSheet(sheet, "w-1/2").width == "50%"


def test_tailwind_import_expands_the_utilities() -> None:
    pytest.importorskip("ruo_tailwindcss")
    sheet = stylesheetFromCss('@import "tailwindcss";\n.card { padding: 8px; }')

    assert "tailwindcss" in sheet.imports
    flex = next(rule for rule in sheet.rules if "flex" in rule.selector.classes)
    assert flex.declarations == {"display": "flex"}
    assert any("card" in rule.selector.classes for rule in sheet.rules)


def test_aspect_ratio_accepts_css_ratio_and_auto() -> None:
    ratio = styleFromMapping({"style": {"aspect-ratio": "16 / 9"}})
    assert ratio is not None
    assert ratio.aspectRatio == pytest.approx(16 / 9)

    compact = styleFromMapping({"style": {"aspectRatio": "4/3"}})
    assert compact is not None
    assert compact.aspectRatio == pytest.approx(4 / 3)

    automatic = styleFromMapping({"style": {"aspect-ratio": "auto"}})
    assert automatic is not None
    assert automatic.aspectRatio is None


def test_font_shorthand_expands_to_longhands() -> None:
    style = styleFromMapping({"style": {"font": "italic bold 16px/1.5 Inter, sans-serif"}})
    assert style is not None
    assert style.fontStyle == "italic"
    assert style.fontWeight == "bold"
    assert style.fontSize == 16
    assert style.lineHeight == "1.5"
    assert style.fontFamily == "Inter, sans-serif"


def test_font_shorthand_accepts_split_line_height() -> None:
    style = styleFromMapping({"style": {"font": "small-caps 12px / 2 'JetBrains Mono'"}})
    assert style is not None
    assert style.fontVariant == "small-caps"
    assert style.fontSize == 12
    assert style.lineHeight == "2"
    assert style.fontFamily == "'JetBrains Mono'"


def test_list_style_shorthand_expands_to_longhands() -> None:
    style = styleFromMapping({"style": {"list-style": "inside square url(marker.png)"}})
    assert style is not None
    assert style.listStylePosition == "inside"
    assert style.listStyleType == "square"
    assert style.listStyleImage == "url(marker.png)"


def test_css_sheet_accepts_font_and_list_style_shorthands() -> None:
    rules = parseCss(".x { font: 12px Inter; list-style: outside disc; }")
    assert len(rules) == 1
    assert rules[0].declarations == {"font": "12px Inter", "list-style": "outside disc"}


def test_unknown_css_module_import_is_ignored() -> None:
    sheet = stylesheetFromCss('@import "not-a-css-module";\n.card { padding: 8px; }')
    assert len(sheet.rules) == 1


def test_css_imports_expand_for_the_browser() -> None:
    from ruo.css import expandCssImports

    pytest.importorskip("ruo_tailwindcss")
    expanded = expandCssImports('@import "tailwindcss";\n.card { padding: 8px; }')
    assert "@import" not in expanded
    assert ".flex" in expanded
    assert ".card" in expanded


def test_imported_css_source_is_kept() -> None:
    from ruo.css import (
        clearGlobalStylesheets,
        globalCss,
        registerGlobalStylesheet,
        stylesheetFromCss,
    )

    clearGlobalStylesheets()
    try:
        registerGlobalStylesheet(stylesheetFromCss(".x { color: red; }"), ".x { color: red; }")
        assert globalCss() == ".x { color: red; }"
    finally:
        clearGlobalStylesheets()


def test_individual_transform_properties_fold_into_transform() -> None:
    from ruo.css import resolveStyleSheet, stylesheetFromCss

    def transform(declarations: str) -> object:
        sheet = stylesheetFromCss(".a { " + declarations + " }")
        return resolveStyleSheet(sheet, "a", "View").transform

    assert transform("translate: 4px 2px;") == "translate(4px, 2px)"
    assert transform("rotate: x 30deg;") == "rotateX(30deg)"
    assert transform("scale: 1 2 3;") == "scale3d(1, 2, 3)"
    # CSS order: translate, rotate, scale, then the transform list.
    assert (
        transform("transform: skewX(5deg); scale: 2; rotate: 45deg; translate: 10px;")
        == "translate(10px) rotate(45deg) scale(2) skewX(5deg)"
    )
    assert transform("translate: none;") is None
