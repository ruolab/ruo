"""Tests for the Tailwind-style utility layer."""

from __future__ import annotations

import pytest

from ruo import Root, View
from ruo_tailwindcss import (
    COLORS,
    OKLCH_COLORS,
    TailwindEnvironment,
    tailwindSheet,
    tw,
    utilityStyle,
)
from ruo_test import HeadlessBackend, Node


def test_spacing_sizing_and_gap() -> None:
    style = tw("p-4 px-2 mt-1 w-full h-10 gap-2")
    assert style.padding == 16
    assert style.paddingHorizontal == 8
    assert style.marginTop == 4
    assert style.width == "100%"
    assert style.height == 40
    assert style.gap == 8


def test_negative_margin_and_inset() -> None:
    style = tw("-mt-2 -left-4 top-1")
    assert style.marginTop == -8
    assert style.left == -16
    assert style.top == 4


def test_colors_typography_and_borders() -> None:
    style = tw("bg-red-500 text-white text-lg font-bold rounded-lg border-2 border-gray-200")
    assert style.backgroundColor == COLORS["red-500"]
    assert style.color == "#FFFFFF"
    assert style.fontSize == 18
    assert style.fontWeight == 700
    assert style.borderRadius == 8
    assert style.borderWidth == 2
    assert style.borderColor == COLORS["gray-200"]


def test_layout_and_flex_utilities() -> None:
    style = tw("flex flex-col items-center justify-between flex-1")
    assert style.display == "flex"
    assert style.flexDirection == "column"
    assert style.alignItems == "center"
    assert style.justifyContent == "space-between"
    assert style.flexGrow == 1


def test_unknown_utilities_are_ignored() -> None:
    assert utilityStyle("definitely-not-a-utility") is None
    assert utilityStyle("hover:bg-red-500") is None
    assert tw("flex nope").display == "flex"


def test_tailwind_sheet_feeds_class_name() -> None:
    sheet = tailwindSheet("flex", "p-4", "bg-red-500")
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, styles=sheet)
    root.render(View(className="flex p-4 bg-red-500"))
    node = container.children[0]
    assert isinstance(node, Node)
    style = node.props["style"]
    assert style.display == "flex"
    assert style.padding == 16
    assert style.backgroundColor == COLORS["red-500"]


def test_v4_dynamic_spacing_and_arbitrary_values() -> None:
    assert tw("p-17").padding == 68
    assert tw("gap-2.5").gap == 10
    assert tw("p-[13px]").padding == "13px"
    assert tw("w-[42%]").width == "42%"
    assert tw("bg-[#123456]").backgroundColor == "#123456"
    assert tw("text-[13px]").fontSize == 13
    assert tw("border-[3px]").borderWidth == 3
    assert tw("border-[#123456]").borderColor == "#123456"
    assert tw("rounded-[6px]").borderRadius == "6px"


def test_v4_responsive_and_interaction_variants() -> None:
    classes = "p-4 md:p-8 lg:p-12 bg-red-500 hover:bg-blue-500 dark:bg-slate-900"

    mobile = tw(classes, environment=TailwindEnvironment(width=375, hover=False))
    assert mobile.padding == 16
    assert mobile.backgroundColor == COLORS["red-500"]

    desktop = tw(classes, environment=TailwindEnvironment(width=1024, hover=True))
    assert desktop.padding == 48
    assert desktop.backgroundColor == COLORS["blue-500"]

    dark = tw(classes, environment=TailwindEnvironment(width=800, dark=True))
    assert dark.backgroundColor == COLORS["slate-900"]

    # Without an environment, variants are ignored.
    assert tw(classes).padding == 16


def test_v4_max_variant_for_mobile() -> None:
    classes = "text-sm max-md:text-xs"
    mobile = tw(classes, environment=TailwindEnvironment(width=500))
    desktop = tw(classes, environment=TailwindEnvironment(width=1200))
    assert mobile.fontSize == 12
    assert desktop.fontSize == 14


def test_css_first_theme_and_utility_configuration() -> None:
    from ruo_tailwindcss import TailwindConfig

    config = TailwindConfig.fromCss(
        """
        @theme {
            --color-brand: #123456;
            --radius-card: 12px;
        }
        @utility card {
            padding: 16px;
            border-radius: var(--radius-card);
            background-color: var(--color-brand);
        }
        """
    )
    assert config.tokens["--color-brand"] == "#123456"
    card = config.style("card")
    assert card.paddingTop == "16px"
    assert card.borderTopLeftRadius == "12px"
    assert card.backgroundColor == "#123456"
    assert config.style("bg-brand").backgroundColor == "#123456"

    sheet = config.sheet("card p-4")
    assert sheet.classes["card"].paddingTop == "16px"
    assert sheet.classes["p-4"].padding == 16


