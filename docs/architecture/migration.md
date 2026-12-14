# Migration vers l’architecture cible

## Principe

Aucune logique ne change pendant un déplacement. Un commit = un déplacement
(vérifié), pas un déplacement + refonte. Une façade temporaire conserve l’API
publique : `ruo/runtime.py` réexporte `core` et `hooks` tant que les imports
historiques existent.

## Correspondance des modules actuels

| Actuel (`ruo/`) | Lignes | Cible |
| --- | ---: | --- |
| `__init__.py` | 110 | façade seule |
| `element.py` | 102 | `core/element.py` + `core/children.py` |
| `host.py` | 45 | `platform/host.py` |
| `focus.py` | 40 | `focus/scope.py` |
| `link.py` | 213 | `navigation/{context,href,event,link}.py` |
| `media.py` | 228 | `media/{kind,registry,ruoview,component}.py` |
| `source.py` | 132 | `source/{limits,schemes,readers,blob}.py` |
| `forms.py` | 160 | `components/forms.py` (state / form / label) |
| `controls.py` | 159 | `components/controls/{checkbox,radio,switch}.py` |
| `dialog.py` | 127 | `components/dialog.py` |
| `svg.py` | 376 | `components/svg/{primitives,icons,render}.py` |
| `motion.py` | 536 | `motion/{types,parse,interpolate,keyframes,components}.py` |
| `canvas.py` | 563 | `canvas/{commands,svg,scene,project}.py` |
| `style.py` | 454 | `styling/{values,style,merge,theme,sheet}.py` |
| `css.py` | 2553 | `styling/css/**` |
| `layout.py` | 1466 | `layout/**` |
| `runtime.py` | 2193 | `core/**` + `hooks/**` |
| `create.py` | 117 | `devtools/create.py` |
| `start.py` | 170 | `devtools/start.py` |
| `registry.py` | 338 | `devtools/registry.py` |
| `cli.py` | 110 | `devtools/cli.py` |

## Contraintes de migration

- `layout.py` (module) et `layout/` (paquet) ne peuvent pas coexister : créer
  `layout/` quand `layout.py` est supprimé, avec shim `ruo/layout.py`.
- Même règle pour `css.py` → `styling/css/`, `media.py` → `media/`,
  `source.py` → `source/`, `motion.py` → `motion/`, `canvas.py` → `canvas/`.
- `registry_templates/` reste à côté de `devtools/registry.py` ; corriger
  `Path(__file__).parent` et les tests de `create.py`/`registry.py`.
- L’API publique `from ruo import ...` ne change pas avant la phase 7.
- `ruo_skia`, `ruo_toga` et `ruo_test` importent `ruo.*` : lancer leurs tests à
  chaque phase.
- Pas de fichier > 100 lignes créé pendant la migration, même temporaire.

## Phases

1. **Phase 0 : caractérisation.**
   Tests de snapshot de l’API publique et des imports historiques. Vérifier
   `pytest`, `mypy`, `ruff` avant tout déplacement.
2. **Phase 1 : feuilles indépendantes.**
   `source/`, `media/`, `focus/`, `platform/host.py`, `navigation/`, `utils/`.
   Aucun couplage avec le moteur de rendu.
3. **Phase 2 : styling.**
   `style.py` d’abord, puis `css.py` découpé par responsabilité (selectors,
   media, document, cascade). Tests CSS exécutés à chaque extraction.
4. **Phase 3 : layout.**
   `geometry`, `box`, `length`, `track`, puis moteurs flex/grid/block. Un
   renderer de test par phase.
5. **Phase 4 : runtime.**
   `hooks/` extrait d’abord, puis `core/` (instances, reconcile, render,
   schedule, suspense, error boundary). `runtime.py` reste un shim.
6. **Phase 5 : composants.**
   `controls`, `forms`, `dialog`, `svg`, puis `media` et `navigation` consolidés.
7. **Phase 6 : devtools et façade.**
   `cli`, `create`, `start`, `registry` ; `__init__.py` réduit aux réexports.
8. **Phase 7 : suppression des shims.**
   Après une version de compatibilité, retirer les anciens modules et mettre à
   jour la documentation et les imports.
