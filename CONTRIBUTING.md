# Contributing to Ruo

Thanks for your interest. Ruo is early-stage: small, focused changes are the
most useful.

## Setup

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/ruolab/ruo.git
cd ruo
uv sync
uv run pre-commit install
```

## Checks

Every change must pass:

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy packages tests scripts
uv run pytest
```

## Branches

- `main` is the release branch: it only receives pull requests from `develop`.
- `develop` is the integration branch: open pull requests against it.
- Feature branches start from `develop`.
- Pull requests are opened, reviewed and merged on GitHub, never merged locally.
- Every pull request links an issue (`Closes #123`).

## Commits and pull requests

- Use [Conventional Commits](https://www.conventionalcommits.org/): `feat:`,
  `fix:`, `docs:`, `refactor:`, `test:`, `chore:`.
- One logical change per commit, one topic per pull request.
- Add or update tests with the change.
- Describe the motivation in the pull request, not only the diff.

## Code style

- Python 3.12+, full type hints, `ruff` and `mypy --strict` clean.
- Public APIs are documented with docstrings.
- Keep generated scratch files in the gitignored `tmp/` directory.
- The `ruo` core must never import a backend (`toga`, `ruo_toga`, ...).

## Repository layout

See the table in [README.md](README.md). Backends and UI libraries are separate
packages so they can be replaced or extended without touching the core.
