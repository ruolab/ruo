# Tasks Ruo

Ce dossier contient le backlog pour reprendre les lacunes. Les mémoires détaillées sont dans [`../memoires/`](../memoires/).
Il ne s'agit pas de lister ce qui est déjà livré : vérifier `git log`, `memoires/CONTINUITY`, tests, `Style`, `STYLE_ALIASES`, renderer source avant commencer.

## Format d’une tâche

```yaml
id: CSS-BORDER-STYLE
title: ...
priority: P0 | P1 | P2 | P3
status: todo | in-progress | blocked | done
backend: ruo | skia | gsk | cairo | toga | all
depends_on: []
files: []
tests: []
acceptance: []
```

## Conventions

- **French** docs / responses ; **English** code identifiers, file names, commits, error messages.
- Conventional Commits atomiques. Une fonction = un commit ; un bloc = un commit.
- `git diff --check`, `git status`, pull `--ff-only`, push, PR checks, merge sans bypass.
- Pas commit scratch / PNG / SVG test / `tmp`.
- Pas toucher `examples/showcase/dashboard.py`, `packages/ruo/src/ruo/__init__.py`, `packages/ruo/src/ruo/css.py`, `packages/ruo/tests/test_css.py`, autres travaux locaux sans vérifier `git status` + `git diff` + accord.
- Ne pas casser API publique sans test + migration.
- Ne pas implémenter property parser seulement ; renderer + tests + docs + `@supports` + renderer parity.
- Ne pas déclarer fixed sans verification `format`, `lint`, `typecheck`, `tests`, evidence.
- Tests `xvfb-run`, GTK4, Skia, Cairo, Toga, platform requirements selon backend.
- Protocole `ruo://`.
- Ne pas inventer unsupported CSS. Si impossible, écrire `not implemented` + test `@supports` / renderer check.
- Ne pas patcher `renderPng`, `renderSvg`, `renderPixels`, GSk ensemble sans test par renderer.
- **No force push**, no shared history rewrite, no AI co-author.
- **No full claim** : `CSS quality`, `ultra XK`, `vector`, `pixel-perfect`, `responsive`, `all backends`, `superior competition`, `HTML rendering` sans preuve.

## Priorités

- **P0** : régression verified, crash, correctness blocker, user data, security, renderer / CSS failure blocking.
- **P1** : CSS high impact + rendering correctness + responsive + typography + box model + selectors + color + rendering output + a11y.
- **P2** : renderer parity + advanced CSS + motion + media + vector / PDF / HDR + performance + docs.
- **P3** : niche CSS / SVG / animation / advanced web compatibility + research.
