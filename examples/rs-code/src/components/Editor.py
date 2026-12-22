"""The editor area: breadcrumb, code lines with a gutter, and a minimap."""

from __future__ import annotations

from components.Icon import Icon
from ruo import Text, View
from syntax import segments, tokenize
from utils import keyName

# Token kind -> theme color name.
TOKEN_COLORS = {
    "plain": "text",
    "keyword": "keyword",
    "control": "control",
    "string": "string",
    "comment": "comment",
    "number": "number",
    "function": "function",
    "type": "type",
    "constant": "constant",
    "operator": "operator",
    "decorator": "decorator",
    "property": "property",
    "value": "variable",
    "tag": "tag",
}

LINE_HEIGHT = 20
GUTTER_WIDTH = 52
CHAR_WIDTH = 7.8  # 13 px monospace advance: turns a click x into a column


def tokenColor(kind, colors):
    """The theme color of a token kind."""
    return colors[TOKEN_COLORS.get(kind, "text")]


def Breadcrumb(state, colors):
    """src > app > index.py above the code."""
    if not state.active:
        return <View />
    parts = state.active.split("/")
    items: list = []
    for index, part in enumerate(parts):
        items.append(
            <Text
                style={
                    {
                        "fontSize": 12,
                        "color": colors["muted"],
                        "paddingLeft": 6,
                        "paddingRight": 6,
                    }
                }
            >
                {part}
            </Text>
        )
        if index < len(parts) - 1:
            items.append(<Icon name="chevronRight" size={11} color={colors["faint"]} />)
    return (
        <View
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "height": 24,
                    "paddingLeft": 12,
                    "backgroundColor": colors["editor"],
                }
            }
        >
            {items}
        </View>
    )


