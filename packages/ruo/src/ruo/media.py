"""Media host components and the ruo:// protocol."""

from __future__ import annotations

import urllib.parse
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ruo.element import Element, HostComponent, component

__all__ = [
    "Audio",
    "Embed",
    "Media",
    "MediaRendererPlugin",
    "MediaSource",
    "RuoViewUrl",
    "Video",
    "listMediaRenderers",
    "mediaKind",
    "parseRuoview",
    "registerMediaPlugin",
    "registerMediaRenderer",
    "resolveRuoview",
    "unregisterMediaRenderer",
]

Video = HostComponent("Video")
Audio = HostComponent("Audio")
Embed = HostComponent("Embed")

_VIDEO = {"mp4", "webm", "mkv", "mov", "avi", "m4v", "ogv"}
_AUDIO = {"mp3", "wav", "ogg", "flac", "m4a", "aac", "opus"}
_IMAGE = {"png", "jpg", "jpeg", "gif", "webp", "svg", "bmp"}

MediaSource = Mapping[str, Any]
MediaRenderer = Callable[..., Element]


@dataclass
class MediaRendererPlugin:
    """A named media renderer + extension / MIME matching."""

    name: str
    render: MediaRenderer
    extensions: tuple[str, ...] = ()
    mimeTypes: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        self.extensions = tuple(extension.lower().lstrip(".") for extension in self.extensions)
        self.mimeTypes = tuple(mimeType.lower() for mimeType in self.mimeTypes)


_MEDIA_RENDERERS: dict[str, MediaRendererPlugin] = {}


def registerMediaRenderer(
    name: str,
    renderer: MediaRenderer,
    *,
    extensions: Sequence[str] = (),
    mimeTypes: Sequence[str] = (),
) -> MediaRendererPlugin:
    """Register a custom renderer; it receives all `Media` props + `sources`."""
    plugin = MediaRendererPlugin(name, renderer, tuple(extensions), tuple(mimeTypes))
    _MEDIA_RENDERERS[name] = plugin
    return plugin


def registerMediaPlugin(plugin: MediaRendererPlugin) -> MediaRendererPlugin:
    """Register a ready-made `MediaRendererPlugin`."""
    _MEDIA_RENDERERS[plugin.name] = plugin
    plugin.__post_init__()
    return plugin


def unregisterMediaRenderer(name: str) -> bool:
    """Remove a renderer registered by `registerMediaRenderer`."""
    return _MEDIA_RENDERERS.pop(name, None) is not None


def listMediaRenderers() -> list[MediaRendererPlugin]:
    """Return registered custom renderers in registration order."""
    return list(_MEDIA_RENDERERS.values())


def _suffix(src: str) -> str:
    clean = src.split("?", 1)[0].split("#", 1)[0].lower()
    return clean.rsplit(".", 1)[-1] if "." in clean else ""


def _mimeType(value: Any) -> str:
    return str(value or "").split(";", 1)[0].strip().lower()


def _rendererName(
    requested: str | None,
    src: str,
    mimeType: str | None,
) -> str | None:
    if requested:
        return requested
    suffix = _suffix(src)
    normalizedMime = _mimeType(mimeType)
    for plugin in _MEDIA_RENDERERS.values():
        if suffix and suffix in plugin.extensions:
            return plugin.name
        if normalizedMime and normalizedMime in plugin.mimeTypes:
            return plugin.name
    return None


def _sourceSrc(source: MediaSource) -> str:
    for key in ("src", "url", "href", "path", "file"):
        value = source.get(key)
        if value:
            return str(value)
    return ""


def mediaKind(src: str) -> str:
    """The host kind for *src*: Video, Audio, Image or Embed."""
    text = src.split("?", 1)[0].split("#", 1)[0].lower()
    suffix = text.rsplit(".", 1)[-1] if "." in text else ""
    if suffix in _VIDEO:
        return "Video"
    if suffix in _AUDIO:
        return "Audio"
    if suffix in _IMAGE:
        return "Image"
    return "Embed"


@dataclass(frozen=True)
class RuoViewUrl:
    """A parsed ``ruo://`` URL."""

    path: str
    query: dict[str, str] = field(default_factory=dict)
    fragment: str = ""


def parseRuoview(url: str) -> RuoViewUrl:
    """Parse a ``ruo://`` URL into a path, query and fragment."""
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "ruo":
        raise ValueError(f"not a ruo URL: {url}")
    path = f"{parsed.netloc}{parsed.path}" if parsed.netloc else parsed.path
    path = path.lstrip("/")
    if not path:
        raise ValueError(f"ruo URL without a path: {url}")
    return RuoViewUrl(
        path=path,
        query=dict(urllib.parse.parse_qsl(parsed.query)),
        fragment=parsed.fragment,
    )


def resolveRuoview(url: str, base: str | Path | None = None) -> Path:
    """Resolve a ``ruo://`` URL to a path, refusing to escape *base*."""
    parsed = parseRuoview(url)
    root = Path(base or ".").resolve()
    target = (root / parsed.path).resolve()
    if target != root and root not in target.parents:
        raise ValueError(f"ruo URL escapes the app root: {url}")
    return target


@component
def Media(
    src: str = "",
    *,
    base: str | Path | None = None,
    sources: Sequence[MediaSource | str] | None = None,
    **props: Any,
) -> Element:
    """Render `Image`, `Video`, `Audio`, `Embed`, or a custom `renderer`.

    `sources`, `srcset`, `poster`, `type`, `captions`, `subtitles`, `sandbox`,
    `allow`, `loading`, `srcDoc`, and other props are forwarded. Built-in native
    playback + document conversion are renderer-specific; custom renderers can
    handle `docx`, `xlsx`, `pptx`, `m3u`, `m3u8`, `ipv`, `iptv`, etc.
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
    document: Path | None = None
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
