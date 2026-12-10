"""A shadcn-style dashboard built with Ruo primitives."""

from ruo import Text, View, component
from ruo.svg import bell, chart, dollar, folder, gear, home, layers, plus, search, users

BG = "#09090B"
SURFACE = "#09090B"
CARD = "#09090B"
MUTED_SURFACE = "#18181B"
BORDER = "#27272A"
TEXT = "#FAFAFA"
MUTED = "#A1A1AA"
ACCENT = "#FAFAFA"
ACCENT_TEXT = "#09090B"
GREEN = "#22C55E"


@component
def Icon(name, size=16, color=MUTED):
    return <name size={size} color={color} />


@component
def NavItem(icon, label, active=False):
    return (
        <View
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 10,
                "paddingVertical": 8,
                "paddingHorizontal": 12,
                "marginHorizontal": 8,
                "marginVertical": 1,
                "borderRadius": 8,
                "backgroundColor": MUTED_SURFACE if active else "transparent",
            }}
        >
            <Icon name={icon} size={16} color={TEXT if active else MUTED} />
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
                "backgroundColor": SURFACE,
                "borderWidth": 1,
                "borderColor": BORDER,
                "paddingVertical": 12,
            }}
        >
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 10,
                    "paddingHorizontal": 16,
                    "paddingVertical": 10,
                    "marginBottom": 12,
                }}
            >
                <View
                    style={{
                        "width": 32,
                        "height": 32,
                        "borderRadius": 8,
                        "backgroundColor": TEXT,
                        "alignItems": "center",
                        "justifyContent": "center",
                    }}
                >
                    <layers size={15} color={ACCENT_TEXT} />
                </View>
                <View style={{"gap": 2}}>
                    <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>
                        Acme Inc
                    </Text>
                    <Text style={{"fontSize": 11, "color": MUTED}}>Enterprise</Text>
                </View>
            </View>

            <View style={{"paddingTop": 4}}>
                <Text
                    style={{
                        "fontSize": 11,
                        "color": MUTED,
                        "marginLeft": 20,
                        "marginBottom": 8,
                        "fontWeight": "bold",
                    }}
                >
                    Platform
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
                    "marginHorizontal": 12,
                    "marginTop": 12,
                    "padding": 10,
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
                    <Text style={{"fontSize": 11, "fontWeight": "bold", "color": TEXT}}>EL</Text>
                </View>
                <View style={{"flexGrow": 1, "gap": 2}}>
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
    return (
        <View style={{"marginBottom": 24}}>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "flex-start",
                    "justifyContent": "space-between",
                    "marginBottom": 20,
                }}
            >
                <View style={{"gap": 4}}>
                    <Text style={{"fontSize": 30, "fontWeight": "bold", "color": TEXT}}>
                        Dashboard
                    </Text>
                    <Text style={{"fontSize": 13, "color": MUTED}}>
                        Overview of your store performance.
                    </Text>
                </View>
                <View style={{"flexDirection": "row", "alignItems": "center", "gap": 8}}>
                    <View
                        style={{
                            "flexDirection": "row",
                            "alignItems": "center",
                            "gap": 8,
                            "paddingVertical": 8,
                            "paddingHorizontal": 12,
                            "borderRadius": 8,
                            "borderWidth": 1,
                            "borderColor": BORDER,
                            "backgroundColor": CARD,
                            "width": 220,
                        }}
                    >
                        <search size={14} />
                        <Text style={{"fontSize": 12, "color": MUTED}}>Search...</Text>
                    </View>
                    <View
                        style={{
                            "width": 36,
                            "height": 36,
                            "borderRadius": 8,
                            "borderWidth": 1,
                            "borderColor": BORDER,
                            "backgroundColor": CARD,
                            "alignItems": "center",
                            "justifyContent": "center",
                        }}
                    >
                        <bell size={15} />
                    </View>
                    <View
                        style={{
                            "flexDirection": "row",
                            "alignItems": "center",
                            "gap": 8,
                            "paddingVertical": 8,
                            "paddingHorizontal": 14,
                            "borderRadius": 8,
                            "backgroundColor": ACCENT,
                        }}
                    >
                        <plus size={14} color={ACCENT_TEXT} />
                        <Text style={{"fontSize": 12, "fontWeight": "bold", "color": ACCENT_TEXT}}>
                            Download
                        </Text>
                    </View>
                </View>
            </View>
            <View style={{"height": 1, "backgroundColor": BORDER}} />
        </View>
    )


