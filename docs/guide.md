# Guide de l'API actuelle

Ce document décrit l'API telle qu'elle est implémentée aujourd'hui (les
documents d'architecture décrivent les cibles).

## Composants

Un composant est une fonction ordinaire qui retourne un `Element` : aucun
décorateur n'est requis.

```python
from ruo import Element, Text, View

def Card(title: str) -> Element:
    return <View><Text>{title}</Text></View>
```

  mais n'est plus nécessaire.
- En JSX, `<Card title="x" />` compile en `el(Card, title="x")` : l'appel est
  différé, donc les hooks (`useState`, `useEffect`…) fonctionnent.
- En Python pur, `el(Card, ...)` (depuis `ruo.element`) diffère l'appel ;
  `Card(...)` l'exécute immédiatement (pas de hooks dans ce cas).
- `ruo_router` choisit le composant d'un fichier de route : `@screen` /
  `@layout`, ou l'unique callable public du module.

## Hooks

Tous s'importent depuis `ruo` : `useState`, `useEffect`, `useSignal`,
`useStore`, `useRouter`, `useSpring`, `useMotionValue`, `useTransform`,
`useReducedMotion`, `useRef`… `useRouter()` vient du contexte du `RouterView`.

## Comportements par défaut

- Le texte hérite de la typographie, du curseur et de `color` de son parent.
  Sans `color`, il choisit une couleur lisible selon le fond peint par les
  ancêtres (fond clair → texte sombre).
- `overflow` : `auto` par défaut sur le nœud racine synthétique ; une `View`
  ne scrolle que si elle déclare `overflow: auto|scroll`. `hidden` ne peint
  aucune scrollbar et bloque le scroll.
- `border-align` / `stroke-align` : `inset` (défaut CSS), `center` ou
  `outset` - pour des bordures façon stroke Figma. Les bordures sont snappées
  à la grille de pixels.
- Rayons par coin : `borderTopLeftRadius`… et les raccourcis
  `borderTopRadius`, `borderBottomRadius`, `borderLeftRadius`,
  `borderRightRadius` (une ou deux valeurs), en CSS comme en Python.
- `color-scheme` est supporté (style + CSS) et pilote aussi le thème de la
  barre de titre, qui garde un contraste lisible.

## Async et streaming

```python
async def Profile(userId: str) -> Element:
    data = await fetchProfile(userId)
    return Text(children=[data.name])

Profile(userId="1", fallback=Skeleton())
```

- Le `fallback` (élément ou callable) est affiché au premier rendu en attente.
- La résolution se fait hors thread UI et revient par `Root.post`
  (`GLib.idle_add` dans le chemin GSK).
- `Suspense(fallback=..., children=...)` regroupe plusieurs enfants async sous
  un seul fallback ; `ErrorBoundary(fallback=...)` capture les erreurs de
  rendu.

## Application

```
ruo new <dossier>    # crée une app
ruo init [--force]   # initialise Ruo dans le dossier courant
ruo start            # lance l'app et recharge à chaque changement
ruo add / remove / docs
```

`ruoconfig.py` à la racine du projet configure le démarrage :

```python
title = "My app"
size = (1280, 800)
backend = "gsk"        # "gsk" (fenêtre GTK), "toga" ou "headless"
styles = myStyleSheet  # StyleSheet ou callable
icon = "assets/icon-desktop.svg"
decorated = True
```

En développement, `ruo start` affiche un menu de commandes :

```
› Press r │ reload
› Press s │ select element
› Press d │ devtools
› Press h │ show all commands
› Press q │ quit
```

`F12` ouvre l'inspecteur dans la fenêtre ; une erreur de rendu affiche la carte
d'erreur au lieu de planter. `run()` accepte aussi `initial=` (vue légère
affichée avant l'hydratation), `decorated=False` et `titlebar=` pour une barre
de titre personnalisée.
