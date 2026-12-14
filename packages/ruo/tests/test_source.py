"""Tests for bounded source loading."""

from __future__ import annotations

from pathlib import Path

import pytest

from ruo.source import createBlobUrl, readSourceBytes, releaseBlobUrl, sourceScheme


def test_data_urls_base64_percent_and_utf8() -> None:
    assert readSourceBytes("data:text/plain,hello%20world") == b"hello world"
    assert readSourceBytes("data:text/plain;base64,aGVsbG8=") == b"hello"
    assert readSourceBytes("data:text/plain;charset=utf-8,caf%C3%A9") == "café".encode()


def test_local_files_and_bounded_reads(tmp_path: Path) -> None:
    source = tmp_path / "source.bin"
    source.write_bytes(b"abc")
    assert readSourceBytes(str(source)) == b"abc"
    assert readSourceBytes(source.as_uri()) == b"abc"
    assert readSourceBytes(str(source), maxBytes=2) is None
    assert readSourceBytes("data:text/plain,abc", maxBytes=2) is None
    assert readSourceBytes("data:text/plain,abc", maxBytes=3) == b"abc"
    assert readSourceBytes(str(tmp_path / "missing")) is None


def test_session_blob_urls() -> None:
    url = createBlobUrl(b"hello", mimeType="text/plain")
    assert sourceScheme(url) == "blob"
    assert readSourceBytes(url) == b"hello"
    assert releaseBlobUrl(url)
    assert not releaseBlobUrl(url)
    assert readSourceBytes(url) is None


def test_no_scheme_whitelist_for_component_source_values() -> None:
    custom = "web+custom://example/path"
    assert sourceScheme(custom) == "web+custom"
    assert readSourceBytes(custom) is None


def test_image_video_audio_embed_media_and_link_forward_any_url_scheme() -> None:
    from ruo import Element, Image, Link, Root, View
    from ruo.layout import Size
    from ruo.media import Audio, Embed, Media, Video
    from ruo_test import HeadlessBackend, toDict

    urls = [
        "http://example.com/source",
        "https://example.com/source",
        "ftp://example.com/source",
        "ws://example.com/source",
        "wss://example.com/source",
        "data:application/octet-stream;base64,aGVsbG8=",
        "blob:https://example.com/4d4f0f4e",
        "file:///tmp/source",
        "mailto:user@example.com",
        "tel:+123456789",
        "web+custom://example/source",
    ]
    for url in urls:
        backend = HeadlessBackend()
        container = backend.createRoot()
        root = Root(backend, container, size=Size(200, 100))
        root.render(
            View(
                children=[
                    Image(src=url),
                    Video(src=url),
                    Audio(src=url),
                    Embed(src=url),
                    Media(src=url),
                    Link(href=url, children="link"),
                ]
            )
        )
        assert url in repr(toDict(container))

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    captured: dict[str, object] = {}

    def renderMedia(**props: object) -> Element:
        captured.update(props)
        return View(children=[])

    root.render(Media(src="web+custom://example/audio.mp3", renderer=renderMedia))
    assert captured["src"] == "web+custom://example/audio.mp3"


def test_media_source_mappings_and_srcset_are_forwarded() -> None:
    from ruo import Root, View
    from ruo.layout import Size
    from ruo.media import Media
    from ruo_test import HeadlessBackend, toDict

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    source = {"src": "https://example.com/image.png", "type": "image/png"}
    root.render(
        View(
            children=[
                Media(
                    src="https://example.com/image.png",
                    sources=[source],
                    srcset="https://example.com/image.png 1x, https://example.com/image@2x.png 2x",
                )
            ]
        )
    )
    output = repr(toDict(container))
    assert "https://example.com/image.png" in output
    assert "https://example.com/image@2x.png 2x" in output


def test_canvas_image_source_protocols_are_not_rewritten() -> None:
    from ruo.canvas import renderCanvasSvg

    for url in ("https://example.com/a", "http://example.com/a", "data:image/png;base64,x"):
        svg = renderCanvasSvg([{"kind": "image", "href": url, "width": 1, "height": 1}])
        assert url in svg or url.replace("&", "&amp;") in svg


def test_windows_drive_paths_have_no_scheme() -> None:
    from ruo.source import sourceScheme

    assert sourceScheme("D:\\a\\image.png") == ""
    assert sourceScheme("C:/a/image.png") == ""
    assert sourceScheme("data:text/plain,hi") == "data"
    assert sourceScheme("https://x.test/a.png") == "https"


def test_file_uri_with_a_drive_letter_reads_the_drive_path(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import ruo.source.readers as readers

    seen: list[Path] = []

    def record(path: Path, maxBytes: int) -> bytes:
        seen.append(path)
        return b""

    monkeypatch.setattr(readers, "_readFile", record)
    readers.readSourceBytes("file:///D:/a/source.bin")
    assert seen == [Path("D:/a/source.bin")]
