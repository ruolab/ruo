"""A modern desktop dashboard built with Ruo primitives."""

from pathlib import Path

from ruo import Image, Text, View, component

ICONS = str(Path(__file__).parent / "icons")

BG = "#0A0A0B"
SIDEBAR = "#0F1013"
CARD = "#121317"
RAISED = "#16171B"
LINE = "#FFFFFF0F"
ACCENT = "#7C5CFF"
TEXT = "#F4F4F5"
MUTED = "#8B8D98"
SUCCESS = "#3DDC97"
WARNING = "#FFC857"
DANGER = "#FF5C5C"


@component
def Icon(name, size=18):
    return <Image src={f"{ICONS}/{name}.svg"} style={{"width": size, "height": size}} />


@component
def NavItem(icon, label, active=False):
    return (
        <View
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 10,
                "padding": 9,
                "paddingLeft": 12,
                "marginTop": 2,
                "marginBottom": 2,
                "marginLeft": 10,
                "marginRight": 10,
                "borderRadius": 10,
                "backgroundColor": RAISED if active else None,
            }}
        >
            <Icon name={icon} size={16} />
            <Text
                style={{
                    "fontSize": 13,
                    "fontWeight": "bold" if active else "normal",
                    "color": TEXT if active else MUTED,
                }}
            >
                {label}
            </Text>
        </View>
    )


@component
def Sidebar():
    return (
        <View
            style={{
                "width": 224,
                "backgroundColor": SIDEBAR,
                "paddingTop": 18,
                "paddingBottom": 12,
            }}
        >
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 10,
                    "paddingLeft": 20,
                    "marginBottom": 18,
                }}
            >
                <View
                    style={{"width": 28, "height": 28, "borderRadius": 9, "backgroundColor": ACCENT}}
                />
                <Text style={{"fontSize": 17, "fontWeight": "bold", "color": TEXT}}>Ruo</Text>
            </View>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 8,
                    "marginLeft": 14,
                    "marginRight": 14,
                    "marginBottom": 18,
                    "padding": 8,
                    "paddingLeft": 10,
                    "borderRadius": 9,
                    "backgroundColor": RAISED,
                    "borderWidth": 1,
                    "borderColor": LINE,
                }}
            >
                <Icon name="search" size={14} />
                <Text style={{"fontSize": 12, "color": MUTED}}>Search</Text>
            </View>
            <Text style={{"fontSize": 10, "color": MUTED, "marginLeft": 22, "marginBottom": 4}}>
                MENU
            </Text>
            <NavItem icon="home" label="Overview" active />
            <NavItem icon="folder" label="Projects" />
            <NavItem icon="chart" label="Analytics" />
            <NavItem icon="gear" label="Settings" />
            <View style={{"flexGrow": 1}} />
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 10,
                    "margin": 12,
                    "padding": 10,
                    "borderRadius": 12,
                    "backgroundColor": RAISED,
                }}
            >
                <View
                    style={{"width": 28, "height": 28, "borderRadius": 14, "backgroundColor": ACCENT}}
                />
                <View>
                    <Text style={{"fontSize": 12, "fontWeight": "bold", "color": TEXT}}>
                        Espoir Loemba
                    </Text>
                    <Text style={{"fontSize": 10, "color": MUTED}}>Free plan</Text>
                </View>
            </View>
        </View>
    )


@component
def Header():
    def newProject():
        return None

    return (
        <View style={{"flexDirection": "row", "alignItems": "center"}}>
            <View>
                <Text style={{"fontSize": 26, "fontWeight": "bold", "color": TEXT}}>
                    Dashboard
                </Text>
                <Text style={{"fontSize": 12, "color": MUTED, "marginTop": 3}}>
                    Welcome back, here is what is happening.
                </Text>
            </View>
            <View style={{"flexGrow": 1}} />
            <View
                style={{
                    "padding": 8,
                    "paddingLeft": 12,
                    "paddingRight": 12,
                    "borderRadius": 9,
                    "borderWidth": 1,
                    "borderColor": LINE,
                    "marginRight": 10,
                }}
            >
                <Text style={{"fontSize": 12, "color": MUTED}}>Last 30 days</Text>
            </View>
            <View
                onPress={newProject}
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 6,
                    "padding": 8,
                    "paddingLeft": 12,
                    "paddingRight": 14,
                    "borderRadius": 9,
                    "backgroundColor": ACCENT,
                }}
            >
                <Icon name="plus" size={13} />
                <Text style={{"fontSize": 12, "fontWeight": "bold", "color": "#FFFFFF"}}>
                    New project
                </Text>
            </View>
        </View>
    )


