"""The icon column on the far left."""

from __future__ import annotations

from components.Icon import Icon
from ruo import View

# (activity id, icon)
ITEMS = (
    ("explorer", "files"),
    ("search", "search"),
    ("source", "git"),
    ("run", "debug"),
    ("extensions", "extensions"),
)


def ActivityButton(name, icon, state, actions, colors):
    """One activity icon with its active marker."""
    active = state.activity == name
    return (
        <View
            role="button"
            ariaLabel={name}
            style={
                {
                    "width": 48,
                    "height": 48,
                    "alignItems": "center",
                    "justifyContent": "center",
                    "borderLeftWidth": 2,
                    "borderLeftColor": colors["textStrong"] if active else "transparent",
                }
            }
            onPress={lambda: actions.activity(name)}
        >
            <Icon
                name={icon}
                size={22}
                color={colors["textStrong"] if active else colors["faint"]}
            />
        </View>
    )


def ActivityBar(state, actions, colors):
    """Activities on top, account and settings at the bottom."""
    return (
        <View
            style={
                {
                    "width": 48,
                    "backgroundColor": colors["activity"],
                    "flexDirection": "column",
                    "justifyContent": "space-between",
                }
            }
        >
            <View style={{"flexDirection": "column"}}>
                {for name, icon in ITEMS:
                    <ActivityButton
                        name={name}
                        icon={icon}
                        state={state}
                        actions={actions}
                        colors={colors}
                    />}
            </View>
            <View style={{"flexDirection": "column"}}>
                <ActivityButton
                    name="account"
                    icon="account"
                    state={state}
                    actions={actions}
                    colors={colors}
                />
                <ActivityButton
                    name="settings"
                    icon="settings"
                    state={state}
                    actions={actions}
                    colors={colors}
                />
            </View>
        </View>
    )
