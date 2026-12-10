"""A shadcn-style dashboard built with Ruo primitives."""

from ruo import Text, TextInput, View, component, useState
from ruo.svg import bell, chart, dollar, folder, gear, home, layers, plus, search, users

BG = "#09090B"
SURFACE = "#09090B"
CARD = "#09090B"
MUTED_SURFACE = "#18181B"
MUTED_SURFACE_2 = "#27272A"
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
def NavItem(icon, label, active=False, onPress=None):
    return (
        <View
            onPress={onPress}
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
                "cursor": "pointer",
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
def Sidebar(activePage="Dashboard", onNavigate=None):
    return (
        <View
            style={{
                "width": 240,
                "backgroundColor": SURFACE,
                "borderRightWidth": 1,
                "borderColor": BORDER,
                "paddingVertical": 12,
                "flexShrink": 0,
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
                <NavItem icon={home} label="Dashboard" active={activePage == "Dashboard"} onPress={lambda: onNavigate("Dashboard") if onNavigate else None} />
                <NavItem icon={folder} label="Projects" active={activePage == "Projects"} onPress={lambda: onNavigate("Projects") if onNavigate else None} />
                <NavItem icon={chart} label="Analytics" active={activePage == "Analytics"} onPress={lambda: onNavigate("Analytics") if onNavigate else None} />
                <NavItem icon={users} label="Customers" active={activePage == "Customers"} onPress={lambda: onNavigate("Customers") if onNavigate else None} />
                <NavItem icon={gear} label="Settings" active={activePage == "Settings"} onPress={lambda: onNavigate("Settings") if onNavigate else None} />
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
def Button(label, icon=None, primary=False, onPress=None):
    return (
        <View
            onPress={onPress}
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 8,
                "paddingVertical": 8,
                "paddingHorizontal": 14,
                "borderRadius": 8,
                "borderWidth": 0 if primary else 1,
                "borderColor": BORDER,
                "backgroundColor": ACCENT if primary else CARD,
                "cursor": "pointer",
            }}
        >
            {(<Icon name={icon} size={14} color={ACCENT_TEXT if primary else TEXT} />) if icon else None}
            <Text
                style={{
                    "fontSize": 12,
                    "fontWeight": "bold",
                    "color": ACCENT_TEXT if primary else TEXT,
                }}
            >
                {label}
            </Text>
        </View>
    )


@component
def Tab(label, active=False, onPress=None):
    return (
        <View
            onPress={onPress}
            style={{
                "paddingVertical": 8,
                "paddingHorizontal": 14,
                "borderRadius": 8,
                "backgroundColor": MUTED_SURFACE if active else "transparent",
                "cursor": "pointer",
            }}
        >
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
def Header(query, onQueryChange, onDownload):
    return (
        <View style={{"marginBottom": 16}}>
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "justifyContent": "space-between",
                    "marginBottom": 20,
                    "gap": 16,
                }}
            >
                <View style={{"gap": 4, "flex": 1}}>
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
                            "paddingVertical": 6,
                            "paddingHorizontal": 12,
                            "borderRadius": 8,
                            "borderWidth": 1,
                            "borderColor": BORDER,
                            "backgroundColor": CARD,
                            "width": 240,
                        }}
                    >
                        <search size={14} color={MUTED} />
                        <TextInput
                            value={query}
                            placeholder="Search..."
                            onChange={onQueryChange}
                            style={{
                                "flex": 1,
                                "backgroundColor": "transparent",
                                "color": TEXT,
                                "fontSize": 12,
                                "padding": 0,
                                "borderWidth": 0,
                                "minWidth": 0,
                            }}
                        />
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
                            "cursor": "pointer",
                        }}
                    >
                        <bell size={15} color={TEXT} />
                    </View>
                    <Button icon={plus} label="Download" primary onPress={onDownload} />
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
                    "flexShrink": 0,
                }}
            >
                <Text style={{"fontSize": 11, "fontWeight": "bold", "color": TEXT}}>{initials}</Text>
            </View>
            <View style={{"flexGrow": 1, "gap": 2, "minWidth": 0}}>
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
def PlaceholderPanel(title, description):
    return (
        <View
            style={{
                "flex": 1,
                "minHeight": 320,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 24,
                "alignItems": "center",
                "justifyContent": "center",
                "gap": 8,
            }}
        >
            <Text style={{"fontSize": 18, "fontWeight": "bold", "color": TEXT}}>{title}</Text>
            <Text style={{"fontSize": 13, "color": MUTED}}>{description}</Text>
        </View>
    )


