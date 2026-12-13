"""Extended selector matching and generated pseudo-element checks."""

from __future__ import annotations

from ruo import Root, Text, View
from ruo.css import MatchNode, parseSelector, resolveStyleSheet, stylesheetFromCss
from ruo_test import HeadlessBackend, Node, TextNode, toDict


def renderedTexts(node: Node | TextNode | str | object) -> list[str]:
    if isinstance(node, str):
        return [node]
    if isinstance(node, TextNode):
        return [node.text]
    if not isinstance(node, Node):
        return []
    output: list[str] = []
    for child in node.children:
        output.extend(renderedTexts(child))
    return output


def test_runtime_pseudo_state_tracking_follows_hover_and_focus() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        styles=stylesheetFromCss(
            """
            View:hover { opacity: .25; }
            View:focus { width: 7px; }
            """
        ),
    )
    root.render(View(children=[Text(children=["x"])]))
    viewNode = container.children[0]
    assert isinstance(viewNode, Node)
    assert callable(viewNode.props.get("onHover"))
    assert callable(viewNode.props.get("onFocus"))

    viewNode.props["onHover"](True)
    viewNode = container.children[0]
    assert isinstance(viewNode, Node)
    assert viewNode.props["style"].opacity == 0.25

    viewNode.props["onFocus"](True)
    viewNode = container.children[0]
    assert isinstance(viewNode, Node)
    assert viewNode.props["style"].width == "7px"

    viewNode.props["onHover"](False)
    viewNode = container.children[0]
    assert isinstance(viewNode, Node)
    assert viewNode.props["style"].opacity is None
    assert viewNode.props["style"].width == "7px"


def test_attribute_selector_operators_and_case() -> None:
    node = MatchNode(
        kind="View",
        attributes={
            "data-tags": "one two",
            "lang": "en-US",
            "data-prefix": "Hello World",
            "data-suffix": "World Hello",
            "data-substring": "xxhelloxx",
            "title": "Bonjour",
        },
    )
    for selector in (
        "[data-tags]",
        '[data-tags~="two"]',
        '[lang|="en"]',
        '[data-prefix^="Hello"]',
        '[data-suffix$="Hello"]',
        '[data-substring*="hello"]',
        '[title="bonjour" i]',
    ):
        parsed = parseSelector(selector)
        assert parsed is not None
        assert parsed.matches(None, None, frozenset(), node=node), selector


def test_pseudo_classes_and_structural_selectors() -> None:
    first = MatchNode(kind="Text", classes=frozenset({"a"}))
    second = MatchNode(kind="Text", classes=frozenset({"b"}), previousSiblings=(first,))
    third = MatchNode(kind="View", previousSiblings=(first, second), siblingCount=3, typeCount=2)
    checked = MatchNode(
        kind="Input", checked=True, disabled=True, required=True, pseudo=frozenset({"hover"})
    )

    assert parseSelector(".a + .b").matches(None, None, frozenset(), node=second)  # type: ignore[union-attr]
    assert parseSelector(".a ~ View").matches(None, None, frozenset(), node=third)  # type: ignore[union-attr]
    assert parseSelector(":nth-child(3)").matches(None, None, frozenset(), node=third)  # type: ignore[union-attr]
    assert parseSelector(":nth-of-type(1)").matches(None, None, frozenset(), node=third)  # type: ignore[union-attr]
    for selector in (":checked", ":disabled", ":required", ":hover", ":not(:enabled)"):
        parsed = parseSelector(selector)
        assert parsed is not None
        assert parsed.matches(None, None, frozenset(), node=checked), selector

    nested = MatchNode(kind="View", children=(MatchNode(kind="Image"),))
    assert parseSelector(":has(Image)").matches(None, None, frozenset(), node=nested)  # type: ignore[union-attr]

    laterSibling = MatchNode(kind="View", classes=frozenset({"later"}))
    nextSibling = MatchNode(
        kind="View",
        classes=frozenset({"next"}),
        followingSiblings=(laterSibling,),
    )
    first = MatchNode(
        kind="View",
        followingSiblings=(nextSibling, laterSibling),
    )
    for selector in (":has(+ .next)", ":has(~ .later)", ":has(+ View.next ~ View)"):
        parsed = parseSelector(selector)
        assert parsed is not None
        assert parsed.matches(None, None, frozenset(), node=first), selector
    assert not parseSelector(":has(+ .missing)").matches(  # type: ignore[union-attr]
        None, None, frozenset(), node=first
    )


