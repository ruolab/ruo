"""The `Media` component: pick a renderer or host kind for a source."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from ruo.element import Element
from ruo.media.elements import Audio, Embed, Video
from ruo.media.kind import mediaKind
from ruo.media.registry import (
    _MEDIA_RENDERERS,
    MediaRenderer,
    MediaSource,
    _mimeType,
    _rendererName,
)
from ruo.media.ruoview import resolveRuoview


def _sourceSrc(source: MediaSource) -> str:
    for key in ("src", "url", "href", "path", "file"):
        value = source.get(key)
        if value:
            return str(value)
    return ""


def Media(
    src: str = "",
    *,
    base: str | Path | None = None,
    sources: Sequence[MediaSource | str] | None = None,
    **props: Any,
) -> Element:
    """Render `Image`, `Video`, `Audio`, `Embed`, or a custom `renderer`.

    `sources`, `srcset`, `poster`, `type`, `captions`, `subtitles`, `sandbox`,
    `allow`, `loading`, `srcDoc`, and other props are forwarded. No URL scheme
    is rejected: `http`, `https`, `data`, `blob`, `file`, `ftp`, `ws`, `wss`,
    custom schemes and local paths all reach the selected renderer unchanged.
    Built-in native playback + document conversion are renderer-specific;
    custom renderers can handle `docx`, `xlsx`, `pptx`, `m3u`, `m3u8`, `ipv`,
    `iptv`, etc.
    """
    sourceList = list(sources or [])
    if not src and sourceList:
        first = sourceList[0]
        src = _sourceSrc(first) if isinstance(first, Mapping) else str(first)
    mimeType = props.pop("type", None)
    if mimeType is None and sourceList and isinstance(sourceList[0], Mapping):
        mimeType = sourceList[0].get("type", sourceList[0].get("mimeType"))
    rendererProp = props.pop("renderer", None)
    requestedRenderer = rendererProp if isinstance(rendererProp, str) else None
    renderFn: MediaRenderer | None = rendererProp if callable(rendererProp) else None
    rendererName = _rendererName(requestedRenderer, src, _mimeType(mimeType))
    if renderFn is None and rendererName is not None:
        plugin = _MEDIA_RENDERERS.get(rendererName)
        if plugin is None:
            raise ValueError(f"unknown media renderer: {rendererName}")
        renderFn = plugin.render
    renderProps = {
        **props,
        "src": src,
        "sources": sourceList,
    }
    if mimeType is not None:
        renderProps["type"] = mimeType
    if src.startswith("ruo://"):
        document = resolveRuoview(src, base)
        renderProps["document"] = str(document)
    if renderFn is not None:
        return renderFn(**renderProps)
    if src.startswith("ruo://"):
        return Embed(**renderProps)
    kind = mediaKind(src)
    if kind == "Video":
        return Video(**renderProps)
    if kind == "Audio":
        return Audio(**renderProps)
    if kind == "Image":
        from ruo import Image

        return Image(**renderProps)
    return Embed(**renderProps)
