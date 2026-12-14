"""Custom media renderer registry."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from ruo.element import Element
from ruo.media.kind import _suffix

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


def _mimeType(value: Any) -> str:
    return str(value or "").split(";", 1)[0].strip().lower()


def _rendererName(requested: str | None, src: str, mimeType: str | None) -> str | None:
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
