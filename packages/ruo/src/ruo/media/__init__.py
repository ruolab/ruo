"""Media host components and the ruo:// protocol."""

from ruo.media.component import Media
from ruo.media.elements import Audio, Embed, Video
from ruo.media.kind import mediaKind
from ruo.media.registry import (
    MediaRendererPlugin,
    MediaSource,
    listMediaRenderers,
    registerMediaPlugin,
    registerMediaRenderer,
    unregisterMediaRenderer,
)
from ruo.media.ruoview import RuoViewUrl, parseRuoview, resolveRuoview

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
