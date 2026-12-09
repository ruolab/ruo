# Runo

Native cross-platform UI for Python, with JSX and an Expo-like developer experience.

Runo is an early-stage framework. The repository is a scaffold today: no
runnable app yet. The goal is a minimal core with a CSS-like style engine,
pluggable native backends, a file-based router and community UI libraries.

## Principles

- **Minimal core**: `View`, `Text`, `TextInput`, `Image`. Layout is expressed
  through style properties (`display: flex | grid | block`), never through
  wrapper components like `Row` or `Grid`.
- **CSS-like styling**: camelCase properties, `className` support, typed
  `Style` objects in Python.
- **Pluggable backends**: Toga is the first backend, not the architecture.
- **Community UI libraries**: the official `runo-ui` is just one consumer of
  the core.

## Repository layout

| Path | Purpose |
| --- | --- |
| `packages/runo` | Core: elements, reconciler, hooks, style, layout, host protocol, CLI |
| `packages/runo-lang` | JSX transform and import hook |
| `packages/runo-ui` | Official components and default theme |
| `packages/runo-router` | File-based router |
| `packages/runo-toga` | Toga backend |
| `packages/runo-test` | Headless backend and backend conformance kit |

## Install

Prerequisites (`uv`) with curl:

```bash
curl -LsSf https://raw.githubusercontent.com/runolab/runo/main/install.sh | sh
```

Once released on PyPI:

```bash
uvx runo --help
```

Until then, from a clone: `uv run runo`.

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
