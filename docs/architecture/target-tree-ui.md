# Arborescence cible (2/2) : layout, UI, navigation, outils

`[…]` = sous-paquet. `#` = intention du fichier. Aucun fichier ne dépasse 100
lignes. Suite de [`target-tree.md`](./target-tree.md).

```text
ruo/
├── layout/                      # mesure et positionnement
│   ├── __init__.py
│   ├── geometry.py              # Size, Frame, Constraints
│   ├── box.py                   # Box
│   ├── length.py                # unités, calc, parsing
│   ├── track.py                 # pistes grid
│   ├── engine.py                # orchestration
│   ├── flex.py                  # flex
│   ├── grid.py                  # grid
│   ├── block.py                 # block
│   └── positioning.py           # absolu, sticky, z-index
├── motion/                      # animations déclaratives
│   ├── __init__.py
│   ├── types.py                 # specs et transitions
│   ├── parse.py                 # props → animation
│   ├── interpolate.py           # easing, keyframes, matrices
│   ├── keyframes.py             # @keyframes
│   └── components.py            # m, motion, motionComponent
├── media/                       # images, vidéo, audio, embed
│   ├── __init__.py
│   ├── kind.py                  # mediaKind
│   ├── registry.py              # plugins de rendu
│   ├── ruoview.py               # protocole ruo://
│   └── component.py             # Media
├── source/                      # chargement borné des sources
│   ├── __init__.py
│   ├── limits.py                # MAX_SOURCE_BYTES, timeout
│   ├── schemes.py               # détection de schéma
│   ├── readers.py               # data/file/http/blob locaux
│   └── blob.py                  # create/releaseBlobUrl
├── navigation/                  # navigation interne
│   ├── __init__.py
│   ├── context.py               # RouterContext, RouterLike
│   ├── href.py                  # objet href → URL
│   ├── event.py                 # NavigationEvent
│   └── link.py                  # Link, useRouter
├── focus/
│   ├── __init__.py
│   └── scope.py                 # FocusScope
├── canvas/                      # dessin vectoriel et scène
│   ├── __init__.py
│   ├── commands.py              # commandes canvas
│   ├── svg.py                   # rendu SVG
│   ├── scene.py                 # scène 3D minimale
│   └── project.py               # projection
├── components/                  # composants fournis
│   ├── __init__.py
│   ├── host.py                  # View, Text, Input, Input, Image, Button
│   ├── forms.py                 # Form, FormState, Label
│   ├── dialog.py                # Dialog, Sheet
│   ├── controls/
│   │   ├── checkbox.py
│   │   ├── radio.py
│   │   └── switch.py
│   └── svg/
│       ├── primitives.py        # Svg, Path, Circle, Rect…
│       ├── icons.py             # chargement d’icônes
│       └── render.py            # nœuds → markup
├── devtools/                    # CLI et scaffolding
│   ├── __init__.py
│   ├── cli.py                   # `ruo`
│   ├── create.py                # `ruo new` / `ruo init`
│   ├── start.py                 # `ruo start`
│   └── registry.py              # `ruo add/remove/docs`
└── registry_templates/          # templates shadcn-style (non-Python)
```
