"""A modern desktop dashboard built with Ruo primitives."""

from datetime import date

from ruo import Text, View, component

BG = "#0B0C10"
SURFACE = "#14161C"
RAISED = "#1C1F27"
ACCENT = "#7C5CFF"
TEXT = "#F2F3F7"
MUTED = "#A0A4B0"
SUCCESS = "#3DDC97"
WARNING = "#FFC857"
DANGER = "#FF5C5C"


@component
def NavItem(label, active=False):
    return (
        <View
            style={{
                "marginBottom": 4,
                "backgroundColor": ACCENT if active else None,
            }}
        >
            <Text
                style={{
                    "margin": 10,
                    "marginLeft": 14,
                    "fontSize": 14,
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
        <View style={{"width": 236, "height": "100%", "backgroundColor": SURFACE}}>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "margin": 20,
                    "gap": 10,
                }}
            >
                <View style={{"width": 30, "height": 30, "backgroundColor": ACCENT}} />
                <Text style={{"fontSize": 20, "fontWeight": "bold", "color": TEXT}}>
                    Ruo
                </Text>
            </View>
            <Text
                style={{
                    "marginLeft": 22,
                    "marginBottom": 8,
                    "fontSize": 10,
                    "color": MUTED,
                }}
            >
                WORKSPACE
            </Text>
            <View style={{"marginLeft": 12, "marginRight": 12}}>
                <NavItem label="Overview" active />
                <NavItem label="Projects" />
                <NavItem label="Analytics" />
                <NavItem label="Settings" />
            </View>
            <View style={{"flexGrow": 1}} />
            <View style={{"margin": 12, "backgroundColor": RAISED}}>
                <Text
                    style={{
                        "margin": 12,
                        "marginBottom": 2,
                        "fontSize": 13,
                        "fontWeight": "bold",
                        "color": TEXT,
                    }}
                >
                    Ruo Lab
                </Text>
                <Text
                    style={{
                        "marginLeft": 12,
                        "marginRight": 12,
                        "marginBottom": 12,
                        "fontSize": 11,
                        "color": MUTED,
                    }}
                >
                    Free plan
                </Text>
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
                <Text style={{"fontSize": 30, "fontWeight": "bold", "color": TEXT}}>
                    Overview
                </Text>
                <Text style={{"fontSize": 13, "color": MUTED, "marginTop": 4}}>
                    {date.today().strftime("%A, %B %d %Y")}
                </Text>
            </View>
            <View style={{"flexGrow": 1}} />
            <View style={{"backgroundColor": ACCENT}} onPress={newProject}>
                <Text
                    style={{
                        "margin": 10,
                        "marginLeft": 18,
                        "marginRight": 18,
                        "fontSize": 13,
                        "fontWeight": "bold",
                        "color": "#FFFFFF",
                    }}
                >
                    + New project
                </Text>
            </View>
        </View>
    )


@component
def StatCard(label, value, delta, color):
    return (
        <View style={{"flexGrow": 1, "backgroundColor": SURFACE}}>
            <Text
                style={{
                    "margin": 16,
                    "marginBottom": 4,
                    "fontSize": 10,
                    "color": MUTED,
                }}
            >
                {label}
            </Text>
            <Text
                style={{
                    "marginLeft": 16,
                    "marginRight": 16,
                    "fontSize": 32,
                    "fontWeight": "bold",
                    "color": TEXT,
                }}
            >
                {value}
            </Text>
            <Text
                style={{
                    "margin": 16,
                    "marginTop": 4,
                    "fontSize": 12,
                    "color": color,
                }}
            >
                {delta}
            </Text>
        </View>
    )


@component
def ActivityRow(color, title, subtitle, time):
    return (
        <View style={{"flexDirection": "row", "marginBottom": 14}}>
            <View
                style={{
                    "width": 8,
                    "height": 8,
                    "marginTop": 6,
                    "backgroundColor": color,
                }}
            />
            <View style={{"marginLeft": 12, "flexGrow": 1}}>
                <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>
                    {title}
                </Text>
                <Text style={{"fontSize": 11, "color": MUTED, "marginTop": 2}}>
                    {subtitle}
                </Text>
            </View>
            <Text style={{"fontSize": 11, "color": MUTED}}>{time}</Text>
        </View>
    )


