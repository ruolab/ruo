# Architecture de `packages/ruo/src/**/*.py`

## Périmètre

`packages/ruo` est le projet, `src/` sa racine de sources et `src/ruo/` le paquet
importable (`import ruo`). `src` n’est donc pas dans `ruo` : c’est `ruo` qui est
dans `src`. Le périmètre est `packages/ruo/src/**/*.py`, identique aujourd’hui à
`packages/ruo/src/ruo/**/*.py`.

## Objectif

Organiser `ruo` en sous-paquets d’intention, avec des fichiers courts et des
responsabilités nettes, sans casser l’API publique (`from ruo import ...`).

Cette documentation est un plan. Aucun module actuel n’est déplacé tant que la
phase 0 de [`migration.md`](./migration.md) n’est pas posée.

## Règles

- **Un fichier = une intention.** Le nom décrit la responsabilité, pas le hasard
  de l’historique.
- **100 lignes maximum par fichier.** Au-delà, extraire une unité cohérente ;
  jamais couper au milieu d’une logique.
- **Une fonction = un traitement.** Une fonction parse, teste, applique ou
  assemble ; pas les quatre à la fois.
- **Une classe = une intention.** Un modèle (données), un moteur (algorithme),
  ou un adaptateur (frontière externe). Pas de classe fourre-tout.
- **Un dossier = un groupe d’intentions**, pas un niveau technique vide.
- **`__init__.py` = façade.** Imports et `__all__` seulement ; aucune logique.
- **Pas de dépendance circulaire.** Un sous-paquet n’importe pas les internals
  d’un sous-paquet situé au-dessus de lui.
- **`utils/` n’est pas une poubelle.** Uniquement des helpers purs, sans état,
  sans dépendance interne, regroupés par intention (`url`, `text`, `numbers`).
- **Pas de raccourci de rendu dans le cœur.** Les composants déclarent ; les
  backends peignent.

## Sens des dépendances

```text
utils  platform  styling
   \       |        /
          core
         /    \
      hooks   motion
         |
  components  navigation  media  source  focus  canvas
         \       |        |       |      |       /
                    devtools
```

Règle pratique :

- `utils`, `platform` : aucune dépendance interne.
- `styling` : peut utiliser `utils`.
- `core` : peut utiliser `platform`, `styling`, `utils`.
- `hooks` : peut utiliser `core`.
- `components`, `navigation`, `media`, `source`, `focus`, `canvas`, `motion` :
  peuvent utiliser `hooks`, `core`, `styling`.
- `devtools` : peut tout utiliser ; jamais l’inverse.
- Aucun sous-paquet ne dépend de `devtools`.

## Nommage

- Modules : `snake_case`, en anglais, par responsabilité (`reconcile.py`,
  `selector_parser.py`).
- Classes : `PascalCase`, une intention (`ComponentInstance`, `MediaRegistry`).
- Fonctions : verbe + objet (`resolveStyleSheet`, `parseMediaQuery`).
- Tests : miroir du chemin source sous `packages/ruo/tests/`.

## Budget d’un module

```text
≤ 100 lignes  : obligatoire
≤ 60 lignes   : cible pour un module de logique
≤ 1 classe    : modèles simples
≤ 1 moteur    : par module d’algorithme
```

Un module qui importe plus de cinq modules internes est un signal de
responsabilité trop large.

## Structure

- Arborescence cible : [`target-tree.md`](./target-tree.md) et
  [`target-tree-ui.md`](./target-tree-ui.md)
- Correspondance avec les fichiers actuels : [`migration.md`](./migration.md)
