"""The sidebar: explorer, search, source control, run, extensions, settings."""

from __future__ import annotations

from components.Icon import Icon
from components.styles import field
from ruo import Input, Text, View
from utils import baseName
from workspace import TREE, languageColor

EXTENSIONS = (
    ("Ruo Language Support", "ruolab", "Syntax, snippets and IntelliSense for Ruo.", "3.2M"),
    ("Python", "Microsoft", "Rich language support for Python.", "121M"),
    ("Pylance", "Microsoft", "Fast, feature-rich language server.", "87M"),
    ("GitLens", "GitKraken", "Supercharge Git inside the editor.", "29M"),
    ("Prettier", "Prettier", "Code formatter using prettier.", "44M"),
)


def SectionTitle(title, colors, extra=None):
    """A sidebar title with optional trailing actions."""
    return (
        <View
            style={{
                "flexDirection": "row",
                "alignItems": "center",
                "justifyContent": "space-between",
                "paddingLeft": 20,
                "paddingRight": 10,
                "height": 34,
            }}
        >
            <Text
                style={
                    {
                        "fontSize": 11,
                        "letterSpacing": 1,
                        "color": colors["sidebarTitle"],
                    }
                }
            >
                {title}
            </Text>
            {extra or <View />}
        </View>
    )


def FileRow(path, depth, state, actions, colors):
    """One file: language dot, name, an M when modified."""
    dirty = state.dirty(path)
    active = state.active == path
    return (
        <View
            className="row"
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "height": 22,
                    "paddingLeft": 14 + depth * 12,
                    "paddingRight": 8,
                    "backgroundColor": colors["hover"] if active else "transparent",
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
                        "marginRight": 7,
                        "backgroundColor": languageColor(path),
                    }
                }
            />
            <Text
                style={
                    {
                        "fontSize": 13,
                        "color": colors["text"] if active else colors["muted"],
                        "flex": 1,
                    }
                }
            >
                {baseName(path)}
            </Text>
            {dirty and <Text style={{"color": colors["text"], "fontSize": 13}}>M</Text>}
        </View>
    )


def FolderRow(path, depth, expanded, actions, colors):
    """One folder: chevron and uppercased name."""
    return (
        <View
            className="row"
            style={
                {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "height": 22,
                    "paddingLeft": 6 + depth * 12,
                }
            }
            onPress={lambda: actions.toggleFolder(path)}
        >
            <Icon name="chevronDown" size={14} color={colors["muted"]} />
            <Text style={{"fontSize": 12, "fontWeight": "bold", "color": colors["text"]}}>
                {path.rsplit("/", 1)[-1].upper()}
            </Text>
        </View>
    )


def Tree(entries, prefix, depth, state, actions, colors):
    """The workspace tree flattened into rows, honoring expanded folders."""
    rows: list = []
    for entry in entries:
        if isinstance(entry, str):
            rows.append(
                <FileRow
                    path={prefix + entry}
                    depth={depth}
                    state={state}
                    actions={actions}
                    colors={colors}
                />
            )
            continue
        name, children = entry
        path = prefix + name
        expanded = path in state.expanded
        rows.append(
            <FolderRow
                path={path}
                depth={depth}
                expanded={expanded}
                actions={actions}
                colors={colors}
            />
        )
        if expanded:
            rows.append(
                <Tree
                    entries={children}
                    prefix={path + "/"}
                    depth={depth + 1}
                    state={state}
                    actions={actions}
                    colors={colors}
                />
            )
    return rows


def Explorer(state, actions, colors):
    """The default sidebar: the Acme file tree."""
    return (
        <View style={{"flexDirection": "column", "flex": 1, "minHeight": 0}}>
            <SectionTitle
                title="EXPLORER"
                colors={colors}
                extra={
                    <View style={{"flexDirection": "row", "gap": 6}}>
                        <Icon name="more" size={14} color={colors["muted"]} />
                    </View>
                }
            />
            <View
                style={
                    {
                        "flexDirection": "row",
                        "alignItems": "center",
                        "height": 22,
                        "paddingLeft": 6,
                    }
                }
            >
                <Icon name="chevronDown" size={14} color={colors["text"]} />
                <Text style={{"fontSize": 11, "fontWeight": "bold", "color": colors["text"]}}>
                    ACME-APP
                </Text>
            </View>
            <View style={{"flexDirection": "column", "overflow": "auto", "flex": 1}}>
                <Tree
                    entries={TREE}
                    prefix=""
                    depth={0}
                    state={state}
                    actions={actions}
                    colors={colors}
                />
            </View>
        </View>
    )