@component
def StatCard(icon, label, value, delta, note):
    return (
        <View
            style={{
                "flex": 1,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 24,
            }}
        >
            <View style={{"flexDirection": "row", "alignItems": "center", "marginBottom": 14}}>
                <Text style={{"fontSize": 13, "fontWeight": "normal", "color": TEXT}}>{label}</Text>
                <View style={{"flexGrow": 1}} />
                <Icon name={icon} size={15} color={MUTED} />
            </View>
            <Text style={{"fontSize": 28, "fontWeight": "bold", "color": TEXT, "marginBottom": 6}}>
                {value}
            </Text>
            <View style={{"flexDirection": "row", "alignItems": "center", "gap": 6}}>
                <Text style={{"fontSize": 12, "color": GREEN}}>{delta}</Text>
                <Text style={{"fontSize": 12, "color": MUTED}}>{note}</Text>
            </View>
        </View>
    )


@component
def Bar(value, active=False):
    return (
        <View style={{"flex": 1, "alignItems": "center", "justifyContent": "flex-end"}}>
            <View
                style={{
                    "width": "72%",
                    "maxWidth": 36,
                    "height": value,
                    "borderRadius": 6,
                    "backgroundColor": TEXT if active else "#3F3F46",
                }}
            />
        </View>
    )


@component
def Overview():
    values = [80, 140, 95, 170, 120, 190, 150, 210, 130, 175, 110, 160]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return (
        <View
            style={{
                "flex": 2,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 24,
            }}
        >
            <View style={{"marginBottom": 24, "gap": 4}}>
                <Text style={{"fontSize": 15, "fontWeight": "bold", "color": TEXT}}>Overview</Text>
                <Text style={{"fontSize": 12, "color": MUTED}}>Monthly revenue for this year.</Text>
            </View>
            <View style={{"flexDirection": "row", "alignItems": "flex-end", "gap": 10, "height": 260}}>
                {[Bar(value=v, active=v > 180) for v in values]}
            </View>
            <View style={{"flexDirection": "row", "gap": 10, "marginTop": 10}}>
                {[
                    <View style={{"flex": 1, "alignItems": "center"}}>
                        <Text style={{"fontSize": 11, "color": MUTED}}>{m}</Text>
                    </View>
                    for m in months
                ]}
            </View>
        </View>
    )


@component
def SaleRow(initials, name, email, amount):
    return (
        <View style={{"flexDirection": "row", "alignItems": "center", "paddingVertical": 10}}>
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
                <Text style={{"fontSize": 11, "fontWeight": "bold", "color": TEXT}}>{initials}</Text>
            </View>
            <View style={{"flexGrow": 1, "gap": 2}}>
                <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{name}</Text>
                <Text style={{"fontSize": 12, "color": MUTED}}>{email}</Text>
            </View>
            <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{amount}</Text>
        </View>
    )


@component
def RecentSales():
    return (
        <View
            style={{
                "flex": 1,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 24,
            }}
        >
            <View style={{"gap": 4, "marginBottom": 16}}>
                <Text style={{"fontSize": 15, "fontWeight": "bold", "color": TEXT}}>
                    Recent Sales
                </Text>
                <Text style={{"fontSize": 12, "color": MUTED}}>You made 265 sales this month.</Text>
            </View>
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
        <View style={{"flexDirection": "row", "flex": 1, "backgroundColor": BG, "minHeight": "100%"}}>
            <Sidebar />
            <View style={{"flex": 1, "padding": 24, "minWidth": 0}}>
                <Header />
                <View style={{"flexDirection": "row", "gap": 16, "marginBottom": 16}}>
                    <StatCard icon={dollar} label="Total Revenue" value="$45,231.89" delta="+20.1%" note="from last month" />
                    <StatCard icon={users} label="Subscriptions" value="+2,350" delta="+180.1%" note="from last month" />
                    <StatCard icon={folder} label="Sales" value="+12,234" delta="+19%" note="from last month" />
                    <StatCard icon={chart} label="Active Now" value="+573" delta="+201" note="since last hour" />
                </View>
                <View style={{"flexDirection": "row", "gap": 16, "flex": 1, "alignItems": "stretch"}}>
                    <Overview />
                    <RecentSales />
                </View>
            </View>
        </View>
    )