def test_space_utilities_map_to_gap() -> None:
    assert tw("space-x-4").columnGap == 16
    assert tw("space-y-2").rowGap == 8


def test_gradient_utilities_compose() -> None:
    style = tw("bg-linear-to-r from-red-500 via-green-500 to-blue-500")
    assert style.backgroundImage == ("linear-gradient(to right, #EF4444, #22C55E, #3B82F6)")
    vertical = tw("bg-gradient-to-b from-red-500 to-blue-500")
    assert vertical.backgroundImage == "linear-gradient(to bottom, #EF4444, #3B82F6)"
    assert tw("from-red-500").backgroundImage is None


def test_custom_variant_from_css() -> None:
    from ruo_tailwindcss import TailwindConfig

    config = TailwindConfig.fromCss("@custom-variant pointer-hover (@media (hover: hover));")
    assert "pointer-hover" in config.variants
    hovered = config.style("pointer-hover:bg-red-500", environment=TailwindEnvironment(hover=True))
    assert hovered.backgroundColor == COLORS["red-500"]
    assert (
        config.style(
            "pointer-hover:bg-red-500", environment=TailwindEnvironment(hover=False)
        ).backgroundColor
        is None
    )


def test_group_peer_and_has_variants() -> None:
    environment = TailwindEnvironment(groupHover=True, peerChecked=True, has=frozenset({"a"}))
    assert (
        tw("group-hover:bg-red-500", environment=environment).backgroundColor == COLORS["red-500"]
    )
    assert tw("peer-checked:text-white", environment=environment).color == "#FFFFFF"
    assert tw("has-a:p-4", environment=environment).padding == 16
    assert tw("group-hover:bg-red-500", environment=TailwindEnvironment()).backgroundColor is None


def test_divide_utilities() -> None:
    assert tw("divide-x-2").borderLeftWidth == "2px"
    assert tw("divide-y-4").borderTopWidth == "4px"
    assert tw("divide-red-500").borderColor == COLORS["red-500"]


def test_grid_columns_dynamic_and_arbitrary() -> None:
    assert tw("grid-cols-3").gridTemplateColumns == "repeat(3, minmax(0, 1fr))"
    assert tw("grid-cols-[200px_1fr]").gridTemplateColumns == "200px 1fr"
    assert tw("grid-rows-2").gridTemplateRows == "repeat(2, minmax(0, 1fr))"


def test_aria_data_supports_and_not_variants() -> None:
    environment = TailwindEnvironment(
        aria=frozenset({"expanded"}),
        data=frozenset({"open"}),
        supports=frozenset({"grid"}),
    )
    assert (
        tw("aria-expanded:bg-red-500", environment=environment).backgroundColor == COLORS["red-500"]
    )
    assert tw("aria-hidden:bg-red-500", environment=environment).backgroundColor is None
    assert tw("data-open:p-4", environment=environment).padding == 16
    assert tw("supports-grid:flex", environment=environment).display == "flex"
    assert (
        tw("not-hover:bg-red-500", environment=TailwindEnvironment(hover=False)).backgroundColor
        == COLORS["red-500"]
    )
    assert (
        tw("not-hover:bg-red-500", environment=TailwindEnvironment(hover=True)).backgroundColor
        is None
    )


def test_container_query_variants() -> None:
    environment = TailwindEnvironment(containerWidth=800)
    assert (
        tw("@md:grid-cols-2", environment=environment).gridTemplateColumns
        == "repeat(2, minmax(0, 1fr))"
    )
    assert tw("@lg:grid-cols-2", environment=environment).gridTemplateColumns is None
    assert tw("container").containerType == "inline-size"


def test_variant_inside_utility_block() -> None:
    from ruo_tailwindcss import TailwindConfig

    config = TailwindConfig.fromCss(
        """
        @utility badge {
            padding: 4px;
            @variant hover { background-color: red; }
            @variant dark { color: white; }
        }
        """
    )
    base = config.style("badge")
    assert base.paddingTop == "4px"
    assert base.backgroundColor is None

    hovered = config.style("badge", environment=TailwindEnvironment(hover=True))
    assert hovered.backgroundColor == "red"
    assert (
        config.style("badge", environment=TailwindEnvironment(hover=False)).backgroundColor is None
    )
    assert config.style("badge", environment=TailwindEnvironment(dark=True)).color == "white"