def Search(state, actions, colors):
    """Search across the workspace; a result jumps to its file."""
    query = state.search.strip()
    results: list = []
    if query:
        needle = query.casefold()
        for path, lines in state.contents.items():
            for number, line in enumerate(lines, start=1):
                if needle in line.casefold():
                    results.append((path, number, line.strip()))
    return (
        <View style={{"flexDirection": "column", "flex": 1, "minHeight": 0}}>
            <SectionTitle title="SEARCH" colors={colors} />
            <View style={{"paddingLeft": 12, "paddingRight": 12, "paddingBottom": 8}}>
                <Input
                    className="search-input"
                    autoFocus
                    value={state.search}
                    placeholder="Search"
                    onChange={lambda text: actions.setSearch(text)}
                    style={field(colors, height=26, fontSize=13)}
                />
            </View>
            <Text style={{"fontSize": 12, "color": colors["muted"], "paddingLeft": 16}}>
                {f"{len(results)} results in {len(state.contents)} files" if query else ""}
            </Text>
            <View style={{"flexDirection": "column", "overflow": "auto", "flex": 1}}>
                {for path, number, text in results[:40]:
                    <View
                        style={
                            {
                                "flexDirection": "column",
                                "paddingLeft": 14,
                                "paddingTop": 3,
                                "paddingBottom": 3,
                            }
                        }
                        onPress={lambda path=path: actions.open(path)}
                    >
                        <View style={{"flexDirection": "row", "gap": 6}}>
                            <Text style={{"fontSize": 12, "color": colors["text"]}}>
                                {baseName(path)}
                            </Text>
                            <Text style={{"fontSize": 12, "color": colors["faint"]}}>
                                {f"{path}:{number}"}
                            </Text>
                        </View>
                        <Text style={{"fontSize": 12, "color": colors["muted"]}}>{text}</Text>
                    </View>}
            </View>
        </View>
    )


def SourceControl(state, actions, colors):
    """Changed files, staged-style."""
    changed = state.changedFiles()
    return (
        <View style={{"flexDirection": "column", "flex": 1, "minHeight": 0}}>
            <SectionTitle title="SOURCE CONTROL" colors={colors} />
            <View style={{"paddingLeft": 16, "paddingRight": 16, "paddingBottom": 8}}>
                <Input
                    value=""
                    placeholder="Message (press Enter to commit)"
                    style={field(colors, height=26, fontSize=12)}
                />
            </View>
            <View style={{"flexDirection": "row", "alignItems": "center", "paddingLeft": 12}}>
                <Text style={{"fontSize": 11, "fontWeight": "bold", "color": colors["text"]}}>
                    Changes
                </Text>
                <Text style={{"fontSize": 11, "color": colors["muted"], "paddingLeft": 4}}>
                    {len(changed)}
                </Text>
            </View>
            {for path in changed:
                <View
                    className="row"
                    style={
                        {
                            "flexDirection": "row",
                            "alignItems": "center",
                            "height": 22,
                            "paddingLeft": 18,
                        }
                    }
                    onPress={lambda path=path: actions.open(path)}
                >
                    <Text style={{"fontSize": 12, "color": colors["text"], "flex": 1}}>
                        {baseName(path)}
                    </Text>
                    <Text style={{"fontSize": 12, "color": colors["yellow"], "marginRight": 10}}>
                        M
                    </Text>
                </View>}
            {not changed and (
                <Text
                    style={
                        {
                            "fontSize": 12,
                            "color": colors["muted"],
                            "paddingLeft": 16,
                            "paddingTop": 5,
                        }
                    }
                >
                    No changes. The working tree is clean.
                </Text>
            )}
        </View>
    )


def Extensions(state, actions, colors):
    """An extension list; a click installs one."""
    return (
        <View style={{"flexDirection": "column", "flex": 1, "minHeight": 0}}>
            <SectionTitle title="EXTENSIONS" colors={colors} />
            <View style={{"flexDirection": "column", "overflow": "auto", "flex": 1}}>
                {for name, author, description, downloads in EXTENSIONS:
                    <View
                        style={
                            {
                                "flexDirection": "row",
                                "gap": 8,
                                "paddingLeft": 12,
                                "paddingRight": 12,
                                "paddingTop": 6,
                                "paddingBottom": 6,
                            }
                        }
                        onPress={lambda name=name: actions.install(name)}
                    >
                        <View
                            style={
                                {
                                    "width": 32,
                                    "height": 32,
                                    "borderRadius": 4,
                                    "backgroundColor": colors["hover"],
                                    "alignItems": "center",
                                    "justifyContent": "center",
                                }
                            }
                        >
                            <Icon name="extensions" size={18} color={colors["accent"]} />
                        </View>
                        <View style={{"flexDirection": "column", "flex": 1}}>
                            <Text style={{"fontSize": 13, "color": colors["text"]}}>{name}</Text>
                            <Text style={{"fontSize": 11, "color": colors["muted"]}}>
                                {description}
                            </Text>
                            <Text style={{"fontSize": 11, "color": colors["faint"]}}>
                                {author} - {downloads} downloads
                            </Text>
                        </View>
                    </View>}
            </View>
        </View>
    )


