"""One message bubble, incoming or outgoing, text or voice."""

from __future__ import annotations

from ruo import Text, View
from ruo.style import Style

from components.Icons import Icon
from utils.cn import cn

_AUTHOR_COLORS = {
    "Maman": "#e57f3a",
    "Papa": "#7d4cdb",
    "Awa": "#c94f7c",
    "Yann": "#1f7a8c",
    "Espoir": "#00a884",
    "Nina": "#d94f70",
    "Tom": "#5b6ee1",
    "Sam": "#3f7d3f",
}

# A deterministic waveform, so the voice note looks the same on every render.
_WAVE = (6, 12, 8, 14, 10, 5, 13, 9, 11, 7, 15, 8, 6, 12, 9, 4, 10, 13, 7, 11)


def _meta(message: dict):
    """The time and, for outgoing messages, the delivery ticks."""
    if message["mine"]:
        if message["status"] == "read":
            ticks = Icon("check-double", size=15, color="#53bdeb")
        elif message["status"] == "delivered":
            ticks = Icon("check-double", size=15, color="#8696a0")
        else:
            ticks = Icon("check", size=15, color="#8696a0")
    else:
        ticks = None
    return View(
        className="wa-bubble-meta",
        children=[Text(className="wa-bubble-time", children=[message["time"]]), ticks],
    )


def _content(message: dict):
    if message["kind"] == "voice":
        return View(
            className="wa-voice",
            children=[
                View(
                    className="wa-voice-play",
                    children=[Icon("play", size=15, color="#ffffff")],
                ),
                View(
                    className="wa-wave",
                    children=[
                        View(className="wa-wave-bar", style=Style(height=height))
                        for height in _WAVE
                    ],
                ),
                Text(className="wa-voice-duration", children=[message["duration"]]),
            ],
        )
    return Text(className="wa-bubble-text", children=[message["text"]])


def MessageBubble(message: dict, chat: dict):
    """A bubble aligned left (incoming) or right (outgoing)."""
    mine = message["mine"]
    author = message["author"]
    return (
        <View className={cn("wa-bubble", "wa-bubble-out" if mine else "wa-bubble-in")}>
            {(
                Text(
                    className="wa-bubble-author",
                    style=Style(color=_AUTHOR_COLORS.get(author, "#00a884")),
                    children=[author],
                )
            ) if author and not mine else None}
            {_content(message)}
            {_meta(message)}
        </View>
    )