@component
def Dashboard():
    activePage, setActivePage = useState("Dashboard")
    tab, setTab = useState("Overview")
    query, setQuery = useState("")
    downloads, setDownloads = useState(0)

    def onDownload():
        setDownloads(lambda n: n + 1)

    def onQueryChange(value):
        # Toga may pass widget/value depending on backend; normalize.
        if hasattr(value, "value"):
            setQuery(str(value.value))
        else:
            setQuery(str(value))

    content = None
    if tab == "Overview":
        content = (
            <View style={{"gap": 16, "flex": 1}}>
                <View style={{"flexDirection": "row", "gap": 16}}>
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
        )
    elif tab == "Analytics":
        content = <PlaceholderPanel title="Analytics" description="Analytics content will appear here." />
    elif tab == "Reports":
        content = <PlaceholderPanel title="Reports" description="Reports content will appear here." />
    else:
        content = <PlaceholderPanel title="Notifications" description="No notifications right now." />

    title = "Dashboard" if activePage == "Dashboard" else activePage
    subtitle = (
        f"Overview of your store performance. Downloads: {downloads}."
        if activePage == "Dashboard"
        else f"{activePage} section."
    )

    return (
        <View style={{"flexDirection": "row", "flex": 1, "backgroundColor": BG, "height": "100%"}}>
            <Sidebar activePage={activePage} onNavigate={setActivePage} />
            <View style={{"flex": 1, "padding": 24, "minWidth": 0, "gap": 16, "overflow": "scroll"}}>
                <View style={{"marginBottom": 0}}>
                    <View
                        style={{
                            "flexDirection": "row",
                            "alignItems": "center",
                            "justifyContent": "space-between",
                            "marginBottom": 20,
                            "gap": 16,
                        }}
                    >
                        <View style={{"gap": 4, "flex": 1}}>
                            <Text style={{"fontSize": 30, "fontWeight": "bold", "color": TEXT}}>
                                {title}
                            </Text>
                            <Text style={{"fontSize": 13, "color": MUTED}}>{subtitle}</Text>
                        </View>
                        <View style={{"flexDirection": "row", "alignItems": "center", "gap": 8}}>
                            <View
                                style={{
                                    "flexDirection": "row",
                                    "alignItems": "center",
                                    "gap": 8,
                                    "paddingVertical": 6,
                                    "paddingHorizontal": 12,
                                    "borderRadius": 8,
                                    "borderWidth": 1,
                                    "borderColor": BORDER,
                                    "backgroundColor": CARD,
                                    "width": 240,
                                    "minWidth": 0,
                                }}
                            >
                                <search size={14} color={MUTED} />
                                <TextInput
                                    value={query}
                                    placeholder="Search..."
                                    onChange={onQueryChange}
                                    style={{
                                        "flex": 1,
                                        "height": 20,
                                        "backgroundColor": "transparent",
                                        "color": TEXT,
                                        "fontSize": 12,
                                        "padding": 0,
                                        "borderWidth": 0,
                                        "minWidth": 0,
                                    }}
                                />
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
                                    "cursor": "pointer",
                                }}
                            >
                                <bell size={15} color={TEXT} />
                            </View>
                            <Button icon={plus} label="Download" primary onPress={onDownload} />
                        </View>
                    </View>
                    <View style={{"height": 1, "backgroundColor": BORDER}} />
                </View>

                <View
                    style={{
                        "flexDirection": "row",
                        "alignItems": "center",
                        "gap": 4,
                        "padding": 4,
                        "backgroundColor": MUTED_SURFACE,
                        "borderRadius": 10,
                        "alignSelf": "flex-start",
                    }}
                >
                    <Tab label="Overview" active={tab == "Overview"} onPress={lambda: setTab("Overview")} />
                    <Tab label="Analytics" active={tab == "Analytics"} onPress={lambda: setTab("Analytics")} />
                    <Tab label="Reports" active={tab == "Reports"} onPress={lambda: setTab("Reports")} />
                    <Tab label="Notifications" active={tab == "Notifications"} onPress={lambda: setTab("Notifications")} />
                </View>

                {content}
            </View>
        </View>
    )