def test_tailwind_sheet_exposes_variant_rules() -> None:
    from ruo.css import MatchNode, resolveStyleSheet
    from ruo.layout import Size

    sheet = tailwindSheet("hover:bg-red-500", "md:p-4", "p-2")
    assert sheet.classes["p-2"].padding == 8

    hoverNode = MatchNode(
        kind="View",
        classes=frozenset({"hover:bg-red-500"}),
        pseudo=frozenset({"hover"}),
        root=True,
    )
    hovered = resolveStyleSheet(sheet, "hover:bg-red-500", "View", matchNode=hoverNode)
    assert hovered.backgroundColor == COLORS["red-500"]

    plainNode = MatchNode(kind="View", classes=frozenset({"hover:bg-red-500"}), root=True)
    assert (
        resolveStyleSheet(sheet, "hover:bg-red-500", "View", matchNode=plainNode).backgroundColor
        is None
    )

    mdNode = MatchNode(kind="View", classes=frozenset({"md:p-4"}), root=True)
    assert (
        resolveStyleSheet(
            sheet, "md:p-4", "View", viewport=Size(800, 600), matchNode=mdNode
        ).paddingTop
        == "16px"
    )
    assert (
        resolveStyleSheet(
            sheet, "md:p-4", "View", viewport=Size(500, 600), matchNode=mdNode
        ).paddingTop
        is None
    )


def test_ruo_web_responsive_mobile_and_desktop() -> None:
    pytest.importorskip("ruo_web")
    from ruo_web import WebBackend, serialize

    from ruo import Root, View
    from ruo.layout import Size

    backend = WebBackend()
    container = (
        backend.createRoot()
        if hasattr(backend, "createRoot")
        else backend.createInstance("View", {})
    )
    sheet = tailwindSheet("p-4 md:p-8")
    root = Root(backend, container, size=Size(375, 800), styles=sheet)
    root.render(View(className="p-4 md:p-8"))
    mobile = repr(serialize(container))
    root.setSize(Size(1024, 800))
    desktop = repr(serialize(container))
    assert mobile != desktop


def test_oklch_palette_matches_tailwind_v4() -> None:
    assert OKLCH_COLORS["red-500"] == "oklch(63.7% 0.237 25.331)"
    assert OKLCH_COLORS["blue-500"] == "oklch(62.3% 0.214 259.815)"
    assert OKLCH_COLORS["slate-900"] == "oklch(20.8% 0.042 265.755)"
    # Tailwind v4 itself declares white and black in hex.
    assert OKLCH_COLORS["white"] == "#fff"
    assert OKLCH_COLORS["black"] == "#000"


def test_hex_palette_is_the_default_fallback() -> None:
    assert TailwindEnvironment().colorFormat == "hex"
    assert tw("bg-red-500").backgroundColor == COLORS["red-500"]
    assert tw("bg-red-500", environment=TailwindEnvironment()).backgroundColor == "#EF4444"
    assert tailwindSheet("bg-red-500").classes["bg-red-500"].backgroundColor == "#EF4444"


def test_oklch_color_format_through_environment() -> None:
    oklch = TailwindEnvironment(colorFormat="oklch")
    style = tw("bg-red-500", environment=oklch)
    assert style.backgroundColor == "oklch(63.7% 0.237 25.331)"
    assert tw("text-white", environment=oklch).color == "#fff"
    assert tw("border-blue-500", environment=oklch).borderColor == OKLCH_COLORS["blue-500"]
    assert tw("divide-slate-900", environment=oklch).borderColor == OKLCH_COLORS["slate-900"]
    gradient = tw("bg-linear-to-r from-red-500 to-blue-500", environment=oklch)
    assert gradient.backgroundImage == (
        "linear-gradient(to right, oklch(63.7% 0.237 25.331), oklch(62.3% 0.214 259.815))"
    )


def test_tailwind_sheet_oklch_color_format() -> None:
    sheet = tailwindSheet("bg-red-500", colorFormat="oklch")
    assert sheet.classes["bg-red-500"].backgroundColor == "oklch(63.7% 0.237 25.331)"
    variantSheet = tailwindSheet("hover:bg-red-500", colorFormat="oklch")
    assert variantSheet.rules[0].declarations["background-color"] == "oklch(63.7% 0.237 25.331)"


