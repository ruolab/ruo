"""The command palette overlay: a query input over matching commands."""

from __future__ import annotations

from components.styles import field
from ruo import Input, Text, View
from store import paletteWindow
from utils import keyName


def Match(selected, command, actions, colors):
    """One palette entry; the selected match is highlighted."""
    return (
        <View
            className="row"
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "justifyContent": "space-between",
                    "height": 26,
                    "paddingLeft": 10,
                    "paddingRight": 10,
                    "backgroundColor": colors["selection"] if selected else "transparent",
                }
            }
            onPress={lambda: actions.runPalette(command.action)}
        >
            <Text style={{"fontSize": 13, "color": colors["text"]}}>{command.label}</Text>
            {<Text style={{"fontSize": 11, "color": colors["faint"]}}>{command.hint}</Text>
            if command.hint
            else None}
        </View>
    )


def Palette(state, actions, colors):
    """The palette over a dimmed editor, rendered only while open."""
    if not state.paletteOpen:
        return <View />
    start, matches = paletteWindow(state)
    return [
        <View
            key="scrim"
            style={
                {
                    "position": "absolute",
                    "top": 0,
                    "left": 0,
                    "right": 0,
                    "bottom": 0,
                    "backgroundColor": "rgba(0, 0, 0, 0.35)",
                    "zIndex": 40,
                }
            }
            onPress={actions.closePalette}
        />,
        <View
            key="palette"
            style={
                {
                    "position": "absolute",
                    "top": 50,
                    "left": 0,
                    "right": 0,
                    "alignItems": "center",
                    "zIndex": 50,
                }
            }
        >
            <View
                style={
                    {
                        "width": 560,
                        "maxWidth": "90%",
                        "backgroundColor": colors["sidebar"],
                        "borderWidth": 1,
                        "borderColor": colors["border"],
                        "borderRadius": 4,
                        "boxShadow": "0 6px 20px rgba(0, 0, 0, 0.5)",
                        "overflow": "hidden",
                    }
                }
            >
                <Input
                    className="palette-input"
                    autoFocus
                    value={state.paletteQuery}
                    placeholder="Type a command or a file name"
                    onChange={actions.setQuery}
                    onKeyDown={lambda event: actions.paletteKey(keyName(event))}
                    style={field(colors, height=32, fontSize=13, radius=0, paddingLeft=8)}
                />
                <View style={{"flexDirection": "column"}}>
                    {for index, command in enumerate(matches):
                        <Match
                            selected={start + index == state.paletteIndex}
                            command={command}
                            actions={actions}
                            colors={colors}
                        />}
                </View>
            </View>
        </View>,
    ]
