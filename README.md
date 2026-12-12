# Ruo

Native cross-platform UI for Python, with JSX and an Expo-like developer experience.

Ruo is an early-stage framework. It already runs real applications: a core
reconciler with hooks, a CSS-like style engine, a GTK/Skia window backend, a
file-based router and a CLI (`ruo new`, `ruo init`, `ruo start`). See
`docs/guide.md` for the current API.

## Principles

- **Minimal core**: `View`, `Text`, `TextInput`, `Image`. Layout is expressed
  through style properties (`display: flex | grid | block`), never through
  wrapper components like `Row` or `Grid`.
- **CSS-like styling**: camelCase properties, `className` support, typed
  `Style` objects in Python.
- **Pluggable backends**: Toga is the first backend, not the architecture.
- **Community UI libraries**: the official `ruo-ui` is just one consumer of
  the core.

## Repository layout

| Path | Purpose |
| --- | --- |
| `packages/ruo` | Core: elements, reconciler, hooks, style, layout, host protocol, CLI |
| `packages/ruo-lang` | JSX transform and import hook |
| `packages/ruo-ui` | Official components and default theme |
| `packages/elui` | ELUI: shadcn-style component + icon registry copied with `ruo add` |
| `packages/ruo-router` | File-based router |
| `packages/ruo-toga` | Toga backend |
| `packages/ruo-test` | Headless backend and backend conformance kit |

## Install

Prerequisites with curl:

```bash
curl -LsSf https://raw.githubusercontent.com/ruolab/ruo/main/install.sh | sh
```

Platform toolchains are only detected when requested:

```bash
curl -LsSf https://raw.githubusercontent.com/ruolab/ruo/main/install.sh | sh -s -- --android
```

Then run the CLI without installing it:

```bash
uvx ruo --help
```

## Development

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy packages tests
```

## License

MIT
