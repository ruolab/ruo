"""The open-tabs bar above the editor."""

from __future__ import annotations

from components.Icon import Icon
from ruo import Text, View
from utils import baseName
from workspace import languageColor


def Tab(path, state, actions, colors):
    """One tab: a language dot, the name, a close cross."""
    active = state.active == path
    dirty = state.dirty(path)
    return (
        <View
            className="tab"
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "height": "100%",
                    "paddingLeft": 10,
                    "paddingRight": 8,
                    "gap": 6,
                    "backgroundColor": colors["tabActive"] if active else colors["tabInactive"],
                    "borderTopWidth": 1,
                    "borderTopColor": colors["accent"] if active else "transparent",
                    "borderRightWidth": 1,
                    "borderRightColor": colors["tabBorder"],
                }
            }
            onPress={lambda: actions.open(path)}
        >
            <View
                style={
                    {
                        "width": 7,
                        "height": 7,
                        "borderRadius": 3.5,
                        "backgroundColor": languageColor(path),
                    }
                }
            />
            <Text
                style={
                    {
                        "fontSize": 12,
                        "color": colors["text"] if active else colors["muted"],
                    }
                }
            >
                {baseName(path)}
            </Text>
            <View
                className="tab-close"
                style={
                    {
                        "width": 18,
                        "height": 18,
                        "alignItems": "center",
                        "justifyContent": "center",
                        "borderRadius": 3,
                    }
                }
                onPress={lambda: actions.close(path)}
            >
                {(dirty or active) and <Icon name="close" size={12} color={colors["muted"]} />}
            </View>
        </View>
    )


def Tabs(state, actions, colors):
    """The tab bar, or an empty strip when every tab is closed."""
    return (
        <View
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "height": 35,
                    "backgroundColor": colors["tabBar"],
                    "justifyContent": "space-between",
                }
            }
        >
            <View
                style={
                    {
                        "flexDirection": "row",
                        "height": "100%",
                        "flex": 1,
                        "minWidth": 0,
                        "overflow": "hidden",
                    }
                }
            >
                {for path in state.openFiles:
                    <Tab path={path} state={state} actions={actions} colors={colors} />}
            </View>
            <View
                style={
                    {
                        "flexDirection": "row",
                        "alignItems": "center",
                        "gap": 4,
                        "paddingRight": 8,
                    }
                }
            >
                <View
                    role="button"
                    ariaLabel="Split editor"
                    style={{"padding": 4}}
                    onPress={actions.openPalette}
                >
                    <Icon name="split" size={14} color={colors["muted"]} />
                </View>
                <View
                    role="button"
                    ariaLabel="More actions"
                    style={{"padding": 4}}
                    onPress={actions.openPalette}
                >
                    <Icon name="more" size={14} color={colors["muted"]} />
                </View>
            </View>
        </View>
    )
