"""The blue status bar at the bottom."""

from __future__ import annotations

from components.Icon import Icon
from ruo import Text, View
from workspace import languageOf


def Segment(text, colors, icon=None, onPress=None):
    """One status bar item."""
    return (
        <View
            role={"button" if onPress else None}
            ariaLabel={text or icon}
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 4,
                    "paddingLeft": 8,
                    "paddingRight": 8,
                    "height": "100%",
                }
            }
            onPress={onPress}
        >
            {icon and <Icon name={icon} size={12} color={colors["textStrong"]} />}
            <Text style={{"fontSize": 12, "color": colors["textStrong"]}}>{text}</Text>
        </View>
    )


def StatusBar(state, actions, colors):
    """Branch, problems, cursor position and file metadata."""
    line, column = state.cursor[0] + 1, state.cursor[1] + 1
    selection = state.selection
    selected = f" ({len(state.selectedText)} selected)" if selection is not None else ""
    language = languageOf(state.active).capitalize() if state.active else "Plain Text"
    return (
        <View
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "justifyContent": "space-between",
                    "height": 22,
                    "backgroundColor": colors["status"],
                }
            }
        >
            <View style={{"flexDirection": "row", "alignItems": "center", "height": "100%"}}>
                <Segment
                    text="main*"
                    colors={colors}
                    icon="git"
                    onPress={lambda: actions.activity("source")}
                />
                <Segment
                    text="0"
                    colors={colors}
                    icon="error"
                    onPress={actions.toggleTerminal}
                />
                <Segment
                    text="2"
                    colors={colors}
                    icon="warning"
                    onPress={actions.toggleTerminal}
                />
                <Segment text="Ruo 1.4.0" colors={colors} />
            </View>
            <View style={{"flexDirection": "row", "alignItems": "center", "height": "100%"}}>
                <Segment text={f"Ln {line}, Col {column}{selected}"} colors={colors} />
                <Segment text="Spaces: 4" colors={colors} />
                <Segment text="UTF-8" colors={colors} />
                <Segment text="LF" colors={colors} />
                <Segment text={language} colors={colors} onPress={actions.openPalette} />
                <Segment text="" colors={colors} icon="bell" onPress={actions.openPalette} />
                <Segment text="rs-code" colors={colors} icon="account" />
            </View>
        </View>
    )
