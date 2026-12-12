# ELUI Gallery

Galerie complète des composants ELUI et de leurs variantes, rendue avec Ruo et le backend Skia.

## Lancer

Depuis la racine du dépôt Ruo :

```bash
uv run python examples/elui_gallery/main.py
```

Une fenêtre de 1100 × 800 s'ouvre et se recharge quand `gallery.py` change.

## Ajouter d'autres composants

La galerie est un projet Ruo comme un autre : les composants sont copiés dans
`component/ui/` par le registre.

```bash
cd examples/elui_gallery
uv run ruo add elui/dialog elui/table
uv run ruo update
uv run ruo remove elui/dialog
```

`elui/icon` n'est pas installé ici (2 725 icônes, ~830 fichiers) ; la section
Icons de la galerie montre un exemple dessiné avec les primitives SVG de Ruo.
Pour ajouter le jeu complet dans un vrai projet :

```bash
ruo add elui/icon
```
