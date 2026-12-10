"""A shadcn-style dashboard built with Ruo primitives."""

from ruo import Text, View, component
from ruo.svg import (
    bell,
    chart,
    dollar,
    folder,
    gear,
    home,
    layers,
    plus,
    search,
    trend_down,
    trend_up,
    users,
)

BG = "#09090B"
SIDEBAR = "#09090B"
SURFACE = "#09090B"
CARD = "#0A0A0C"
MUTED_SURFACE = "#18181B"
BORDER = "#27272A"
TEXT = "#FAFAFA"
MUTED = "#A1A1AA"
ACCENT = "#FAFAFA"
ACCENT_TEXT = "#18181B"
SUCCESS = "#22C55E"


@component
def Icon(name, size=18):
    return <name size={size} />


@component
def NavItem(icon, label, active=False):
    return (
        <View
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 12,
                "paddingTop": 8,
                "paddingBottom": 8,
                "paddingLeft": 12,
                "paddingRight": 12,
                "marginLeft": 12,
                "marginRight": 12,
                "marginTop": 2,
                "marginBottom": 2,
                "borderRadius": 8,
                "backgroundColor": MUTED_SURFACE if active else None,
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
                "width": 240,
                "backgroundColor": SIDEBAR,
                "borderWidth": 1,
                "borderColor": BORDER,
                "paddingTop": 16,
                "paddingBottom": 16,
            }}
        >
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 10,
                    "paddingLeft": 20,
                    "paddingRight": 20,
                    "paddingBottom": 20,
                    "marginBottom": 8,
                    "borderWidth": 1,
                    "borderColor": BORDER,
                }}
            >
                <View
                    style={{
                        "width": 28,
                        "height": 28,
                        "borderRadius": 8,
                        "backgroundColor": TEXT,
                        "alignItems": "center",
                        "justifyContent": "center",
                    }}
                >
                    <layers size={14} />
                </View>
                <View>
                    <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>
                        Ruo Inc
                    </Text>
                    <Text style={{"fontSize": 11, "color": MUTED}}>Workspace</Text>
                </View>
            </View>

            <View style={{"paddingTop": 12, "paddingBottom": 8}}>
                <Text
                    style={{
                        "fontSize": 11,
                        "color": MUTED,
                        "marginLeft": 24,
                        "marginBottom": 8,
                        "fontWeight": "bold",
                    }}
                >
                    Overview
                </Text>
                <NavItem icon={home} label="Dashboard" active />
                <NavItem icon={folder} label="Projects" />
                <NavItem icon={chart} label="Analytics" />
                <NavItem icon={users} label="Customers" />
                <NavItem icon={gear} label="Settings" />
            </View>

            <View style={{"flexGrow": 1}} />

            <View
                style={{
                    "marginLeft": 16,
                    "marginRight": 16,
                    "padding": 12,
                    "borderRadius": 10,
                    "borderWidth": 1,
                    "borderColor": BORDER,
                    "backgroundColor": CARD,
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 10,
                }}
            >
                <View
                    style={{
                        "width": 32,
                        "height": 32,
                        "borderRadius": 16,
                        "backgroundColor": MUTED_SURFACE,
                        "alignItems": "center",
                        "justifyContent": "center",
                    }}
                >
                    <Text style={{"fontSize": 12, "fontWeight": "bold", "color": TEXT}}>EL</Text>
                </View>
                <View style={{"flexGrow": 1}}>
                    <Text style={{"fontSize": 12, "fontWeight": "bold", "color": TEXT}}>
                        Espoir Loemba
                    </Text>
                    <Text style={{"fontSize": 11, "color": MUTED}}>m@example.com</Text>
                </View>
            </View>
        </View>
    )


@component
def Header():
    def download():
        return None

    return (
        <View
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "paddingBottom": 20,
                "borderWidth": 1,
                "borderColor": BORDER,
                "marginBottom": 20,
            }}
        >
            <View>
                <Text style={{"fontSize": 28, "fontWeight": "bold", "color": TEXT}}>
                    Dashboard
                </Text>
                <Text style={{"fontSize": 13, "color": MUTED, "marginTop": 4}}>
                    Here's an overview of your workspace.
                </Text>
            </View>
            <View style={{"flexGrow": 1}} />
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 8,
                    "paddingTop": 8,
                    "paddingBottom": 8,
                    "paddingLeft": 12,
                    "paddingRight": 12,
                    "borderRadius": 8,
                    "borderWidth": 1,
                    "borderColor": BORDER,
                    "marginRight": 10,
                    "backgroundColor": CARD,
                }}
            >
                <search size={14} />
                <Text style={{"fontSize": 12, "color": MUTED}}>Search...</Text>
            </View>
            <View
                onPress={download}
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 8,
                    "paddingTop": 8,
                    "paddingBottom": 8,
                    "paddingLeft": 14,
                    "paddingRight": 14,
                    "borderRadius": 8,
                    "backgroundColor": ACCENT,
                }}
            >
                <plus size={14} />
                <Text style={{"fontSize": 12, "fontWeight": "bold", "color": ACCENT_TEXT}}>
                    Download
                </Text>
            </View>
        </View>
    )


