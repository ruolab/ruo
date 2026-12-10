"""A shadcn-style dashboard built with Ruo primitives."""

from ruo import Text, TextInput, View, component, useState
from ruo.svg import bell, chart, dollar, folder, gear, home, layers, plus, search, users

BG = "#09090B"
SURFACE = "#09090B"
CARD = "#0B0B0D"
MUTED_SURFACE = "#18181B"
MUTED_SURFACE_2 = "#1F1F23"
BORDER = "#27272A"
BORDER_STRONG = "#3F3F46"
TEXT = "#FAFAFA"
MUTED = "#A1A1AA"
FAINT = "#71717A"
ACCENT = "#FAFAFA"
ACCENT_TEXT = "#09090B"
GREEN = "#4ADE80"
RED = "#F87171"

NAV = [
    (home, "Dashboard"),
    (folder, "Projects"),
    (chart, "Analytics"),
    (users, "Customers"),
    (gear, "Settings"),
]

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
REVENUE = [80, 140, 95, 170, 120, 190, 150, 210, 130, 175, 110, 160]

SALES = [
    ("OM", "Olivia Martin", "olivia.martin@email.com", "+$1,999.00"),
    ("JL", "Jackson Lee", "jackson.lee@email.com", "+$39.00"),
    ("IN", "Isabella Nguyen", "isabella.nguyen@email.com", "+$299.00"),
    ("WK", "William Kim", "will@email.com", "+$99.00"),
    ("SD", "Sofia Davis", "sofia.davis@email.com", "+$39.00"),
]


@component
def Icon(name, size=16, color=MUTED):
    return <name size={size} color={color} />