def RunPanel(state, actions, colors):
    """Run and debug configurations."""
    rows = ("Run current file", "Debug tests", "Attach to process")
    return (
        <View style={{"flexDirection": "column", "flex": 1, "minHeight": 0}}>
            <SectionTitle title="RUN AND DEBUG" colors={colors} />
            {for label in rows:
                <View
                    className="row"
                    style={
                        {
                            "flexDirection": "row",
                            "alignItems": "center",
                            "gap": 8,
                            "height": 26,
                            "paddingLeft": 16,
                        }
                    }
                    onPress={actions.startDebug}
                >
                    <Icon name="run" size={13} color={colors["green"]} />
                    <Text style={{"fontSize": 13, "color": colors["text"]}}>{label}</Text>
                </View>}
            <Text
                style={
                    {
                        "fontSize": 12,
                        "color": colors["muted"],
                        "paddingLeft": 16,
                        "paddingTop": 8,
                    }
                }
            >
                To customize Run and Debug, open a folder and create a launch.json file.
            </Text>
        </View>
    )


def SettingsPanel(state, actions, colors):
    """A few real settings: theme, terminal and editor preferences."""
    themes = ("dark", "light")
    return (
        <View style={{"flexDirection": "column", "flex": 1, "minHeight": 0}}>
            <SectionTitle title="SETTINGS" colors={colors} />
            <View style={{"paddingLeft": 14, "paddingRight": 14, "gap": 10}}>
                <Text style={{"fontSize": 12, "color": colors["muted"]}}>Color Theme</Text>
                <View style={{"flexDirection": "row", "gap": 6}}>
                    {for name in themes:
                        <View
                            style={
                                {
                                    "paddingLeft": 10,
                                    "paddingRight": 10,
                                    "paddingTop": 4,
                                    "paddingBottom": 4,
                                    "borderRadius": 3,
                                    "borderWidth": 1,
                                    "borderColor": (
                                        colors["accent"]
                                        if state.theme == name
                                        else colors["border"]
                                    ),
                                    "backgroundColor": (
                                        colors["selection"]
                                        if state.theme == name
                                        else "transparent"
                                    ),
                                }
                            }
                            onPress={lambda name=name: actions.theme(name)}
                        >
                            <Text style={{"fontSize": 12, "color": colors["text"]}}>
                                {name.capitalize() + "+"}
                            </Text>
                        </View>}
                </View>
                <View style={{"height": 1, "backgroundColor": colors["border"]}} />
                <View
                    className="row"
                    style={
                        {
                            "flexDirection": "row",
                            "justifyContent": "space-between",
                            "alignItems": "center",
                            "height": 26,
                        }
                    }
                    onPress={actions.toggleTerminal}
                >
                    <Text style={{"fontSize": 12, "color": colors["text"]}}>Show Terminal</Text>
                    <Text style={{"fontSize": 12, "color": colors["muted"]}}>
                        {"On" if state.terminalOpen else "Off"}
                    </Text>
                </View>
                <View style={{"height": 1, "backgroundColor": colors["border"]}} />
                <Text style={{"fontSize": 12, "color": colors["muted"]}}>
                    Font Size: 13px - Tab Size: 4 - Word Wrap: off
                </Text>
            </View>
        </View>
    )


def Sidebar(state, actions, colors):
    """The sidebar content matching the active activity."""
    activity = state.activity
    if activity == "search":
        return <Search state={state} actions={actions} colors={colors} />
    if activity == "source":
        return <SourceControl state={state} actions={actions} colors={colors} />
    if activity == "extensions":
        return <Extensions state={state} actions={actions} colors={colors} />
    if activity == "run":
        return <RunPanel state={state} actions={actions} colors={colors} />
    if activity == "settings":
        return <SettingsPanel state={state} actions={actions} colors={colors} />
    return <Explorer state={state} actions={actions} colors={colors} />
