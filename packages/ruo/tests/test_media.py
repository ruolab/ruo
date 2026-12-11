"""Tests for the media components and the ruoview protocol."""

from __future__ import annotations

from pathlib import Path

import pytest

from ruo import Root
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
    parsed = parseRuoview("ruoview://app/settings?tab=1#top")

    assert parsed.path == "app/settings"
    assert parsed.query == {"tab": "1"}
    assert parsed.fragment == "top"

    with pytest.raises(ValueError, match="not a ruoview"):
        parseRuoview("https://example.com")
    with pytest.raises(ValueError, match="without a path"):
        parseRuoview("ruoview://")


def test_resolve_ruoview_stays_inside(tmp_path: Path) -> None:
    (tmp_path / "app").mkdir()
    page = tmp_path / "app" / "page.ruo"
    page.write_text("")

    assert resolveRuoview("ruoview://app/page.ruo", tmp_path) == page.resolve()
    with pytest.raises(ValueError, match="escapes"):
        resolveRuoview("ruoview://../secret", tmp_path)


def test_media_renders_the_matching_host() -> None:
    root, container = makeRoot()
    root.render(Media(src="clip.mp4"))

    node = container.children[0]
    assert isinstance(node, Node)
    assert node.kind == "Video"


def test_media_routes_ruoview_to_embed(tmp_path: Path) -> None:
    root, container = makeRoot()
    root.render(Media(src="ruoview://app/page", base=tmp_path))

    node = container.children[0]
    assert isinstance(node, Node)
    assert node.kind == "Embed"
    assert node.props["document"] == str((tmp_path / "app/page").resolve())