@component
def StatCard(icon, label, value, delta, up=True):
    return (
        <View
            style={{
                "flexGrow": 1,
                "backgroundColor": CARD,
                "borderRadius": 14,
                "borderWidth": 1,
                "borderColor": LINE,
                "padding": 16,
            }}
        >
            <View style={{"flexDirection": "row", "alignItems": "center", "gap": 8}}>
                <View
                    style={{
                        "width": 28,
                        "height": 28,
                        "borderRadius": 9,
                        "backgroundColor": RAISED,
                        "alignItems": "center",
                        "justifyContent": "center",
                    }}
                >
                    <Icon name={icon} size={15} />
                </View>
                <Text style={{"fontSize": 12, "color": MUTED}}>{label}</Text>
            </View>
            <Text
                style={{
                    "fontSize": 26,
                    "fontWeight": "bold",
                    "color": TEXT,
                    "marginTop": 12,
                }}
            >
                {value}
            </Text>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 5,
                    "marginTop": 6,
                }}
            >
                <Icon name={"trend-up" if up else "trend-down"} size={12} />
                <Text
                    style={{
                        "fontSize": 11,
                        "fontWeight": "bold",
                        "color": SUCCESS if up else DANGER,
                    }}
                >
                    {delta}
                </Text>
                <Text style={{"fontSize": 11, "color": MUTED}}>vs last week</Text>
            </View>
        </View>
    )


@component
def Bar(value, highlight=False):
    return (
        <View
            style={{
                "width": 20,
                "height": value,
                "borderRadius": 6,
                "backgroundColor": ACCENT if highlight else "#26282F",
            }}
        />
    )


@component
def DayLabel(label):
    return <Text style={{"fontSize": 10, "color": MUTED}}>{label}</Text>


@component
def Revenue():
    bars = [46, 72, 58, 92, 70, 118, 86]
    labels = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    return (
        <View
            style={{
                "flexGrow": 2,
                "backgroundColor": CARD,
                "borderRadius": 14,
                "borderWidth": 1,
                "borderColor": LINE,
                "padding": 16,
            }}
        >
            <View style={{"flexDirection": "row", "alignItems": "center"}}>
                <Text style={{"fontSize": 14, "fontWeight": "bold", "color": TEXT}}>
                    Revenue
                </Text>
                <View style={{"flexGrow": 1}} />
                <Text style={{"fontSize": 11, "color": MUTED}}>This week</Text>
            </View>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "flex-end",
                    "gap": 12,
                    "height": 128,
                    "marginTop": 16,
                }}
            >
                {[Bar(value=v, highlight=v > 90) for v in bars]}
            </View>
            <View style={{"flexDirection": "row", "gap": 12, "marginTop": 8}}>
                {[DayLabel(label=label) for label in labels]}
            </View>
        </View>
    )


@component
def ActivityRow(color, title, time):
    return (
        <View
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 10,
                "marginBottom": 12,
            }}
        >
            <View style={{"width": 26, "height": 26, "borderRadius": 13, "backgroundColor": color}} />
            <View style={{"flexGrow": 1}}>
                <Text style={{"fontSize": 12, "fontWeight": "bold", "color": TEXT}}>
                    {title}
                </Text>
                <Text style={{"fontSize": 10, "color": MUTED, "marginTop": 1}}>{time}</Text>
            </View>
        </View>
    )


@component
def Activity():
    return (
        <View
            style={{
                "flexGrow": 1,
                "backgroundColor": CARD,
                "borderRadius": 14,
                "borderWidth": 1,
                "borderColor": LINE,
                "padding": 16,
            }}
        >
            <View
                style={
                    {
                        "flexDirection": "row",
                        "alignItems": "center",
                        "marginBottom": 14,
                    }
                }
            >
                <Text style={{"fontSize": 14, "fontWeight": "bold", "color": TEXT}}>
                    Recent activity
                </Text>
                <View style={{"flexGrow": 1}} />
                <Icon name="bell" size={14} />
            </View>
            <ActivityRow color={SUCCESS} title="Layout engine shipped" time="2 minutes ago" />
            <ActivityRow color={ACCENT} title="Toga backend merged" time="18 minutes ago" />
            <ActivityRow color={WARNING} title="Router MVP opened" time="1 hour ago" />
            <ActivityRow color={DANGER} title="Hot reload refactor" time="3 hours ago" />
        </View>
    )


@component
def Dashboard():
    return (
        <View style={{"flexDirection": "row", "flexGrow": 1, "backgroundColor": BG}}>
            <Sidebar />
            <View style={{"flexGrow": 1, "padding": 24, "gap": 16}}>
                <Header />
                <View style={{"flexDirection": "row", "gap": 14}}>
                    <StatCard
                        icon="layers"
                        label="Active projects"
                        value="12"
                        delta="+12.5%"
                    />
                    <StatCard icon="dollar" label="Revenue" value="$48.2k" delta="+8.2%" />
                    <StatCard
                        icon="users"
                        label="Users"
                        value="1,284"
                        delta="-2.4%"
                        up={False}
                    />
                </View>
                <View style={{"flexDirection": "row", "gap": 14, "height": 424}}>
                    <Revenue />
                    <Activity />
                </View>
            </View>
        </View>
    )