@component
def NavItem(icon, label, active=False, onPress=None):
    hovered, setHovered = useState(False)
    background = MUTED_SURFACE if active else (MUTED_SURFACE_2 if hovered else "transparent")
    return (
        <View
            onPress={onPress}
            onHover={setHovered}
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 10,
                "paddingVertical": 8,
                "paddingHorizontal": 12,
                "marginHorizontal": 10,
                "marginVertical": 1,
                "borderRadius": 8,
                "backgroundColor": background,
            }}
        >
            <Icon name={icon} size={16} color={TEXT if active else MUTED} />
            <Text
                style={{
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
def Sidebar(activePage, onNavigate):
    return (
        <View
            style={{
                "width": 248,
                "backgroundColor": SURFACE,
                "borderRightWidth": 1,
                "borderColor": BORDER,
                "paddingVertical": 14,
                "flexShrink": 0,
            }}
        >
            <View
                style={{
                    "flexDirection": "row",
                    "alignItems": "center",
                    "gap": 10,
                    "paddingHorizontal": 18,
                    "paddingVertical": 8,
                    "marginBottom": 18,
                }}
            >
                <View
                    style={{
                        "width": 34,
                        "height": 34,
                        "borderRadius": 9,
                        "backgroundColor": ACCENT,
                        "alignItems": "center",
                        "justifyContent": "center",
                    }}
                >
                    <layers size={16} color={ACCENT_TEXT} />
                </View>
                <View style={{"gap": 1}}>
                    <Text style={{"fontSize": 14, "fontWeight": "bold", "color": TEXT}}>
                        Acme Inc
                    </Text>
                    <Text style={{"fontSize": 12, "color": MUTED}}>Enterprise</Text>
                </View>
            </View>

            <Text
                style={{
                    "fontSize": 11,
                    "fontWeight": "bold",
                    "color": FAINT,
                    "letterSpacing": 1,
                    "marginLeft": 22,
                    "marginBottom": 8,
                }}
            >
                PLATFORM
            </Text>
            {[
                <NavItem
                    icon={icon}
                    label={label}
                    active={activePage == label}
                    onPress={lambda name=label: onNavigate(name)}
                />
                for icon, label in NAV
            ]}

            <View style={{"flexGrow": 1}} />

            <View
                style={{
                    "marginHorizontal": 12,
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
                        "width": 34,
                        "height": 34,
                        "borderRadius": 17,
                        "backgroundColor": MUTED_SURFACE,
                        "alignItems": "center",
                        "justifyContent": "center",
                    }}
                >
                    <Text style={{"fontSize": 12, "fontWeight": "bold", "color": TEXT}}>EL</Text>
                </View>
                <View style={{"flexGrow": 1, "gap": 1, "minWidth": 0}}>
                    <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>
                        Espoir Loemba
                    </Text>
                    <Text style={{"fontSize": 12, "color": MUTED}}>m@example.com</Text>
                </View>
            </View>
        </View>
    )


@component
def Button(label, icon=None, primary=False, onPress=None):
    hovered, setHovered = useState(False)
    if primary:
        background = "#E4E4E7" if hovered else ACCENT
    else:
        background = MUTED_SURFACE if hovered else CARD
    return (
        <View
            onPress={onPress}
            onHover={setHovered}
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 8,
                "paddingVertical": 8,
                "paddingHorizontal": 14,
                "borderRadius": 8,
                "borderWidth": 0 if primary else 1,
                "borderColor": BORDER,
                "backgroundColor": background,
            }}
        >
            {(<Icon name={icon} size={14} color={ACCENT_TEXT if primary else TEXT} />) if icon else None}
            <Text
                style={{
                    "fontSize": 13,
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
    hovered, setHovered = useState(False)
    background = MUTED_SURFACE_2 if active else (MUTED_SURFACE if hovered else "transparent")
    return (
        <View
            onPress={onPress}
            onHover={setHovered}
            style={{
                "paddingVertical": 7,
                "paddingHorizontal": 14,
                "borderRadius": 8,
                "backgroundColor": background,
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
def StatCard(icon, label, value, delta, note, up=True):
    return (
        <View
            style={{
                "flex": 1,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <View style={{"flexDirection": "row", "alignItems": "center", "marginBottom": 12}}>
                <Text style={{"fontSize": 13, "color": MUTED}}>{label}</Text>
                <View style={{"flexGrow": 1}} />
                <Icon name={icon} size={16} color={MUTED} />
            </View>
            <Text style={{"fontSize": 30, "fontWeight": "bold", "color": TEXT, "marginBottom": 8}}>
                {value}
            </Text>
            <View style={{"flexDirection": "row", "alignItems": "center", "gap": 6}}>
                <View
                    style={{
                        "paddingVertical": 2,
                        "paddingHorizontal": 8,
                        "borderRadius": 999,
                        "backgroundColor": "#14291C" if up else "#2A1616",
                    }}
                >
                    <Text style={{"fontSize": 12, "fontWeight": "bold", "color": GREEN if up else RED}}>
                        {delta}
                    </Text>
                </View>
                <Text style={{"fontSize": 12, "color": FAINT}}>{note}</Text>
            </View>
        </View>
    )


@component
def Bar(value, peak, active=False):
    height = max(int(value / peak * 240), 6)
    return (
        <View style={{"flex": 1, "alignItems": "center", "justifyContent": "flex-end"}}>
            <View
                style={{
                    "width": "64%",
                    "maxWidth": 34,
                    "height": height,
                    "borderTopLeftRadius": 5,
                    "borderTopRightRadius": 5,
                    "backgroundColor": TEXT if active else "#3F3F46",
                }}
            />
        </View>
    )


@component
def Overview():
    peak = max(REVENUE)
    return (
        <View
            style={{
                "flex": 2,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <View style={{"marginBottom": 16, "gap": 2}}>
                <Text style={{"fontSize": 16, "fontWeight": "bold", "color": TEXT}}>Overview</Text>
                <Text style={{"fontSize": 13, "color": MUTED}}>Monthly revenue for this year.</Text>
            </View>
            <View style={{"flex": 1, "justifyContent": "center"}}>
                <View style={{"height": 240, "flexDirection": "row", "alignItems": "flex-end", "gap": 8}}>
                    {[Bar(value=v, peak=peak, active=v == peak) for v in REVENUE]}
                </View>
                <View style={{"height": 1, "backgroundColor": BORDER, "marginTop": 1}} />
                <View style={{"flexDirection": "row", "gap": 8, "marginTop": 8}}>
                    {[
                        <View style={{"flex": 1, "alignItems": "center"}}>
                            <Text style={{"fontSize": 11, "color": FAINT}}>{month}</Text>
                        </View>
                        for month in MONTHS
                    ]}
                </View>
            </View>
        </View>
    )


@component
def SaleRow(initials, name, email, amount):
    hovered, setHovered = useState(False)
    return (
        <View
            onHover={setHovered}
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "paddingVertical": 8,
                "paddingHorizontal": 8,
                "marginHorizontal": -8,
                "borderRadius": 8,
                "backgroundColor": MUTED_SURFACE if hovered else "transparent",
            }}
        >
            <View
                style={{
                    "width": 34,
                    "height": 34,
                    "borderRadius": 17,
                    "backgroundColor": MUTED_SURFACE,
                    "alignItems": "center",
                    "justifyContent": "center",
                    "marginRight": 12,
                    "borderWidth": 1,
                    "borderColor": BORDER,
                    "flexShrink": 0,
                }}
            >
                <Text style={{"fontSize": 11, "fontWeight": "bold", "color": TEXT}}>{initials}</Text>
            </View>
            <View style={{"flexGrow": 1, "gap": 1, "minWidth": 0}}>
                <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{name}</Text>
                <Text style={{"fontSize": 12, "color": MUTED}}>{email}</Text>
            </View>
            <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{amount}</Text>
        </View>
    )


@component
def RecentSales(query):
    needle = query.strip().lower()
    visible = [sale for sale in SALES if not needle or needle in f"{sale[1]} {sale[2]}".lower()]
    return (
        <View
            style={{
                "flex": 1,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": 12,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <View style={{"gap": 2, "marginBottom": 12}}>
                <Text style={{"fontSize": 16, "fontWeight": "bold", "color": TEXT}}>
                    Recent Sales
                </Text>
                <Text style={{"fontSize": 13, "color": MUTED}}>You made 265 sales this month.</Text>
            </View>
            {[
                <SaleRow initials={a} name={b} email={c} amount={d} />
                for a, b, c, d in visible
            ]}
            {(<Text style={{"fontSize": 13, "color": FAINT, "paddingVertical": 12}}>
                No sales match "{query}".
            </Text>) if not visible else None}
            <View style={{"flexGrow": 1}} />
            <View style={{"height": 1, "backgroundColor": BORDER, "marginBottom": 10}} />
            <Text style={{"fontSize": 12, "color": FAINT}}>
                0 of {len(SALES)} row(s) selected.
            </Text>
        </View>
    )


@component
def SearchField(query, onQueryChange, focused, onFocus):
    hovered, setHovered = useState(False)
    border = ACCENT if focused else (BORDER_STRONG if hovered else BORDER)
    return (
        <View
            onHover={setHovered}
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 8,
                "paddingVertical": 6,
                "paddingHorizontal": 12,
                "borderRadius": 8,
                "borderWidth": 1,
                "borderColor": border,
                "backgroundColor": CARD,
                "width": 250,
                "minWidth": 0,
            }}
        >
            <search size={15} color={MUTED} />
            <TextInput
                value={query}
                placeholder="Search sales..."
                onChange={onQueryChange}
                onFocus={onFocus}
                style={{
                    "flex": 1,
                    "height": 22,
                    "backgroundColor": "transparent",
                    "color": TEXT,
                    "fontSize": 13,
                    "padding": 0,
                    "borderWidth": 0,
                    "minWidth": 0,
                }}
            />
        </View>
    )


@component
def IconButton(icon, onPress=None):
    hovered, setHovered = useState(False)
    return (
        <View
            onPress={onPress}
            onHover={setHovered}
            style={{
                "width": 36,
                "height": 36,
                "borderRadius": 8,
                "borderWidth": 1,
                "borderColor": BORDER_STRONG if hovered else BORDER,
                "backgroundColor": MUTED_SURFACE if hovered else CARD,
                "alignItems": "center",
                "justifyContent": "center",
            }}
        >
            <icon size={15} color={TEXT} />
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
                "gap": 6,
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
    searchFocused, setSearchFocused = useState(False)
    downloads, setDownloads = useState(0)

    def onDownload():
        setDownloads(downloads + 1)

    def onQueryChange(value):
        setQuery(str(value))

    def onBell():
        setActivePage("Dashboard")
        setTab("Notifications")

    title = activePage
    subtitle = (
        "Overview of your store performance."
        if activePage == "Dashboard"
        else f"{activePage} section."
    )

    if tab == "Overview":
        content = (
            <View style={{"gap": 16, "flex": 1, "minWidth": 0}}>
                <View style={{"flexDirection": "row", "gap": 16}}>
                    <StatCard icon={dollar} label="Total Revenue" value="$45,231.89" delta="+20.1%" note="from last month" />
                    <StatCard icon={users} label="Subscriptions" value="+2,350" delta="+180.1%" note="from last month" />
                    <StatCard icon={folder} label="Sales" value="+12,234" delta="+19%" note="from last month" />
                    <StatCard icon={chart} label="Active Now" value="+573" delta="+201" note="since last hour" />
                </View>
                <View style={{"flexDirection": "row", "gap": 16, "flex": 1, "alignItems": "stretch", "minWidth": 0}}>
                    <Overview />
                    <RecentSales query={query} />
                </View>
            </View>
        )
    elif tab == "Analytics":
        content = <PlaceholderPanel title="Analytics" description="Traffic and funnel metrics will appear here." />
    elif tab == "Reports":
        content = <PlaceholderPanel title="Reports" description="Generated reports will appear here." />
    else:
        content = <PlaceholderPanel title="Notifications" description="You are all caught up." />

    return (
        <View style={{"flexDirection": "row", "flex": 1, "backgroundColor": BG, "height": "100%"}}>
            <Sidebar activePage={activePage} onNavigate={setActivePage} />
            <View style={{"flex": 1, "padding": 24, "minWidth": 0, "gap": 16}}>
                <View>
                    <View
                        style={{
                            "flexDirection": "row",
                            "alignItems": "center",
                            "justifyContent": "space-between",
                            "marginBottom": 16,
                            "gap": 16,
                        }}
                    >
                        <View style={{"gap": 2, "flex": 1}}>
                            <Text style={{"fontSize": 30, "fontWeight": "bold", "color": TEXT}}>
                                {title}
                            </Text>
                            <Text style={{"fontSize": 14, "color": MUTED}}>
                                {subtitle} Downloads: {downloads}.
                            </Text>
                        </View>
                        <View style={{"flexDirection": "row", "alignItems": "center", "gap": 8}}>
                            <SearchField
                                query={query}
                                onQueryChange={onQueryChange}
                                focused={searchFocused}
                                onFocus={setSearchFocused}
                            />
                            <IconButton icon={bell} onPress={onBell} />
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
