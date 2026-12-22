"""rs-code: a VS Code-style editor built with Ruo.

Everything is Ruo primitives (View, Text, Input) plus one store: the
explorer, tabs, syntax-colored editor, terminal, palette, menus and status
bar all read and update :class:`store.EditorState`.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from components.ActivityBar import ActivityBar
from components.Editor import Editor
from components.Explorer import Sidebar
from components.MenuBar import MenuBar
from components.Palette import Palette
from components.StatusBar import StatusBar
from components.Tabs import Tabs
from components.Terminal import Terminal
from ruo import View, createStore, useRef, useStore
from store import (
    clearSelection,
    clearTerminal,
    closeFile,
    compositionEnd,
    compositionStart,
    compositionUpdate,
    copyEvent,
    cutEvent,
    deleteBackward,
    deleteForward,
    dragExtend,
    dragStart,
    dragTo,
    endDrag,
    execute,
    historyStep,
    initialState,
    insertText,
    menuAction,
    moveCursor,
    movePalette,
    notify,
    openFile,
    pasteEvent,
    runPalette,
    runTerminal,
    selectAll,
    selectWord,
    setActivity,
    setCommand,
    setCursor,
    setMenu,
    setPalette,
    setPaletteQuery,
    setSearch,
    shortcut,
    splitLine,
    startDrag,
    toggleFolder,
    toggleTerminal,
)
from ruo_router import screen
from theme import palette as themeColors


Action = Callable[..., Any]


@dataclass(frozen=True)
class Actions:
    """Every callback the components can run."""

    open: Action
    close: Action
    toggleFolder: Action
    pointerDown: Action
    pointerMove: Action
    doubleClick: Action
    copy: Action
    cut: Action
    paste: Action
    compositionStart: Action
    compositionUpdate: Action
    compositionEnd: Action
    editorKey: Action
    setCommand: Action
    terminalKey: Action
    clearTerminal: Action
    toggleTerminal: Action
    setSearch: Action
    openPalette: Action
    closePalette: Action
    setQuery: Action
    runPalette: Action
    paletteKey: Action
    theme: Action
    activity: Action
    menu: Action
    menuAction: Action
    closeMenu: Action
    install: Action
    startDebug: Action
    startSidebarDrag: Action
    startPanelDrag: Action
    dragSidebar: Action
    dragPanel: Action
    endDrag: Action


def editorKey(state, key: str):
    """Keys of the editor surface: navigation, selection and typing."""
    handled = shortcut(state, key)
    if handled is not None:
        return handled
    extend = key.startswith("shift+")
    base = key.removeprefix("shift+")
    if base == "Enter":
        return splitLine(state)
    if base == "Backspace":
        return deleteBackward(state)
    if base == "Delete":
        return deleteForward(state)
    if base == "ArrowLeft":
        return moveCursor(state, columnDelta=-1, extend=extend)
    if base == "ArrowRight":
        return moveCursor(state, columnDelta=1, extend=extend)
    if base == "ArrowUp":
        return moveCursor(state, lineDelta=-1, extend=extend)
    if base == "ArrowDown":
        return moveCursor(state, lineDelta=1, extend=extend)
    if base == "Home":
        return setCursor(state, state.cursor[0], 0, extend)
    if base == "End":
        return setCursor(state, state.cursor[0], len(state.lines[state.cursor[0]]), extend)
    if base == "Tab":
        return insertText(state, "    ")
    if base == "Escape":
        return clearSelection(state)
    if key == "ctrl+a":
        return selectAll(state)
    if len(key) == 1:
        return insertText(state, key)
    return state


def terminalKey(state, key: str):
    """Keys of the terminal input."""
    handled = shortcut(state, key)
    if handled is not None:
        return handled
    if key == "Enter":
        return runTerminal(state)
    if key == "ArrowUp":
        return historyStep(state, "up")
    if key == "ArrowDown":
        return historyStep(state, "down")
    return state


def paletteKey(state, key: str):
    """Keys of the palette input."""
    if key == "Escape":
        return setPalette(state, False)
    if key == "Enter":
        return runPalette(state)
    if key == "ArrowDown":
        return movePalette(state, 1)
    if key == "ArrowUp":
        return movePalette(state, -1)
    return shortcut(state, key) or state


@screen
def Index(params):
    """The editor window."""
    holder = useRef(None)
    if holder.current is None:
        holder.current = createStore(initialState())
    store = holder.current
    state = useStore(store)

    def act(transition: Action, *fixed: Any) -> Action:
        """A component callback that runs *transition* on the store."""

        def run(*args: Any) -> None:
            store.update(lambda current: transition(current, *fixed, *args))

        return run

    actions = Actions(
        open=act(openFile),
        close=act(closeFile),
        toggleFolder=act(toggleFolder),
        pointerDown=act(dragStart),
        pointerMove=act(dragExtend),
        doubleClick=act(selectWord),
        copy=act(lambda s, data: copyEvent(s, data)),
        cut=act(lambda s, data: cutEvent(s, data)),
        paste=act(lambda s, data: pasteEvent(s, data)),
        compositionStart=act(compositionStart),
        compositionUpdate=act(compositionUpdate),
        compositionEnd=act(compositionEnd),
        editorKey=act(editorKey),
        setCommand=act(setCommand),
        terminalKey=act(terminalKey),
        clearTerminal=act(clearTerminal),
        toggleTerminal=act(toggleTerminal),
        setSearch=act(setSearch),
        openPalette=act(setPalette, True),
        closePalette=act(setPalette, False),
        setQuery=act(setPaletteQuery),
        runPalette=act(runPalette),
        paletteKey=act(paletteKey),
        theme=act(lambda s, name: execute(s, f"theme:{name}")),
        activity=act(setActivity),
        menu=act(setMenu),
        menuAction=act(menuAction),
        closeMenu=act(setMenu, None),
        install=act(lambda s, name: notify(s, f"Extension '{name}' installed.")),
        startDebug=act(execute, "debug"),
        startSidebarDrag=lambda event: act(startDrag, "sidebar", event.page_x)(),
        startPanelDrag=lambda event: act(startDrag, "panel", event.page_y)(),
        dragSidebar=lambda event: act(dragTo, event.page_x)(),
        dragPanel=lambda event: act(dragTo, event.page_y)(),
        # Pointer handlers receive the event; this transition ignores it.
        endDrag=lambda *_: act(endDrag)(),
    )

    colors = themeColors(state.theme)
    return (
        <View
            className="app"
            style={
                {
                    "flex": 1,
                    "width": "100%",
                    "height": "100%",
                    "flexDirection": "column",
                    "position": "relative",
                    "backgroundColor": colors["editor"],
                }
            }
        >
            <MenuBar state={state} actions={actions} colors={colors} />
            {state.menu and (
                <View
                    style={
                        {
                            "position": "absolute",
                            "top": 0,
                            "left": 0,
                            "right": 0,
                            "bottom": 0,
                            "zIndex": 9,
                        }
                    }
                    onPress={actions.closeMenu}
                />
            )}
            <View style={{"flexDirection": "row", "flex": 1, "minHeight": 0}}>
                <ActivityBar state={state} actions={actions} colors={colors} />
                {state.sidebarOpen and (
                    <View
                        className="sidebar"
                        style={
                            {
                                "width": state.sidebarWidth,
                                "backgroundColor": colors["sidebar"],
                                "flexDirection": "column",
                                "borderRightWidth": 1,
                                "borderRightColor": colors["border"],
                            }
                        }
                    >
                        <Sidebar state={state} actions={actions} colors={colors} />
                    </View>
                )}
                {state.sidebarOpen and (
                    <View
                        className="resize-x"
                        style={
                            {
                                "width": 5,
                                "marginLeft": -3,
                                "marginRight": -2,
                                "zIndex": 5,
                                "cursor": "col-resize",
                            }
                        }
                        onPointerDown={actions.startSidebarDrag}
                        onPointerMove={actions.dragSidebar}
                        onPointerUp={actions.endDrag}
                    />
                )}
                <View style={{"flex": 1, "minWidth": 0, "flexDirection": "column"}}>
                    <Tabs state={state} actions={actions} colors={colors} />
                    <Editor state={state} actions={actions} colors={colors} />
                    {state.terminalOpen and (
                        <View
                            className="resize-y"
                            style={
                                {
                                    "height": 5,
                                    "marginTop": -3,
                                    "marginBottom": -2,
                                    "zIndex": 5,
                                    "cursor": "row-resize",
                                }
                            }
                            onPointerDown={actions.startPanelDrag}
                            onPointerMove={actions.dragPanel}
                            onPointerUp={actions.endDrag}
                        />
                    )}
                    {state.terminalOpen and (
                        <Terminal state={state} actions={actions} colors={colors} />
                    )}
                </View>
            </View>
            <StatusBar state={state} actions={actions} colors={colors} />
            <Palette state={state} actions={actions} colors={colors} />
        </View>
    )
