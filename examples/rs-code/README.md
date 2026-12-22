# rs-code

A VS Code-style code editor built entirely with Ruo primitives - a
demonstration that real, dense desktop UIs fit in `View`, `Text` and `Input`.

## What it shows

- **The VS Code shell**: menu bar with dropdown menus, activity bar, explorer,
  tabs, breadcrumb, editor with a gutter and a minimap, terminal panel and the
  blue status bar - all flexbox rows and columns, no widgets.
- **Syntax highlighting** for Python, CSS, TOML and Markdown, from a small
  tokenizer (`src/syntax.py`) that colors each token with a `Text` span.
- **One store for the whole window**: `src/store.py` holds a frozen
  `EditorState` and pure transitions (`openFile`, `commitLine`, `runTerminal`,
  `execute`...). Components read the state and call actions; nothing mutates
  in place.
- **A real terminal** with commands: `help`, `ls`, `cat <file>`,
  `open <file>`, `git status`, `theme dark|light`, `ruo start`, and history on
  ArrowUp/ArrowDown.
- **A command palette** listing commands and files, filtered as you type.
- **Multiline editing**: the editor is a caret/selection model over the text
  buffer - click to place the caret, type to insert, Enter splits a line,
  Backspace joins, Shift+arrows select, mouse drag selects across lines,
  Ctrl+A selects all, Ctrl+Z/Ctrl+Y undo and redo, and copy/cut/paste go
  through the backend's clipboard events (the system clipboard on web and
  desktop) with the editor's own clipboard as fallback. The caret is a block
  over the current character and the selection uses VS Code's blue.
- **Two themes**: Dark+ and Light+, toggled from the View menu, the palette or
  the settings panel.

## Run

```bash
uv run ruo start                 # desktop window (or the web without a display)
uv run ruo start --backend web   # browser
uv run ruo start --once         # render once, print the tree
```

## Structure

- `src/app/index.py`: the editor window, wiring the store to the components
- `src/app/layout.py`, `src/app/about.py`: the shared layout and a second route
- `src/store.py`: `EditorState`, its pure transitions, the menus and commands
- `src/workspace.py`: the fictional Acme workspace (tree and file contents)
- `src/syntax.py`: the line tokenizer behind the colors
- `src/theme.py`: the Dark+/Light+ palettes
- `src/components/`: `MenuBar`, `ActivityBar`, `Explorer`, `Tabs`, `Editor`,
  `Terminal`, `Palette`, `StatusBar`, `Icon`
- `src/tests/`: store transitions and rendered interactions (`uv run pytest`)

## Notes

- The icons are drawn with `ruo.svg` primitives (`Svg`, `Path`, `Circle`,
  `Line`), so no icon assets are needed.
- Shortcuts that need modifiers (`Ctrl+S`, `Ctrl+P`, ...) fire on the
  backends that report them (web and desktop Skia); the menus and buttons
  do the same actions everywhere. Plain keys (`Enter`, `Escape`, arrows,
  `F1`) work on every backend.
- `autoFocus` is honored by the web backend; elsewhere click a field before
  typing.
- IME composition is shown underlined at the caret and committed when the
  composition ends, on backends that send composition events (web and desktop
  Skia; the Toga backend maps native widgets instead).
- Panels resize by dragging their edge (pointer events with page
  coordinates).
