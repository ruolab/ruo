"""A shadcn-style dashboard built with Ruo primitives.

Showcases: components with state, hover/focus, text inputs, tabs, page
navigation, grid layout, absolute positioning, progress bars and filtering.
"""

from ruo import Text, TextInput, View, useState, Style
from ruo.svg import bell, chart, dollar, folder, gear, home, layers, plus, search, users

LIGHT_THEME = {
    "radius": 10.4,
    "background": "#FFFFFF",
    "foreground": "#09090B",
    "card": "#FFFFFF",
    "card-foreground": "#09090B",
    "popover": "#FFFFFF",
    "popover-foreground": "#09090B",
    "primary": "#002DF5",
    "primary-foreground": "#FFF7ED",
    "secondary": "#F4F4F5",
    "secondary-foreground": "#18181B",
    "muted": "#F4F4F5",
    "muted-foreground": "#71717B",
    "accent": "#F4F4F5",
    "accent-foreground": "#18181B",
    "destructive": "#FF3D47",
    "border": "#E4E4E7",
    "input": "#E4E4E7",
    "ring": "#FF8904",
    "chart-1": "#FFB86A",
    "chart-2": "#FF6900",
    "chart-3": "#F54900",
    "chart-4": "#CA3500",
    "chart-5": "#9F2D00",
    "sidebar": "#FAFAFA",
    "sidebar-foreground": "#09090B",
    "sidebar-primary": "#F54900",
    "sidebar-primary-foreground": "#FFF7ED",
    "sidebar-accent": "#F4F4F5",
    "sidebar-accent-foreground": "#18181B",
    "sidebar-border": "#E4E4E7",
    "sidebar-ring": "#FF8904",
}

BG = LIGHT_THEME["background"]
CARD = LIGHT_THEME["card"]
MUTED_SURFACE = LIGHT_THEME["secondary"]
MUTED_SURFACE_2 = LIGHT_THEME["accent"]
BORDER = LIGHT_THEME["border"]
BORDER_STRONG = LIGHT_THEME["input"]
TEXT = LIGHT_THEME["foreground"]
MUTED = LIGHT_THEME["muted-foreground"]
FAINT = LIGHT_THEME["muted-foreground"]
ACCENT = LIGHT_THEME["primary"]
ACCENT_TEXT = LIGHT_THEME["primary-foreground"]
ACCENT_HOVER = LIGHT_THEME["chart-4"]
SIDEBAR = LIGHT_THEME["sidebar"]
SIDEBAR_FOREGROUND = LIGHT_THEME["sidebar-foreground"]
SIDEBAR_PRIMARY = LIGHT_THEME["sidebar-primary"]
SIDEBAR_PRIMARY_FOREGROUND = LIGHT_THEME["sidebar-primary-foreground"]
SIDEBAR_ACCENT = LIGHT_THEME["sidebar-accent"]
SIDEBAR_ACCENT_FOREGROUND = LIGHT_THEME["sidebar-accent-foreground"]
SIDEBAR_BORDER = LIGHT_THEME["sidebar-border"]
GREEN = "#15803D"
RED = LIGHT_THEME["destructive"]
AMBER = "#A16207"
GREEN_BACKGROUND = "#DCFCE7"
RED_BACKGROUND = "#FEE2E2"
AMBER_BACKGROUND = "#FEF3C7"
RADIUS = LIGHT_THEME["radius"]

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

PROJECTS = [
    ("Ruo core", "DSL, reconciler and layout", 72, "In progress"),
    ("Skia renderer", "GPU painting backend", 45, "In progress"),
    ("Toga backend", "Native widgets bridge", 88, "In review"),
    ("Docs site", "Guides and API reference", 100, "Done"),
]

CUSTOMERS = [
    ("OM", "Olivia Martin", "olivia.martin@email.com", "$2,320"),
    ("JL", "Jackson Lee", "jackson.lee@email.com", "$540"),
    ("IN", "Isabella Nguyen", "isabella.nguyen@email.com", "$1,210"),
    ("WK", "William Kim", "will@email.com", "$860"),
    ("SD", "Sofia Davis", "sofia.davis@email.com", "$410"),
]