def CodeLine(number, line, state, actions, colors):
    """One line: gutter number, colored text, the selection and the caret."""
    index = number - 1
    selection = state.selection
    local = None
    if selection is not None:
        (first, start), (last, stop) = selection
        if first <= index <= last:
            local = (start if index == first else 0, stop if index == last else len(line))
    caret = state.cursor[1] if state.cursor[0] == index else None
    current = caret is not None
    return (
        <View
            className="code-line"
            style={
                {
                    "flexDirection": "row",
                    "height": LINE_HEIGHT,
                    "backgroundColor": colors["lineHighlight"] if current else "transparent",
                }
            }
            onPointerDown={lambda event: actions.pointerDown(
                index, max(0, round((event.x - GUTTER_WIDTH) / CHAR_WIDTH))
            )}
            onPointerMove={lambda event: actions.pointerMove(
                max(0, min(index + int(event.y // LINE_HEIGHT), len(state.lines) - 1)),
                max(0, round((event.x - GUTTER_WIDTH) / CHAR_WIDTH)),
                bool(event.buttons),
            )}
            onDblClick={lambda event: actions.doubleClick(
                index, max(0, round((event.x - GUTTER_WIDTH) / CHAR_WIDTH))
            )}
        >
            <Text
                style={
                    {
                        "width": GUTTER_WIDTH,
                        "textAlign": "right",
                        "paddingRight": 14,
                        "fontSize": 12,
                        "fontFamily": "monospace",
                        "lineHeight": f"{LINE_HEIGHT}px",
                        "color": colors["text"] if current else colors["faint"],
                    }
                }
            >
                {str(number)}
            </Text>
            <View style={{"flex": 1, "minWidth": 0}}>
                <Text
                    style={
                        {
                            "display": "block",
                            "fontSize": 13,
                            "fontFamily": "monospace",
                            "lineHeight": f"{LINE_HEIGHT}px",
                            "whiteSpace": "pre",
                        }
                    }
                >
                    {for text, kind, selected, isCaret in segments(
                        line, state.language, local, caret, state.composing if current else ""
                    ):
                        <Text
                            style={{
                                "color": (
                                    colors["accent"]
                                    if kind == "composing"
                                    else (colors["editor"] if isCaret else tokenColor(kind, colors))
                                ),
                                "backgroundColor": (
                                    colors["accent"]
                                    if isCaret
                                    else (colors["selection"] if selected else None)
                                ),
                                "textDecorationLine": (
                                    "underline" if kind == "composing" else None
                                ),
                            }}
                        >
                            {text}
                        </Text>}
                </Text>
            </View>
        </View>
    )


def Minimap(lines, language, colors):
    """A miniature of the file: one bar per line, colored by its first token."""
    rows: list = []
    for line in lines[:240]:
        if not line.strip():
            continue
        tokens = tokenize(line, language)
        width = min(50.0, max(5.0, len(line) * 0.8))
        color = next(
            (tokenColor(kind, colors) for _text, kind in tokens if kind != "plain"),
            colors["faint"],
        )
        rows.append(
            <View
                style={
                    {
                        "height": 2,
                        "marginBottom": 1.5,
                        "width": width,
                        "backgroundColor": color,
                        "opacity": 0.5,
                        "marginLeft": min(20, len(line) - len(line.lstrip())) * 1.2,
                    }
                }
            />
        )
    return (
        <View
            style={
                {
                    "width": 72,
                    "backgroundColor": colors["editor"],
                    "paddingLeft": 8,
                    "paddingTop": 6,
                    "overflow": "hidden",
                }
            }
        >
            {rows}
        </View>
    )


def Welcome(colors):
    """Shown when no tab is open."""
    keys = (
        ("Open File", "click a file in the explorer"),
        ("Command Palette", "View > Command Palette..."),
        ("Toggle Theme", "View > Toggle Theme"),
        ("Edit the code", "click a line, then type"),
    )
    return (
        <View
            style={
                {
                    "flex": 1,
                    "alignItems": "center",
                    "justifyContent": "center",
                    "backgroundColor": colors["editor"],
                }
            }
        >
            <Text style={{"fontSize": 42, "fontWeight": "bold", "color": colors["accent"]}}>
                rs-code
            </Text>
            <Text style={{"fontSize": 13, "color": colors["muted"], "marginTop": 4}}>
                Editing evolved - and written in Python.
            </Text>
            <View style={{"marginTop": 24, "flexDirection": "column", "gap": 6}}>
                {for label, hint in keys:
                    <View style={{"flexDirection": "row", "gap": 12}}>
                        <Text
                            style={
                                {
                                    "fontSize": 12,
                                    "color": colors["accent"],
                                    "width": 130,
                                    "textAlign": "right",
                                }
                            }
                        >
                            {label}
                        </Text>
                        <Text style={{"fontSize": 12, "color": colors["muted"]}}>{hint}</Text>
                    </View>}
            </View>
        </View>
    )


def Editor(state, actions, colors):
    """The main editor column."""
    if not state.active:
        return <Welcome colors={colors} />
    lines = state.lines
    return (
        <View style={{"flexDirection": "column", "flex": 1, "minHeight": 0}}>
            <Breadcrumb state={state} colors={colors} />
            <View style={{"flexDirection": "row", "flex": 1, "minHeight": 0}}>
                <View
                    style={
                        {
                            "flex": 1,
                            "minWidth": 0,
                            "overflow": "auto",
                            "backgroundColor": colors["editor"],
                            "paddingTop": 4,
                        }
                    }
                    tabIndex={0}
                    clipboard={state.selectedText}
                    onKeyDown={lambda event: actions.editorKey(keyName(event))}
                    onCopy={lambda event: actions.copy(event.data or "")}
                    onCut={lambda event: actions.cut(event.data or "")}
                    onPaste={lambda event: actions.paste(event.data or "")}
                    onCompositionStart={lambda event: actions.compositionStart()}
                    onCompositionUpdate={lambda event: actions.compositionUpdate(
                        event.data or ""
                    )}
                    onCompositionEnd={lambda event: actions.compositionEnd(event.data or "")}
                >
                    {for number, line in enumerate(lines, start=1):
                        <CodeLine
                            number={number}
                            line={line}
                            state={state}
                            actions={actions}
                            colors={colors}
                        />}
                    <View style={{"height": 80}} />
                </View>
                <Minimap lines={lines} language={state.language} colors={colors} />
            </View>
        </View>
    )