def test_config_style_uses_environment_color_format() -> None:
    from ruo_tailwindcss import TailwindConfig

    config = TailwindConfig.fromCss("@theme { --color-brand: #123456; }")
    oklch = TailwindEnvironment(colorFormat="oklch")
    assert config.style("bg-red-500", environment=oklch).backgroundColor == OKLCH_COLORS["red-500"]
    assert config.style("bg-red-500").backgroundColor == COLORS["red-500"]
    assert config.style("bg-brand").backgroundColor == "#123456"


def test_invalid_color_format_is_rejected() -> None:
    with pytest.raises(ValueError):
        TailwindEnvironment(colorFormat="rgb")  # type: ignore[arg-type]


def test_v4_utility_extensions() -> None:
    sized = tw("size-4")
    assert sized.width == 16 and sized.height == 16
    horizontal = tw("inset-x-2")
    assert horizontal.left == 8 and horizontal.right == 8
    vertical = tw("inset-y-2")
    assert vertical.top == 8 and vertical.bottom == 8
    assert tw("start-4").left == 16
    assert tw("end-4").right == 16
    assert tw("basis-1/2").flexBasis == "50%"
    assert tw("text-balance").textWrap == "balance"
    assert tw("text-pretty").textWrap == "pretty"
    assert tw("place-items-center").placeItems == "center"
    assert tw("justify-self-end").justifySelf == "end"


def test_important_modifier_and_arbitrary_variants() -> None:
    assert tw("!p-4").padding == 16
    assert tw("p-4!").padding == 16
    hovered = TailwindEnvironment(hover=True)
    assert tw("[&:hover]:bg-red-500", environment=hovered).backgroundColor == COLORS["red-500"]
    assert (
        tw("[&:hover]:bg-red-500", environment=TailwindEnvironment(hover=False)).backgroundColor
        is None
    )
    assert (
        tw("[@media(min-width:800px)]:p-4", environment=TailwindEnvironment(width=900)).padding
        == 16
    )
    assert (
        tw("[@media(min-width:800px)]:p-4", environment=TailwindEnvironment(width=500)).padding
        is None
    )


def test_container_normal_and_max_variants() -> None:
    assert tw("@container-normal").containerType == "normal"
    assert tw("@max-md:p-4", environment=TailwindEnvironment(containerWidth=500)).padding == 16
    assert tw("@max-md:p-4", environment=TailwindEnvironment(containerWidth=900)).padding is None


def test_v4_border_side_rounded_and_outline_utilities() -> None:
    assert tw("border-t-2").borderTopWidth == "2px"
    assert tw("border-r-red-500").borderRightColor == COLORS["red-500"]
    horizontal = tw("border-x-4")
    assert horizontal.borderLeftWidth == "4px" and horizontal.borderRightWidth == "4px"
    top = tw("rounded-t-lg")
    assert top.borderTopLeftRadius == 8 and top.borderTopRightRadius == 8
    assert tw("rounded-bl-full").borderBottomLeftRadius == 9999
    assert tw("outline-2").outlineWidth == 2
    assert tw("outline-red-500").outlineColor == COLORS["red-500"]
    assert tw("outline-offset-4").outlineOffset == 16


def test_v4_font_and_text_extensions() -> None:
    assert tw("font-mono").fontFamily == "ui-monospace, SFMono-Regular, monospace"
    assert tw("leading-tight").lineHeight == 1.25
    assert tw("text-5xl").fontSize == 48


def test_tailwind_sheet_dark_and_media_variants() -> None:
    from ruo.css import Environment, MatchNode, resolveStyleSheet
    from ruo.layout import Size

    sheet = tailwindSheet("dark:bg-slate-900")
    node = MatchNode(kind="View", classes=frozenset({"dark:bg-slate-900"}), root=True)
    dark = resolveStyleSheet(
        sheet,
        "dark:bg-slate-900",
        "View",
        viewport=Size(800, 600),
        environment=Environment(colorScheme="dark"),
        matchNode=node,
    )
    light = resolveStyleSheet(
        sheet,
        "dark:bg-slate-900",
        "View",
        viewport=Size(800, 600),
        environment=Environment(colorScheme="light"),
        matchNode=node,
    )
    assert dark.backgroundColor == COLORS["slate-900"]
    assert light.backgroundColor is None


