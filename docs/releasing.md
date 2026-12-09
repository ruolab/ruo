# Releasing

Ruo uses a single release train: every workspace package shares the same
version and is published together when a `vX.Y.Z` tag is pushed. Publishing to
PyPI only happens from a tag; manual dispatches are limited to TestPyPI dry
runs and builds.

## One-time setup

### GitHub environments

Each package publishes through its own environment, because PyPI rejects two
pending trusted publishers with identical GitHub configuration (owner,
repository, workflow, environment). Environments in `Settings > Environments`:

- `pypi` for `ruo` (the core package)
- `pypi-ruo-lang`, `pypi-ruo-ui`, `pypi-ruo-router`, `pypi-ruo-toga`,
  `pypi-ruo-test` for the other packages
- `testpypi-<package>` for dry runs

Add required reviewers or a wait timer there if you want a manual gate.

### PyPI trusted publishing

No API token is stored in GitHub: the `Release` workflow authenticates with
OIDC (`id-token: write`). For each package, add a trusted publisher on PyPI
(or a *pending* publisher before the first release):

- owner: `ruolab`
- repository: `ruo`
- workflow: `release.yml`
- environment: `pypi` for `ruo`, `pypi-<package>` for the others

Packages: `ruo`, `ruo-lang`, `ruo-ui`, `ruo-router`, `ruo-toga`, `ruo-test`.

Repeat on TestPyPI with environments `testpypi-<package>` if you want dry runs.

## Release

Releases go `develop` → `main` through a pull request, then a tag on `main`.

1. On `develop`, bump the version in every `packages/*/pyproject.toml` and
   refresh the lockfile with `uv lock`.
2. Commit `chore: release vX.Y.Z` and open a PR from `develop` to `main`.
3. Merge the PR.
4. On `main`, tag the merge commit and push the tag:

   ```bash
   git checkout main
   git pull
   git tag vX.Y.Z
   git push origin vX.Y.Z
   ```

5. The `Release` workflow builds every package, checks that the tag matches
   the package versions, and publishes each package in its own environment.
   Pushing a tag is the only way to publish to PyPI.

For a dry run, dispatch the workflow manually with target `testpypi`.

For a partial release (PyPI limits pending publishers to 3 at a time),
dispatch with an explicit package list, for example
`packages=ruo,ruo-lang,ruo-ui`.

## Install script

`install.sh` is served from
`https://raw.githubusercontent.com/ruolab/ruo/main/install.sh`. It installs
`uv` if missing and checks for `git`. Platform toolchains are detected only
when requested (`--desktop`, `--android`, `--ios`, `--all`) and are never
installed automatically. It does not install Ruo itself: `uvx ruo` runs the
CLI on demand.
