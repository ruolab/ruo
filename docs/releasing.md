# Releasing

Runo uses a single release train: every workspace package shares the same
version and is published together when a `vX.Y.Z` tag is pushed.

## One-time setup

### GitHub environments

Create two environments in the repository settings (`Settings > Environments`):

- `pypi`
- `testpypi`

Add required reviewers or a wait timer there if you want a manual gate.

### PyPI trusted publishing

No API token is stored in GitHub: the `Release` workflow authenticates with
OIDC (`id-token: write`). For each package, add a trusted publisher on PyPI
(or a *pending* publisher before the first release):

- owner: `runolab`
- repository: `runo`
- workflow: `release.yml`
- environment: `pypi`

Packages: `runo`, `runo-lang`, `runo-ui`, `runo-router`, `runo-toga`,
`runo-test`.

Repeat on TestPyPI with environment `testpypi` if you want dry runs.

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
   the package versions, and publishes to PyPI.

For a dry run, dispatch the workflow manually with target `testpypi`.

## Install script

`install.sh` is served from
`https://raw.githubusercontent.com/runolab/runo/main/install.sh` and only
installs prerequisites (`uv`). It does not install Runo itself: `uvx runo`
runs the CLI on demand.
