"""The bottom panel: terminal output and its input prompt."""

from __future__ import annotations

from components.Icon import Icon
from ruo import Input, Text, View
from store import PROMPT
from utils import keyName

# Terminal line kind -> theme color name.
LINE_COLORS = {
    "prompt": "keyword",
    "output": "text",
    "error": "red",
    "info": "accent",
    "success": "green",
    "muted": "muted",
}

PANEL_TABS = ("PROBLEMS", "OUTPUT", "DEBUG CONSOLE", "TERMINAL")


def TerminalLine(kind, text, colors):
    """One printed line, colored by kind."""
    return (
        <Text
            style={
                {
                    "fontSize": 12,
                    "fontFamily": "monospace",
                    "whiteSpace": "pre",
                    "lineHeight": "18px",
                    "color": colors[LINE_COLORS.get(kind, "text")],
                }
            }
        >
            {text}
        </Text>
    )


def Terminal(state, actions, colors):
    """The terminal panel with its command input."""
    return (
        <View
            style={
                {
                    "flexDirection": "column",
                    "height": state.panelHeight,
                    "backgroundColor": colors["panel"],
                    "borderTopWidth": 1,
                    "borderTopColor": colors["border"],
                }
            }
        >
            <View
                style={
                    {
                        "flexDirection": "row",
                        "alignItems": "center",
                        "justifyContent": "space-between",
                        "height": 30,
                        "paddingLeft": 12,
                        "paddingRight": 8,
                    }
                }
            >
                <View style={{"flexDirection": "row", "gap": 16}}>
                    {for name in PANEL_TABS:
                        <Text
                            style={
                                {
                                    "fontSize": 11,
                                    "letterSpacing": 0.5,
                                    "color": (
                                        colors["text"] if name == "TERMINAL" else colors["muted"]
                                    ),
                                    "borderBottomWidth": 1,
                                    "borderBottomColor": (
                                        colors["accent"] if name == "TERMINAL" else "transparent"
                                    ),
                                    "paddingBottom": 6,
                                }
                            }
                        >
                            {name}
                        </Text>}
                </View>
                <View style={{"flexDirection": "row", "gap": 8}}>
                    <View role="button" ariaLabel="New terminal" onPress={actions.clearTerminal}>
                        <Icon name="plus" size={14} color={colors["muted"]} />
                    </View>
                    <View role="button" ariaLabel="Close panel" onPress={actions.toggleTerminal}>
                        <Icon name="close" size={14} color={colors["muted"]} />
                    </View>
                </View>
            </View>
            <View
                style={
                    {
                        "flexDirection": "column",
                        "flex": 1,
                        "minHeight": 0,
                        "overflow": "auto",
                        "paddingLeft": 12,
                        "paddingRight": 12,
                        "paddingBottom": 8,
                    }
                }
            >
                {for kind, text in state.terminal:
                    <TerminalLine kind={kind} text={text} colors={colors} />}
                <View style={{"flexDirection": "row", "alignItems": "center", "height": 20}}>
                    <Text
                        style={
                            {
                                "fontSize": 12,
                                "fontFamily": "monospace",
                                "color": colors["green"],
                                "paddingRight": 6,
                            }
                        }
                    >
                        {PROMPT}
                    </Text>
                    <Input
                        className="terminal-input"
                        autoFocus
                        value={state.command}
                        onChange={actions.setCommand}
                        onKeyDown={lambda event: actions.terminalKey(keyName(event))}
                        style={
                            {
                                "flex": 1,
                                "height": 20,
                                "fontSize": 12,
                                "fontFamily": "monospace",
                                "color": colors["text"],
                                "backgroundColor": "transparent",
                                "borderWidth": 0,
                                "paddingLeft": 0,
                            }
                        }
                    />
                </View>
            </View>
        </View>
    )