@component
def Activity():
    return (
        <View style={{"flexGrow": 2, "backgroundColor": SURFACE}}>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "margin": 16,
                    "marginBottom": 12,
                }}
            >
                <Text style={{"fontSize": 15, "fontWeight": "bold", "color": TEXT}}>
                    Recent activity
                </Text>
                <View style={{"flexGrow": 1}} />
                <Text style={{"fontSize": 12, "color": ACCENT}}>View all</Text>
            </View>
            <View style={{"marginLeft": 16, "marginRight": 16}}>
                <ActivityRow
                    color={SUCCESS}
                    title="Layout engine shipped"
                    subtitle="flex, grid, block and absolute positioning"
                    time="2m"
                />
                <ActivityRow
                    color={ACCENT}
                    title="Toga backend merged"
                    subtitle="native widgets on GTK"
                    time="18m"
                />
                <ActivityRow
                    color={WARNING}
                    title="Router MVP opened"
                    subtitle="file-based routes with params"
                    time="1h"
                />
                <ActivityRow
                    color={DANGER}
                    title="Hot reload refactor"
                    subtitle="component identity preserved"
                    time="3h"
                />
                <ActivityRow
                    color={MUTED}
                    title="Release 0.2.0"
                    subtitle="first real PyPI publication"
                    time="1d"
                />
            </View>
        </View>
    )


@component
def Bar(value, color):
    return <View style={{"width": 16, "height": value, "backgroundColor": color}} />


@component
def Weekly():
    bars = [42, 66, 38, 84, 58, 96, 72]
    return (
        <View style={{"flexGrow": 1, "backgroundColor": SURFACE}}>
            <Text
                style={{
                    "margin": 16,
                    "marginBottom": 2,
                    "fontSize": 15,
                    "fontWeight": "bold",
                    "color": TEXT,
                }}
            >
                Weekly activity
            </Text>
            <Text
                style={{
                    "marginLeft": 16,
                    "marginRight": 16,
                    "fontSize": 12,
                    "color": MUTED,
                }}
            >
                Commits per day
            </Text>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "flex-end",
                    "gap": 10,
                    "height": 120,
                    "margin": 16,
                }}
            >
                {[Bar(value=v, color=ACCENT if v > 80 else RAISED) for v in bars]}
            </View>
            <View
                style={{
                    "flexDirection": "row",
                    "justifyContent": "space-between",
                    "marginLeft": 16,
                    "marginRight": 16,
                    "marginBottom": 16,
                }}
            >
                <Text style={{"fontSize": 10, "color": MUTED}}>Mon</Text>
                <Text style={{"fontSize": 10, "color": MUTED}}>Wed</Text>
                <Text style={{"fontSize": 10, "color": MUTED}}>Fri</Text>
                <Text style={{"fontSize": 10, "color": MUTED}}>Sun</Text>
            </View>
        </View>
    )


@component
def Dashboard():
    return (
        <View style={{"flexDirection": "row", "flexGrow": 1, "backgroundColor": BG}}>
            <Sidebar />
            <View style={{"flexGrow": 1, "margin": 26, "gap": 18}}>
                <Header />
                <View style={{"flexDirection": "row", "gap": 14}}>
                    <StatCard
                        label="ACTIVE PROJECTS"
                        value="12"
                        delta="+3 this week"
                        color={SUCCESS}
                    />
                    <StatCard label="REVENUE" value="$48.2k" delta="+12.4%" color={SUCCESS} />
                    <StatCard label="USERS" value="1,284" delta="-0.8%" color={DANGER} />
                </View>
                <View style={{"flexDirection": "row", "gap": 14}}>
                    <Activity />
                    <Weekly />
                </View>
            </View>
        </View>
    )
