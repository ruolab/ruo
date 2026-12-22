"""The menu bar: File, Edit, View, ... with dropdown menus."""

from __future__ import annotations

from ruo import Text, View
from store import MENUS


def MenuEntry(item, action, hint, actions, colors):
    """One dropdown entry: its label, its shortcut, or a separator."""
    if item == "-":
        return (
            <View
                style={
                    {
                        "height": 1,
                        "marginTop": 4,
                        "marginBottom": 4,
                        "backgroundColor": colors["border"],
                    }
                }
            />
        )
    return (
        <View
            className="row"
            style={
                {
                    "height": 24,
                    "flexDirection": "row",
                    "alignItems": "center",
                    "justifyContent": "space-between",
                    "paddingLeft": 12,
                    "paddingRight": 10,
                }
            }
            onPress={lambda: actions.menuAction(action)}
        >
            <Text style={{"fontSize": 12, "color": colors["text"]}}>{item}</Text>
            {<Text style={{"fontSize": 11, "color": colors["faint"]}}>{hint}</Text>
            if hint
            else None}
        </View>
    )


def Menu(label, entries, state, actions, colors):
    """One menu: its label and, when open, its dropdown under it."""
    open = state.menu == label
    return (
        <View style={{"position": "relative"}}>
            <View
                style={
                    {
                        "paddingLeft": 8,
                        "paddingRight": 8,
                        "height": 30,
                        "justifyContent": "center",
                        "backgroundColor": colors["hover"] if open else "transparent",
                    }
                }
                onPress={lambda: actions.menu(label)}
            >
                <Text style={{"fontSize": 12, "color": colors["text"]}}>{label}</Text>
            </View>
            {open and (
                <View
                    style={
                        {
                            "position": "absolute",
                            "top": 30,
                            "left": 0,
                            "width": 260,
                            "backgroundColor": colors["sidebar"],
                            "borderWidth": 1,
                            "borderColor": colors["border"],
                            "boxShadow": "0 4px 14px rgba(0, 0, 0, 0.5)",
                            "zIndex": 100,
                            "paddingTop": 4,
                            "paddingBottom": 4,
                        }
                    }
                >
                    {for item, action, hint in entries:
                        <MenuEntry
                            item={item}
                            action={action}
                            hint={hint}
                            actions={actions}
                            colors={colors}
                        />}
                </View>
            )}
        </View>
    )


def MenuBar(state, actions, colors):
    """The top bar with the app's menus and the window title."""
    return (
        <View
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "justifyContent": "space-between",
                    "height": 30,
                    "backgroundColor": colors["menubar"],
                    "zIndex": 10,
                }
            }
        >
            <View style={{"flexDirection": "row", "alignItems": "center", "height": "100%"}}>
                <View
                    style={
                        {
                            "width": 20,
                            "height": 20,
                            "marginLeft": 8,
                            "marginRight": 6,
                            "borderRadius": 4,
                            "backgroundColor": colors["accent"],
                            "alignItems": "center",
                            "justifyContent": "center",
                        }
                    }
                >
                    <Text style={{"fontSize": 12, "fontWeight": "bold", "color": "#FFFFFF"}}>
                        R
                    </Text>
                </View>
                {for label, entries in MENUS:
                    <Menu
                        label={label}
                        entries={entries}
                        state={state}
                        actions={actions}
                        colors={colors}
                    />}
            </View>
            <View style={{"flexDirection": "row", "alignItems": "center", "gap": 8}}>
                <Text style={{"fontSize": 12, "color": colors["muted"]}}>acme - rs-code</Text>
                <View
                    style={
                        {
                            "flexDirection": "row",
                            "gap": 14,
                            "marginLeft": 6,
                            "marginRight": 10,
                        }
                    }
                >
                    <Text style={{"fontSize": 12, "color": colors["muted"]}}>_</Text>
                    <Text style={{"fontSize": 12, "color": colors["muted"]}}>[]</Text>
                    <Text style={{"fontSize": 12, "color": colors["muted"]}}>x</Text>
                </View>
            </View>
        </View>
    )