@component
def StatCard(icon, label, value, note, up=True):
    return (
        <View
            style={{
                "flexGrow": 1,
                "flexBasis": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <View style={{"flexDirection": "row", "alignItems": "center"}}>
                <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{label}</Text>
                <View style={{"flexGrow": 1}} />
                <Icon name={icon} size={15} />
            </View>
            <Text
                style={{
                    "fontSize": 28,
                    "fontWeight": "bold",
                    "color": TEXT,
                    "marginTop": 16,
                }}
            >
                {value}
            </Text>
            <View style={{"flexDirection": "row", "alignItems": "center", "gap": 6, "marginTop": 6}}>
                <Text style={{"fontSize": 12, "color": MUTED}}>{note}</Text>
            </View>
        </View>
    )


@component
def Bar(value, active=False):
    return (
        <View
            style={{
                "width": 28,
                "height": value,
                "borderRadius": 6,
                "backgroundColor": TEXT if active else "#27272A",
            }}
        />
    )


@component
def Overview():
    values = [80, 140, 95, 170, 120, 190, 150, 210, 130, 175, 110, 160]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return (
        <View
            style={{
                "flexGrow": 2,
                "flexBasis": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <Text style={{"fontSize": 15, "fontWeight": "bold", "color": TEXT}}>Overview</Text>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "flex-end",
                    "gap": 14,
                    "height": 260,
                    "marginTop": 24,
                }}
            >
                {[Bar(value=v, active=v > 180) for v in values]}
            </View>
            <View style={{"flexDirection": "row", "gap": 14, "marginTop": 10}}>
                {[
                    <Text style={{"fontSize": 10, "color": MUTED, "width": 28}}>{m}</Text>
                    for m in months
                ]}
            </View>
        </View>
    )


@component
def SaleRow(initials, name, email, amount):
    return (
        <View
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "marginBottom": 18,
            }}
        >
            <View
                style={{
                    "width": 36,
                    "height": 36,
                    "borderRadius": 18,
                    "backgroundColor": MUTED_SURFACE,
                    "alignItems": "center",
                    "justifyContent": "center",
                    "marginRight": 14,
                    "borderWidth": 1,
                    "borderColor": BORDER,
                }}
            >
                <Text style={{"fontSize": 12, "fontWeight": "bold", "color": TEXT}}>
                    {initials}
                </Text>
            </View>
            <View style={{"flexGrow": 1}}>
                <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{name}</Text>
                <Text style={{"fontSize": 12, "color": MUTED, "marginTop": 2}}>{email}</Text>
            </View>
            <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{amount}</Text>
        </View>
    )


@component
def RecentSales():
    return (
        <View
            style={{
                "flexGrow": 1,
                "flexBasis": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <Text style={{"fontSize": 15, "fontWeight": "bold", "color": TEXT}}>
                Recent Sales
            </Text>
            <Text style={{"fontSize": 12, "color": MUTED, "marginTop": 4, "marginBottom": 20}}>
                You made 265 sales this month.
            </Text>
            <SaleRow initials="OM" name="Olivia Martin" email="olivia.martin@email.com" amount="+$1,999.00" />
            <SaleRow initials="JL" name="Jackson Lee" email="jackson.lee@email.com" amount="+$39.00" />
            <SaleRow initials="IN" name="Isabella Nguyen" email="isabella.nguyen@email.com" amount="+$299.00" />
            <SaleRow initials="WK" name="William Kim" email="will@email.com" amount="+$99.00" />
            <SaleRow initials="SD" name="Sofia Davis" email="sofia.davis@email.com" amount="+$39.00" />
        </View>
    )


@component
def Dashboard():
    return (
        <View style={{"flexDirection": "row", "flexGrow": 1, "backgroundColor": BG}}>
            <Sidebar />
            <View style={{"flexGrow": 1, "padding": 28}}>
                <Header />
                <View style={{"flexDirection": "row", "gap": 16, "marginBottom": 16}}>
                    <StatCard icon={dollar} label="Total Revenue" value="$45,231.89" note="+20.1% from last month" />
                    <StatCard icon={users} label="Subscriptions" value="+2350" note="+180.1% from last month" />
                    <StatCard icon={folder} label="Sales" value="+12,234" note="+19% from last month" />
                    <StatCard icon={chart} label="Active Now" value="+573" note="+201 since last hour" />
                </View>
                <View style={{"flexDirection": "row", "gap": 16, "flexGrow": 1}}>
                    <Overview />
                    <RecentSales />
                </View>
            </View>
        </View>
    )
