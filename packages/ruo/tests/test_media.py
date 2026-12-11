"""Tests for the media components and the ruo protocol."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from ruo import Element, Root
from ruo.layout import Size
from ruo.media import Media, mediaKind, parseRuoview, resolveRuoview
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container, size=Size(200, 100)), container


def test_media_kind_from_extension() -> None:
    assert mediaKind("clip.mp4") == "Video"
    assert mediaKind("song.mp3") == "Audio"
    assert mediaKind("logo.svg") == "Image"
    assert mediaKind("report.pdf") == "Embed"
    assert mediaKind("clip.mp4?t=10") == "Video"


def test_parse_ruoview() -> None:
    parsed = parseRuoview("ruo://app/settings?tab=1#top")

    assert parsed.path == "app/settings"
    assert parsed.query == {"tab": "1"}
    assert parsed.fragment == "top"

    with pytest.raises(ValueError, match="not a ruo"):
        parseRuoview("https://example.com")
    with pytest.raises(ValueError, match="without a path"):
        parseRuoview("ruo://")


def test_resolve_ruoview_stays_inside(tmp_path: Path) -> None:
    (tmp_path / "app").mkdir()
    page = tmp_path / "app" / "page.ruo"
    page.write_text("")

    assert resolveRuoview("ruo://app/page.ruo", tmp_path) == page.resolve()
    with pytest.raises(ValueError, match="escapes"):
        resolveRuoview("ruo://../secret", tmp_path)


def test_media_renders_the_matching_host() -> None:
    root, container = makeRoot()
    root.render(Media(src="clip.mp4"))

    node = container.children[0]
    assert isinstance(node, Node)
    assert node.kind == "Video"


def test_media_routes_ruo_to_embed(tmp_path: Path) -> None:
    root, container = makeRoot()
    root.render(Media(src="ruo://app/page", base=tmp_path))

    node = container.children[0]
    assert isinstance(node, Node)
    assert node.kind == "Embed"
    assert node.props["document"] == str((tmp_path / "app/page").resolve())


def test_custom_media_renderer_plugins_and_sources() -> None:
    from ruo import Text
    from ruo.media import registerMediaRenderer, unregisterMediaRenderer

    def renderOffice(src: str, sources: list[Any], **props: Any) -> Element:
        sourceName = src or str(sources[0].get("src", ""))
        return Text(children=[f"office:{sourceName}"])

    registerMediaRenderer(
        "office",
        renderOffice,
        extensions=["docx", "xlsx", "pptx"],
        mimeTypes=[
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        ],
    )
    try:
        rendered = Media(src="report.docx")
        renderedOutput = (
            rendered.type.fn(**rendered.props) if hasattr(rendered.type, "fn") else None
        )
        assert renderedOutput is not None
        assert renderedOutput.type == "Text"
        assert renderedOutput.children[0] == "office:report.docx"

        renderedSources = Media(
            sources=[
                {
                    "src": "slides.pptx",
                    "type": (
                        "application/vnd.openxmlformats-officedocument.presentationml.presentation"
                    ),
                }
            ],
        )
        renderedSourcesOutput = (
            renderedSources.type.fn(**renderedSources.props)
            if hasattr(renderedSources.type, "fn")
            else None
        )
        assert renderedSourcesOutput is not None
        assert renderedSourcesOutput.type == "Text"
        assert renderedSourcesOutput.children[0] == "office:slides.pptx"

        iptvRendered = Media(src="channels.m3u", renderer="office")
        iptvOutput = (
            iptvRendered.type.fn(**iptvRendered.props) if hasattr(iptvRendered.type, "fn") else None
        )
        assert iptvOutput is not None
        assert iptvOutput.type == "Text"
    finally:
        assert unregisterMediaRenderer("office")