def Icon(name, size=16, color=MUTED):
    return <name size={size} color={color} />


def Avatar(initials, size=34):
    return (
        <View
            style={{
                "width": size,
                "height": size,
                "borderRadius": size / 2,
                "backgroundColor": MUTED_SURFACE,
                "alignItems": "center",
                "justifyContent": "center",
                "borderWidth": 1,
                "borderColor": BORDER,
                "flexShrink": 0,
            }}
        >
            <Text style={{"fontSize": 11, "fontWeight": "bold", "color": TEXT}}>{initials}</Text>
        </View>
    )


def Badge(label, color=GREEN, background=GREEN_BACKGROUND):
    return (
        <View
            style={{
                "paddingVertical": 2,
                "paddingHorizontal": 8,
                "borderRadius": 999,
                "backgroundColor": background,
            }}
        >
            <Text style={{"fontSize": 12, "fontWeight": "bold", "color": color}}>{label}</Text>
        </View>
    )


def Progress(value, color=ACCENT):
    return (
        <View
            style={{
                "height": 6,
                "borderRadius": 999,
                "backgroundColor": MUTED_SURFACE_2,
                "overflow": "hidden",
            }}
        >
            <View
                style={{
                    "width": str(value) + "%",
                    "height": 6,
                    "borderRadius": 999,
                    "backgroundColor": color,
                }}
            />
        </View>
    )


def NavItem(icon, label, active=False, onPress=None):
    hovered, setHovered = useState(False)
    background = SIDEBAR_PRIMARY if active else (SIDEBAR_ACCENT if hovered else "transparent")
    color = SIDEBAR_PRIMARY_FOREGROUND if active else (SIDEBAR_ACCENT_FOREGROUND if hovered else MUTED)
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
            <Icon name={icon} size={16} color={color} />
            <Text
                style={{
                    "fontSize": 14,
                    "fontWeight": "bold" if active else "normal",
                    "color": color,
                }}
            >
                {label}
            </Text>
        </View>
    )


def Sidebar(activePage, onNavigate):
    return (
        <View
            style={{
                "width": 248,
                "backgroundColor": SIDEBAR,
                "borderRightWidth": .7,
                "borderColor": SIDEBAR_BORDER,
                "paddingVertical": 14,
                "flexShrink": 0,
                "height":100,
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
                        "backgroundColor": SIDEBAR_PRIMARY,
                        "alignItems": "center",
                        "justifyContent": "center",
                    }}
                >
                    <layers size={16} color={SIDEBAR_PRIMARY_FOREGROUND} />
                </View>
                <View style={{"gap": 1}}>
                    <Text style={{"fontSize": 14, "fontWeight": "bold", "color": SIDEBAR_FOREGROUND}}>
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
                <Avatar initials="EL" />
                <View style={{"flexGrow": 1, "gap": 1, "minWidth": 0}}>
                    <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>
                        Espoir Loemba
                    </Text>
                    <Text style={{"fontSize": 12, "color": MUTED}}>m@example.com</Text>
                </View>
            </View>
        </View>
    )


def Button(label, icon=None, primary=False, onPress=None):
    hovered, setHovered = useState(False)
    if primary:
        background = ACCENT_HOVER if hovered else ACCENT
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


def Tab(label, active=False, badge=None, onPress=None):
    hovered, setHovered = useState(False)
    background = MUTED_SURFACE_2 if active else (MUTED_SURFACE if hovered else "transparent")
    return (
        <View
            onPress={onPress}
            onHover={setHovered}
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "gap": 6,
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
            {(
                <View
                    style={{
                        "minWidth": 18,
                        "paddingHorizontal": 5,
                        "borderRadius": 999,
                        "backgroundColor": RED_BACKGROUND,
                        "alignItems": "center",
                    }}
                >
                    <Text style={{"fontSize": 10, "fontWeight": "bold", "color": RED}}>
                        {badge}
                    </Text>
                </View>
            ) if badge else None}
        </View>
    )