def test_v4_transform_and_transition_utilities() -> None:
    assert tw("rotate-45").transform == "rotate(45deg)"
    assert tw("-rotate-45").transform == "rotate(-45deg)"
    assert tw("scale-110").transform == "scale(1.1)"
    assert tw("translate-x-2").transform == "translateX(8px)"
    assert tw("-translate-y-4").transform == "translateY(-16px)"
    assert tw("origin-top-left").transformOrigin == "0% 0%"
    assert tw("duration-150").transitionDuration == 150
    assert tw("delay-75").transitionDelay == 75
    assert tw("ease-out").transitionTimingFunction == "ease-out"


def test_transform_utilities_compose_across_classes() -> None:
    style = tw("rotate-45 scale-110 translate-x-2 -translate-y-1")
    assert style.transform == ("rotate(45deg) scale(1.1) translateX(8px) translateY(-4px)")
    withOrigin = tw("origin-top-left rotate-45")
    assert withOrigin.transformOrigin == "0% 0%"
    assert withOrigin.transform == "rotate(45deg)"


def test_apply_expands_tailwind_utilities() -> None:
    from ruo.css import MatchNode, resolveStyleSheet, stylesheetFromCss
    from ruo_tailwindcss import TailwindConfig, expandApply

    css = expandApply(".card { @apply flex p-4 bg-red-500; }")
    assert "display: flex;" in css
    sheet = stylesheetFromCss(css)
    node = MatchNode(kind="View", classes=frozenset({"card"}), root=True)
    style = resolveStyleSheet(sheet, "card", "View", matchNode=node)
    assert style.display == "flex"
    assert style.paddingTop == "16px"
    assert style.backgroundColor == "#EF4444"

    config = TailwindConfig.fromCss("@utility card { padding: 8px; }")
    assert "padding-top: 8px;" in expandApply(".x { @apply card; }", config=config)


def test_canonical_utilities_resolve() -> None:
    from ruo.css import resolveStyleSheet, stylesheetFromCss
    from ruo_tailwindcss import css

    sheet = stylesheetFromCss(":root { --primary: #112233; }\n" + css())

    def resolved(name: str, field: str) -> object:
        return getattr(resolveStyleSheet(sheet, name, "View"), field)

    assert resolved("inline-flex", "display") == "inline-flex"
    assert resolved("z-50", "zIndex") == 50
    assert resolved("basis-1/2", "flexBasis") == "50%"
    assert resolved("rounded-l-none", "borderTopLeftRadius") == "0"
    assert resolved("-translate-x-1/2", "transform") == "translate(-50%, 0)"
    composed = resolveStyleSheet(sheet, "translate-x-4 translate-y-2 rotate-45 scale-95", "View")
    assert composed.transform == "translate(16px, 8px) rotate(45deg) scale(0.95)"
    assert resolved("animate-spin", "animation") == "spin 1s linear infinite"
    assert resolved("opacity-40", "opacity") == 0.4
    assert resolved("break-words", "overflowWrap") == "break-word"
    assert resolved("col-span-2", "gridColumn") == "span 2 / span 2"
    assert resolved("row-span-3", "gridRow") == "span 3 / span 3"
    assert "90%" in str(resolved("bg-primary/90", "backgroundColor"))
    assert "spin" in sheet.keyframes


def test_canonical_rules_do_not_leak_into_arbitrary_values() -> None:
    from ruo_tailwindcss import css

    # rotate-[10deg] has no simple template, so it must not become "transform: 10deg".
    assert "transform: 10deg" not in css(["rotate-[10deg]"])


def test_package_covers_the_registry_template() -> None:
    import re
    from importlib.resources import files
    from typing import Any

    from ruo_tailwindcss import css

    source = files("ruo").joinpath("registry_templates/tailwind.pyt").read_text("utf-8")
    namespace: dict[str, Any] = {"__name__": "tailwind_template"}
    exec(compile(source, "tailwind.pyt", "exec"), namespace)

    def names(text: str) -> set[str]:
        return {re.sub(r"\\(.)", r"\1", m) for m in re.findall(r"\.((?:\\.|[\w-])+)", text)}

    missing = sorted(
        name
        for name in names(namespace["tailwindCss"]()) - names(css())
        # Variants are derived from utilities at match time; these colors are
        # ELUI theme tokens, not Tailwind ones.
        if ":" not in name and not re.search(r"brand|success|warning", name)
    )
    assert missing == []
