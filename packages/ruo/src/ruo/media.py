"""Media host components and the ruoview:// protocol."""

from __future__ import annotations

import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ruo.element import Element, HostComponent, component

__all__ = [
    "Audio",
    "Embed",
    "Media",
    "RuoViewUrl",
    "Video",
    "mediaKind",
    "parseRuoview",
    "resolveRuoview",
]

Video = HostComponent("Video")
Audio = HostComponent("Audio")
Embed = HostComponent("Embed")

_VIDEO = {"mp4", "webm", "mkv", "mov", "avi", "m4v", "ogv"}
_AUDIO = {"mp3", "wav", "ogg", "flac", "m4a", "aac", "opus"}
_IMAGE = {"png", "jpg", "jpeg", "gif", "webp", "svg", "bmp"}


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
    """A parsed ``ruoview://`` URL."""

    path: str
    query: dict[str, str] = field(default_factory=dict)
    fragment: str = ""


def parseRuoview(url: str) -> RuoViewUrl:
    """Parse a ``ruoview://`` URL into a path, query and fragment."""
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "ruoview":
        raise ValueError(f"not a ruoview URL: {url}")
    path = f"{parsed.netloc}{parsed.path}" if parsed.netloc else parsed.path
    path = path.lstrip("/")
    if not path:
        raise ValueError(f"ruoview URL without a path: {url}")
    return RuoViewUrl(
        path=path,
        query=dict(urllib.parse.parse_qsl(parsed.query)),
        fragment=parsed.fragment,
    )


def resolveRuoview(url: str, base: str | Path | None = None) -> Path:
    """Resolve a ``ruoview://`` URL to a path, refusing to escape *base*."""
    parsed = parseRuoview(url)
    root = Path(base or ".").resolve()
    target = (root / parsed.path).resolve()
    if target != root and root not in target.parents:
        raise ValueError(f"ruoview URL escapes the app root: {url}")
    return target


@component
def Media(src: str, *, base: str | Path | None = None, **props: Any) -> Element:
    """Render the host component matching *src* (Video, Audio, Image or Embed)."""
    if src.startswith("ruoview://"):
        document = resolveRuoview(src, base)
        return Embed(src=src, document=str(document), **props)
    kind = mediaKind(src)
    if kind == "Video":
        return Video(src=src, **props)
    if kind == "Audio":
        return Audio(src=src, **props)
    if kind == "Image":
        from ruo import Image

        return Image(src=src, **props)
    return Embed(src=src, **props)
