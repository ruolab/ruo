# Rendered structure of the WhatsApp-style demo.

from pathlib import Path

from ruo import Element, Root
from ruo.element import el
from ruo.layout import Size
from ruo.link import RouterContext
from ruo_lang.import_hook import install
from ruo_router import Router
from ruo_test import HeadlessBackend, Node, TextNode

ROOT = Path(__file__).resolve().parents[1]
install([ROOT])

from app.index import Home  # noqa: E402  (needs the JSX hook above)
from app.layout import Layout  # noqa: E402
from components.Conversation import Conversation  # noqa: E402


def render(element: Element, size: tuple[int, int] = (1024, 800)) -> Node:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(*size))
    root.render(element)
    return container


def withRouter(element: Element, path: str = "/") -> Element:
    router = Router((), initial=path)
    return RouterContext.provider(value=router, children=(element,))


def texts(node: Node | TextNode) -> str:
    if isinstance(node, TextNode):
        return node.text
    return "".join(texts(child) for child in node.children)


def findByClass(node: Node, class_name: str) -> Node | None:
    if class_name in str(node.props.get("className") or ""):
        return node
    for child in node.children:
        if isinstance(child, Node):
            found = findByClass(child, class_name)
            if found is not None:
                return found
    return None


def findByKind(node: Node, kind: str) -> Node | None:
    if node.kind == kind:
        return node
    for child in node.children:
        if isinstance(child, Node):
            found = findByKind(child, kind)
            if found is not None:
                return found
    return None


def test_home_lists_the_conversations() -> None:
    container = render(withRouter(el(Home, params={})))
    page = texts(container)
    assert "Famille ❤️" in page
    assert "Awa Diallo" in page
    assert "Équipe Ruo" in page


def test_conversation_shows_the_messages_and_composer() -> None:
    container = render(withRouter(el(Conversation, chatId="awa"), "/chat/awa"))
    page = texts(container)
    assert "Le contrat est signé ✅" in page
    assert "Message vocal" not in page  # the voice note renders as a waveform
    composer = findByKind(container, "Input")
    assert composer is not None
    assert composer.props["placeholder"] == "Tapez un message"


def test_shell_is_desktop_first() -> None:
    def shell(width: int) -> Node:
        router = Router((), initial="/")
        element = RouterContext.provider(
            value=router,
            children=(el(Layout, children=(el(Home, params={}),)),),
        )
        return render(element, (width, 844))

    desktop = shell(1200)
    rail = findByClass(desktop, "wa-rail")
    assert rail is not None
    assert rail.props["style"].display != "none"

    mobile = shell(390)
    rail = findByClass(mobile, "wa-rail")
    assert rail is not None
    assert rail.props["style"].display == "none"
    header = findByClass(mobile, "wa-mobile-header")
    assert header is not None
    assert header.props["style"].display == "flex"


def test_chat_screen_hides_the_mobile_tabs() -> None:
    router = Router((), initial="/chat/awa")
    element = RouterContext.provider(
        value=router,
        children=(el(Layout, children=(el(Conversation, chatId="awa"),)),),
    )
    container = render(element, (390, 844))
    assert findByClass(container, "wa-mobile-header") is None
    assert "Le contrat est signé ✅" in texts(container)
