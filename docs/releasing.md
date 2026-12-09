# Releasing

Ruo uses a single release train: every workspace package shares the same
version and is published together when a `vX.Y.Z` tag is pushed.

## One-time setup

### GitHub environments

Each package publishes through its own environment, because PyPI rejects two
pending trusted publishers with identical GitHub configuration (owner,
repository, workflow, environment). Create them in `Settings > Environments`:

- `pypi-ruo`, `pypi-ruo-lang`, `pypi-ruo-ui`, `pypi-ruo-router`,
  `pypi-ruo-toga`, `pypi-ruo-test`
- `testpypi-ruo`, ... for dry runs

Add required reviewers or a wait timer there if you want a manual gate.

### PyPI trusted publishing

No API token is stored in GitHub: the `Release` workflow authenticates with
OIDC (`id-token: write`). For each package, add a trusted publisher on PyPI
(or a *pending* publisher before the first release):

- owner: `ruolab`
- repository: `ruo`
- workflow: `release.yml`
- environment: `pypi-<package>`

Packages: `ruo`, `ruo-lang`, `ruo-ui`, `ruo-router`, `ruo-toga`, `ruo-test`.

Repeat on TestPyPI with environments `testpypi-<package>` if you want dry runs.

## Release

1. Bump the version in every `packages/*/pyproject.toml`, then refresh the
   lockfile with `uv lock`.
2. Commit: `chore: release vX.Y.Z`.
3. Tag and push:

   ```bash
   git tag vX.Y.Z
   git push origin main --tags
   ```

4. The `Release` workflow builds every package, checks that the tag matches
   the package versions, and publishes each package in its own environment.

For a dry run, dispatch the workflow manually with target `testpypi`.

## Install script

`install.sh` is served from
`https://raw.githubusercontent.com/ruolab/ruo/main/install.sh` and only
installs prerequisites (`uv`). It does not install Ruo itself: `uvx ruo`
runs the CLI on demand.