def test_runtime_applies_complex_and_pseudo_element_styles() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        styles=stylesheetFromCss(
            """
            View.card > Text.title { color: #FF0000; }
            View.card > Text.title + Text.detail { color: #00FF00; }
            [data-x="1"] { width: 4px; }
            View.card::before { content: "Prefix "; }
            View.card::after { content: attr(data-suffix); }
            View:checked { opacity: .5; }
            Text:required { height: 1px; }
            """
        ),
    )
    root.render(
        View(
            className="card",
            checked=True,
            **{"data-x": "1", "data-suffix": "suffix"},
            children=[
                Text(className="title", children=["Title"]),
                Text(className="detail", children=["Detail"], required=True),
            ],
        )
    )
    viewNode = container.children[0]
    assert isinstance(viewNode, Node)
    rendered = repr(toDict(viewNode))
    assert "Prefix" in rendered
    assert "suffix" in rendered
    texts = renderedTexts(viewNode)
    assert texts.index("Prefix ") < texts.index("Title") < texts.index("suffix")
    assert viewNode.props["style"].opacity == 0.5
    assert viewNode.props["style"].width == "4px"
    title = next(
        child
        for child in viewNode.children
        if isinstance(child, Node)
        and child.kind == "Text"
        and child.props.get("className") == "title"
    )
    assert isinstance(title, Node)
    assert title.props["style"].color == "#FF0000"
    detail = next(
        child
        for child in viewNode.children
        if isinstance(child, Node)
        and child.kind == "Text"
        and child.props.get("className") == "detail"
    )
    assert isinstance(detail, Node)
    assert detail.props["style"].color == "#00FF00"
    assert detail.props["style"].height == "1px"


def test_style_cache_tells_sibling_positions_apart() -> None:
    sheet = stylesheetFromCss(".x ~ View { width: 5px; } View:nth-child(2) { height: 7px; }")
    first = MatchNode(kind="View", classes=frozenset({"x"}), siblingCount=3, typeCount=3)
    second = MatchNode(kind="View", previousSiblings=(first,), siblingCount=3, typeCount=3)
    third = MatchNode(kind="View", previousSiblings=(first, second), siblingCount=3, typeCount=3)
    assert resolveStyleSheet(sheet, kind="View", matchNode=second).height == "7px"
    assert resolveStyleSheet(sheet, kind="View", matchNode=third).height is None
    assert resolveStyleSheet(sheet, kind="View", matchNode=third).width == "5px"

    # Hand-built siblings that do not chain must not share a cache entry.
    plain = MatchNode(kind="View", siblingCount=3, typeCount=3)
    withX = MatchNode(kind="View", previousSiblings=(first, plain), siblingCount=3, typeCount=3)
    other = MatchNode(kind="View", siblingCount=3, typeCount=3)
    withoutX = MatchNode(kind="View", previousSiblings=(other, plain), siblingCount=3, typeCount=3)
    assert resolveStyleSheet(sheet, kind="View", matchNode=withX).width == "5px"
    assert resolveStyleSheet(sheet, kind="View", matchNode=withoutX).width is None


def test_tailwind_state_variants_are_derived_from_utilities() -> None:
    sheet = stylesheetFromCss(".bg-a { background-color: red; } .opacity-50 { opacity: 0.5; }")

    def resolved(classes: str, **state: object) -> object:
        node = MatchNode(kind="View", classes=frozenset(classes.split()), **state)  # type: ignore[arg-type]
        return resolveStyleSheet(sheet, classes, "View", matchNode=node)

    assert resolved("hover:bg-a", pseudo=frozenset({"hover"})).backgroundColor == "red"  # type: ignore[attr-defined]
    assert resolved("hover:bg-a").backgroundColor is None  # type: ignore[attr-defined]
    assert resolved("disabled:opacity-50", disabled=True).opacity == 0.5  # type: ignore[attr-defined]
    assert resolved("unknown:bg-a", pseudo=frozenset({"hover"})).backgroundColor is None  # type: ignore[attr-defined]


def test_placeholder_variant_styles_the_input_placeholder() -> None:
    from ruo import Input

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, styles=stylesheetFromCss(".text-muted { color: #777777; }"))
    root.render(Input(className="placeholder:text-muted", placeholder="Name"))
    node = container.children[0]
    assert isinstance(node, Node)
    placeholder = node.props.get("_placeholderStyle")
    assert placeholder is not None and placeholder.color == "#777777"


def test_has_following_sibling_matches_in_the_runtime() -> None:
    from ruo import View

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        styles=stylesheetFromCss(".a:has(+ .b) { opacity: 0.5; } .c { opacity: 1; }"),
    )
    root.render(View(children=[View(className="a"), View(className="b"), View(className="a")]))
    parent = container.children[0]
    assert isinstance(parent, Node)
    first, _, last = parent.children
    assert isinstance(first, Node) and isinstance(last, Node)
    assert first.props["style"].opacity == 0.5
    style = last.props.get("style")
    assert style is None or style.opacity is None
