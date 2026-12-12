# Ruo

Native cross-platform UI for Python, with JSX and an Expo-like developer experience.

Ruo is an early-stage framework. The repository is a scaffold today: no
runnable app yet. The goal is a minimal core with a CSS-like style engine,
pluggable native backends, a file-based router and community UI libraries.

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
| `packages/elUI` | El UI: shadcn-style component + icon registry copied with `ruo add` |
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
