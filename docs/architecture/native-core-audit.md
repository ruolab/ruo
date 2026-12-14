# Audit du cœur natif (Rust)

Mesures du 2026-12-14, branche `feat/native-runtime`.

## Définition de « 100 % natif »

Les composants, les hooks et les gestionnaires d'événements écrits par
l'utilisateur restent du Python. « 100 % natif » veut dire que tout le code
du framework entre l'appel des composants et les frames produites tourne en
Rust (`packages/ruo-native`), sans aucun repli Python dans le layout, le
style ou la réconciliation.

Le plancher incompressible est la description d'UI en Python : environ 24 ms
pour 1000 lignes.

## Point de départ

Mesure faite avec `scripts/bench_runtime.py 1000 10`, sans profileur :

| Mesure | Valeur |
| --- | --- |
| Montage, 1000 lignes | 271 ms |
| Mise à jour, 1000 lignes | 151 ms |
| Pic RSS | 133 MiB |
| Référence 100 % Rust (`examples/reference.rs`, Taffy 0.9) | ~4 ms par mise à jour |

Répartition du temps propre (`tottime`), agrégée par fichier, mesurée sous
cProfile sur 5 mises à jour. Le surcoût du profileur gonfle les chiffres
absolus, pas les proportions.

| Module | Statut natif | Part du temps |
| --- | --- | --- |
| `ruo/runtime.py` (réconciliation, hooks, nœuds hôtes) | absent | 37 % |
| builtins appelés par le runtime (`isinstance`, `dict`, `any`…) | absent | 34 % |
| `ruo/css.py` (sélecteurs, cascade, clés de cache) | absent | 10 % |
| `ruo/style.py` (`_styleEq`, `_cachedHash`, `_styleInit`) | absent | 10 % |
| `ruo/element.py` | absent | 3 % |
| `ruo_native` (layout) | **couvert** | 3 % |
| `ruo/events.py` | absent | < 1 % |

Le layout natif ne pèse plus que 3 %. Il reste donc **97 % du temps en
Python**.

## Couverture du layout natif

Le port couvre le sous-ensemble flex : `display` flex ou none,
`position` static ou relative, `flexWrap: nowrap`, `writingMode`
horizontal. Tout le reste renvoie `None` et le moteur Python prend le relais.
`ruo_native.fallback_reasons()` compte maintenant les replis par cause.

Replis mesurés sur la suite pytest (1893 tests ; 593 appels natifs,
155 replis, soit 21 %) :

| Cause | Replis | Lot |
| --- | --- | --- |
| `bottom`, `left` (+ `top`, `right`) : boîtes positionnées | 82 | L1 |
| `other` (frame, contraintes ou valeur illisible) | 16 | L1 (à instrumenter) |
| `length:other-unit` (`%` en chaîne, `pt`, `ch`, `ex`…) | 15 | L1 |
| `display:block` | 14 | L1 |
| `gridTemplateColumns`, `gridAutoFlow` | 9 | L1 |
| `length:css-math` (`calc()`, `min()`, `clamp()`) | 6 | L1 |
| `flexWrap` | 3 | L1 |
| `length:container-unit`, `alignContent`, `direction`, `writingMode` | 2 chacun | L1 |
| `columnCount`, `columnWidth` (multicolonne) | 1 chacun | L1 |

Le bench passe à 100 % en natif (0 repli) : c'est la réconciliation et le
style qui dominent, pas le layout.

## Lots

1. **L1, layout complet.** On ajoute un champ à la fois, dans l'ordre des
   replis : positionnement absolute/fixed/sticky, unités et `calc()`,
   `display: block`, grid, `flexWrap` et `alignContent`, puis l'écriture
   verticale et le multicolonne. Chaque champ arrive avec un test
   différentiel qui compare le natif à `RUO_LAYOUT=python` sur les mêmes
   arbres. Le lot est terminé quand `fallback_reasons()` reste vide sur
   toute la suite.
2. **L2, style.** On porte l'égalité et le hash de `Style`, le parsing des
   valeurs, puis la cascade CSS : correspondance des sélecteurs et clés de
   cache (`_matchNodeKey`, `_cachedKey`, `selectorTraits`).
3. **L3, réconciliation.** On porte `_reconcileChildren`,
   `_matchNodeForElement` et `_reconcile`.

## Risque principal : le coût de la frontière PyO3

Le layout natif a montré qu'à 29,8 ms, l'essentiel du temps partait dans la
colle PyO3 : la lecture des objets Python, nœud par nœud. Un réconciliateur
qui franchit la frontière à chaque composant peut finir **plus lent** que le
Python actuel. Pour L2 et L3, deux conditions s'imposent :

- un passage de données par lots, avec clés, types et styles en tableaux
  plats, et des styles internés côté Rust et désignés par un identifiant ;
- un prototype mesuré avec le bench, avant tout engagement. Le lot est
  abandonné s'il ne bat pas le Python.

## Vérification de chaque lot

- Reconstruire avec `maturin develop --release` et vérifier la date du `.so`
  chargé.
- Lancer `cargo clippy` et `cargo test`.
- Lancer `mypy --strict` en testant son code de sortie.
- Lancer pytest deux fois : avec le moteur natif, puis avec
  `RUO_LAYOUT=python`.
- Lancer le bench avant et après.