def StatCard(icon, label, value, delta, note, up=True):
    return (
        <View
            style={{
                "flex": 1,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": RADIUS,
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
                <Badge
                    label={delta}
                    color={GREEN if up else RED}
                    background={GREEN_BACKGROUND if up else RED_BACKGROUND}
                />
                <Text style={{"fontSize": 12, "color": FAINT}}>{note}</Text>
            </View>
        </View>
    )


def Bar(value, peak, active=False):
    height = max(int(value / peak * 220), 6)
    return (
        <View style={{"flex": 1, "alignItems": "center", "justifyContent": "flex-end",}}>
            <View style={{"justifyContent":"end","width": "64%","maxWidth": 34, "height":220, "background":"#aaa5", "borderRadius": 12,}}>
                <View
                    style={{
                        "height": height,
                        "borderTopRadius": 12,
                        "backgroundColor": "#390",
                    }}
                />
            </View>
        </View>
    )


def RevenueChart(title="Overview", description="Monthly revenue for this year."):
    peak = max(REVENUE)
    return (
        <View
            style={{
                "flex": 2,
                "minWidth": 0,
                "backgroundColor": '#ddd',
                "borderRadius": RADIUS,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <View style={{"marginBottom": 16, "gap": 2}}>
                <Text style={{"fontSize": 16, "fontWeight": "bold", "color": TEXT}}>{title}</Text>
                <Text style={{"fontSize": 13, "color": MUTED}}>{description}</Text>
            </View>
            <View style={{"flex": 1, "justifyContent": "center"}}>
                <View style={{"height": 220, "flexDirection": "row", "alignItems": "flex-end", "gap": 8}}>
                    {
                        for v in REVENUE:
                            <Bar value={v} peak={peak} active={v == peak}/>
                    }
                </View>
                <View style={{"height": 1, "backgroundColor": BORDER, "marginTop": 1}} />
                <View style={{"flexDirection": "row", "gap": 8, "marginTop": 8}}>
                    {
                        for month in MONTHS:
                            <View style={{"flex": 1, "alignItems": "center"}}>
                                <Text style={{"fontSize": 11, "color": FAINT}}>{month}</Text>
                            </View>
                    }
                </View>
            </View>
        </View>
    )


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
            <View style={{"marginRight": 12}}>
                <Avatar initials={initials} />
            </View>
            <View style={{"flexGrow": 1, "gap": 1, "minWidth": 0}}>
                <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{name}</Text>
                <Text style={{"fontSize": 12, "color": MUTED}}>{email}</Text>
            </View>
            <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{amount}</Text>
        </View>
    )


def SalesCard(query):
    needle = query.strip().lower()
    visible = [sale for sale in SALES if not needle or needle in f"{sale[1]} {sale[2]}".lower()]
    return (
        <View
            style={{
                "flex": 1,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": RADIUS,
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
            {[<SaleRow initials={a} name={b} email={c} amount={d} /> for a, b, c, d in visible]}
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
                placeholder="Search..."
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


def IconButton(icon, badge=0, onPress=None):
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
            {(
                <View
                    style={{
                        "position": "absolute",
                        "top": 5,
                        "right": 5,
                        "width": 7,
                        "height": 7,
                        "borderRadius": 999,
                        "backgroundColor": RED,
                    }}
                />
            ) if badge else None}
        </View>
    )


def Header(title, subtitle, query, onQueryChange, searchFocused, onSearchFocus, onBell, onDownload):
    return (
        <View style={{"marginBottom": 16}}>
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
                    <Text style={{"fontSize": 14, "color": MUTED}}>{subtitle}</Text>
                </View>
                <View style={{"flexDirection": "row", "alignItems": "center", "gap": 8}}>
                    <SearchField
                        query={query}
                        onQueryChange={onQueryChange}
                        focused={searchFocused}
                        onFocus={onSearchFocus}
                    />
                    <IconButton icon={bell} badge={3} onPress={onBell} />
                    <Button icon={plus} label="Download" primary onPress={onDownload} />
                </View>
            </View>
            <View style={{"height": 1, "backgroundColor": BORDER}} />
        </View>
    )


def CardHeader(title, description, action=None):
    return (
        <View style={{"flexDirection": "row", "alignItems": "flex-start", "marginBottom": 16, "gap": 12}}>
            <View style={{"flex": 1, "gap": 2, "minWidth": 0}}>
                <Text style={{"fontSize": 16, "fontWeight": "bold", "color": TEXT}}>{title}</Text>
                <Text style={{"fontSize": 13, "color": MUTED}}>{description}</Text>
            </View>
            {action}
        </View>
    )


def PageCard():
    return (
        <View
            style={{
                "flex": 1,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": RADIUS,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <CardHeader
                title="Projects"
                description="Everything your team is shipping right now."
                action={<Button label="New project" icon={plus} />}
            />
            <View style={{"flexDirection": "row", "paddingVertical": 8, "borderBottomWidth": 1, "borderColor": BORDER}}>
                <Text style={{"flex": 2, "fontSize": 12, "fontWeight": "bold", "color": FAINT}}>PROJECT</Text>
                <Text style={{"flex": 2, "fontSize": 12, "fontWeight": "bold", "color": FAINT}}>PROGRESS</Text>
                <Text style={{"width": 100, "fontSize": 12, "fontWeight": "bold", "color": FAINT}}>STATUS</Text>
            </View>
            {[
                <View
                    style={{
                        "flexDirection": "row",
                        "alignItems": "center",
                        "paddingVertical": 12,
                        "borderBottomWidth": 1,
                        "borderColor": MUTED_SURFACE,
                    }}
                >
                    <View style={{"flex": 2, "gap": 2, "minWidth": 0}}>
                        <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{name}</Text>
                        <Text style={{"fontSize": 12, "color": MUTED}}>{desc}</Text>
                    </View>
                    <View style={{"flex": 2, "gap": 6, "paddingRight": 24}}>
                        <Progress value={progress} />
                        <Text style={{"fontSize": 11, "color": FAINT}}>{str(progress) + "% complete"}</Text>
                    </View>
                    <View style={{"width": 100}}>
                        <Badge
                            label={status}
                            color={GREEN if status == "Done" else AMBER}
                            background={GREEN_BACKGROUND if status == "Done" else AMBER_BACKGROUND}
                        />
                    </View>
                </View>
                for name, desc, progress, status in PROJECTS
            ]}
        </View>
    )


def CustomersPage(query):
    needle = query.strip().lower()
    visible = [row for row in CUSTOMERS if not needle or needle in f"{row[1]} {row[2]}".lower()]
    return (
        <View
            style={{
                "flex": 1,
                "minWidth": 0,
                "backgroundColor": CARD,
                "borderRadius": RADIUS,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 20,
            }}
        >
            <CardHeader title="Customers" description="People who bought from your store." />
            {[
                <View style={{"flexDirection": "row", "alignItems": "center", "paddingVertical": 10, "borderBottomWidth": 1, "borderColor": MUTED_SURFACE}}>
                    <View style={{"marginRight": 12}}>
                        <Avatar initials={initials} />
                    </View>
                    <View style={{"flex": 1, "gap": 1, "minWidth": 0}}>
                        <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{name}</Text>
                        <Text style={{"fontSize": 12, "color": MUTED}}>{email}</Text>
                    </View>
                    <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{spent}</Text>
                </View>
                for initials, name, email, spent in visible
            ]}
            {(<Text style={{"fontSize": 13, "color": FAINT, "paddingVertical": 16}}>
                No customers match "{query}".
            </Text>) if not visible else None}
        </View>
    )


def MiniCard(label, value, delta, up=True):
    return (
        <View
            style={{
                "backgroundColor": CARD,
                "borderRadius": RADIUS,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 16,
                "gap": 8,
            }}
        >
            <Text style={{"fontSize": 13, "color": MUTED}}>{label}</Text>
            <Text style={{"fontSize": 24, "fontWeight": "bold", "color": TEXT}}>{value}</Text>
            <Badge label={delta} color={GREEN if up else RED} background={GREEN_BACKGROUND if up else RED_BACKGROUND} />
        </View>
    )


def AnalyticsPage():
    return (
        <View style={{"flex": 1, "gap": 16, "minWidth": 0}}>
            <View
                style={{
                    "display": "grid",
                    "gridTemplateColumns": "1fr 1fr 1fr",
                    "gap": 16,
                }}
            >
                <MiniCard label="Sessions" value="12,480" delta="+18%" />
                <MiniCard label="Conversion" value="3.2%" delta="-0.4%" up={False} />
                <MiniCard label="Avg. order" value="$84.20" delta="+6%" />
                <MiniCard label="Bounce rate" value="42%" delta="-8%" />
                <MiniCard label="New users" value="1,204" delta="+12%" />
                <MiniCard label="Churn" value="1.1%" delta="-0.2%" />
            </View>
            <RevenueChart title="Traffic" description="Visitors per month across all channels." />
        </View>
    )


def FormField(label, value, placeholder, onChange):
    return (
        <View style={{"gap": 6}}>
            <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{label}</Text>
            <View
                style={{
                    "paddingVertical": 6,
                    "paddingHorizontal": 12,
                    "borderRadius": 8,
                    "borderWidth": 1,
                    "borderColor": BORDER,
                    "backgroundColor": BG,
                }}
            >
                <TextInput
                    value={value}
                    placeholder={placeholder}
                    onChange={onChange}
                    style={{
                        "height": 22,
                        "backgroundColor": "transparent",
                        "color": TEXT,
                        "fontSize": 13,
                        "padding": 0,
                        "borderWidth": 0,
                    }}
                />
            </View>
        </View>
    )


def ToggleRow(title, description, on):
    return (
        <View
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "paddingVertical": 12,
                "borderBottomWidth": 1,
                "borderColor": MUTED_SURFACE,
            }}
        >
            <View style={{"flexGrow": 1, "gap": 2, "minWidth": 0}}>
                <Text style={{"fontSize": 13, "fontWeight": "bold", "color": TEXT}}>{title}</Text>
                <Text style={{"fontSize": 12, "color": MUTED}}>{description}</Text>
            </View>
            <View
                style={{
                    "width": 38,
                    "height": 22,
                    "borderRadius": 999,
                    "padding": 3,
                    "backgroundColor": ACCENT if on else MUTED_SURFACE_2,
                    "justifyContent": "center",
                    "alignItems": "flex-end" if on else "flex-start",
                }}
            >
                <View
                    style={{
                        "width": 16,
                        "height": 16,
                        "borderRadius": 999,
                        "backgroundColor": ACCENT_TEXT if on else MUTED,
                    }}
                />
            </View>
        </View>
    )


def SettingsPage():
    name, setName = useState("Espoir Loemba")
    email, setEmail = useState("m@example.com")
    notify, setNotify = useState(True)
    security, setSecurity = useState(False)
    compact, setCompact = useState(False)
    return (
        <View style={{"flex": 1, "gap": 16, "minWidth": 0, "overflow": "scroll"}}>
            <View
                style={{
                    "backgroundColor": CARD,
                    "borderRadius": RADIUS,
                    "borderWidth": 1,
                    "borderColor": BORDER,
                    "padding": 20,
                    "gap": 14,
                }}
            >
                <CardHeader title="Profile" description="This is how others see you." />
                <FormField label="Name" value={name} placeholder="Your name" onChange={setName} />
                <FormField label="Email" value={email} placeholder="you@example.com" onChange={setEmail} />
            </View>
            <View
                style={{
                    "backgroundColor": CARD,
                    "borderRadius": RADIUS,
                    "borderWidth": 1,
                    "borderColor": BORDER,
                    "padding": 20,
                }}
            >
                <CardHeader title="Preferences" description="Tune the workspace for your team." />
                <View onPress={lambda: setNotify(not notify)}>
                    <ToggleRow title="Email notifications" description="Mentions, reviews and weekly digests." on={notify} />
                </View>
                <View onPress={lambda: setSecurity(not security)}>
                    <ToggleRow title="Two-factor authentication" description="Ask for a code on new devices." on={security} />
                </View>
                <View onPress={lambda: setCompact(not compact)}>
                    <ToggleRow title="Compact tables" description="Fit more rows on wide screens." on={compact} />
                </View>
            </View>
            <View style={{"flexDirection": "row", "gap": 8, "justifyContent": "flex-end"}}>
                <Button label="Cancel" />
                <Button label="Save changes" primary />
            </View>
        </View>
    )


def NotificationsPanel():
    return (
        <View
            style={{
                "flex": 1,
                "minHeight": 320,
                "backgroundColor": CARD,
                "borderRadius": RADIUS,
                "borderWidth": 1,
                "borderColor": BORDER,
                "padding": 24,
                "alignItems": "center",
                "justifyContent": "center",
                "overflow":"hidden",
                "gap": 10,
            }}
        >
            <View
                style={{
                    "width": 44,
                    "height": 44,
                    "borderRadius": 22,
                    "backgroundColor": MUTED_SURFACE,
                    "alignItems": "center",
                    "justifyContent": "center",
                }}
            >
                <bell size={18} color={MUTED} />
            </View>
            <Text style={{"fontSize": 16, "fontWeight": "bold", "color": TEXT}}>
                You are all caught up
            </Text>
            <Text style={{"fontSize": 13, "color": MUTED}}>No new notifications right now.</Text>
        </View>
    )


def Dashboard():
    activePage, setActivePage = useState("Dashboard")
    tab, setTab = useState("Overview")
    query, setQuery = useState("")
    searchFocused, setSearchFocused = useState(False)
    downloads, setDownloads = useState(0)
    unread, setUnread = useState(3)

    def onDownload():
        setDownloads(downloads + 1)

    def onBell():
        setActivePage("Dashboard")
        setTab("Notifications")
        setUnread(0)

    subtitles = {
        "Dashboard": "Overview of your store performance.",
        "Projects": "Track what the team is shipping.",
        "Analytics": "Traffic, conversion and revenue signals.",
        "Customers": "Everyone who bought from you.",
        "Settings": "Profile and workspace preferences.",
    }
    subtitle = subtitles[activePage]
    if activePage == "Dashboard":
        subtitle = subtitle + " " + str(downloads) + " downloads."

    if tab == "Overview":
        tabContent = (
            <View style={{"gap": 16, "flex": 1, "minWidth": 0}}>
                <View style={{"flexDirection": "row", "gap": 16}}>
                    <View style={{"gap":8,}}>
                        {
                            for x in range(5):
                                <Text key={x} style={{"color":"hsl(204, 62%, 38%)", "font-familly":"bold"}}>{x}</Text>
                        }
                    </View>

                    <StatCard icon={dollar} label="Total Revenue" value="$45,231.89" delta="+20.1%" note="from last month" />
                    <StatCard icon={users} label="Subscriptions" value="+2,350" delta="+180.1%" note="from last month" />
                    <StatCard icon={folder} label="Sales" value="+12,234" delta="+19%" note="from last month" />
                    <StatCard icon={chart} label="Active Now" value="+573" delta="+201" note="since last hour" />
                </View>
                <View style={{"flexDirection": "row", "gap": 16, "flex": 1, "alignItems": "stretch", "minWidth": 0}}>
                    <RevenueChart />
                    <SalesCard query={query} />
                </View>
            </View>
        )
    elif tab == "Analytics":
        tabContent = <AnalyticsPage />
    elif tab == "Reports":
        tabContent = <PageCard />
    else:
        tabContent = <NotificationsPanel />

    if activePage == "Dashboard":
        pageContent = (
            <View style={{"gap": 16, "flex": 1, "minWidth": 0}}>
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
                    <Tab
                        label="Notifications"
                        active={tab == "Notifications"}
                        badge={unread}
                        onPress={lambda: setTab("Notifications")}
                    />
                </View>
                {tabContent}
            </View>
        )
    elif activePage == "Projects":
        pageContent = <PageCard />
    elif activePage == "Analytics":
        pageContent = <AnalyticsPage />
    elif activePage == "Customers":
        pageContent = <CustomersPage query={query} />
    else:
        pageContent = <SettingsPage />

    return (
        <View style={{"flexDirection": "row", "flex": 1, "backgroundColor": BG, "height": "100%"}}>
            <Sidebar activePage={activePage} onNavigate={setActivePage} />
            <View style={{"flex": 1, "padding": 24, "minWidth": 0, "gap": 16}}>
                <Header
                    title={activePage}
                    subtitle={subtitle}
                    query={query}
                    onQueryChange={setQuery}
                    searchFocused={searchFocused}
                    onSearchFocus={setSearchFocused}
                    onBell={onBell}
                    onDownload={onDownload}
                />
                {pageContent}
            </View>
        </View>
    )
