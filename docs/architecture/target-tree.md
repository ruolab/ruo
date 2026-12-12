# Arborescence cible (1/2) : noyau, hooks, styles

`[…]` = sous-paquet. `#` = intention du fichier. Aucun fichier ne dépasse 100
lignes. Suite : [`target-tree-ui.md`](./target-tree-ui.md).

```text
ruo/
├── __init__.py                  # façade publique uniquement
├── py.typed
├── utils/                       # helpers purs, sans état
│   ├── __init__.py
│   ├── url.py                   # schéma, parsing d’href, data/blob
│   ├── text.py                  # découpage, casing, échappement
│   └── numbers.py               # longueurs, ratio, arrondis
├── platform/                    # frontière hôte
│   ├── __init__.py
│   └── host.py                  # HostConfig
├── core/                        # modèle et moteur de rendu
│   ├── __init__.py
│   ├── element.py               # Element, Component, HostComponent, el
│   ├── children.py              # normalizeChildren
│   ├── instances.py             # ComponentInstance, HostInstance, TextInstance
│   ├── reconcile.py             # diff + mount/unmount
│   ├── render.py                # exécution des composants
│   ├── schedule.py              # Root, files d’attente, invalidation
│   ├── suspense.py              # frontières Suspense
│   ├── error_boundary.py        # capture et reset
│   ├── layout_pass.py           # layout incrémental du Root
│   ├── styles.py                # héritage et fusion de style
│   └── pseudo.py                # pseudo-éléments et pseudo-événements
├── hooks/                       # état consommé par les composants
│   ├── __init__.py              # façade des hooks
│   ├── state.py                 # useState
│   ├── effect.py                # useEffect
│   ├── memo.py                  # useMemo, useCallback
│   ├── ref.py                   # Ref, useRef
│   ├── context.py               # Context, createContext, useContext
│   ├── signal.py                # Signal, createSignal, useSignal
│   ├── store.py                 # Store, createStore, useStore
│   └── reduced_motion.py        # useReducedMotion
├── styling/                     # style déclaratif
│   ├── __init__.py
│   ├── values.py                # Percent, AUTO, MIN/MAX/FIT_CONTENT
│   ├── style.py                 # Style et champs typés
│   ├── merge.py                 # mergeStyles, replaceStyle
│   ├── theme.py                 # Theme, DEFAULT_THEME
│   ├── sheet.py                 # StyleSheet, defineStyles
│   └── css/
│       ├── __init__.py
│       ├── properties.py        # champs, alias, shorthands
│       ├── declarations.py      # parsing des déclarations
│       ├── selector/
│       │   ├── model.py         # Selector, AttributeSelector, PseudoClass
│       │   ├── parser.py        # parsing des listes et composés
│       │   ├── match.py         # matching contre MatchNode
│       │   └── specificity.py   # spécificité et tri
│       ├── media/
│       │   ├── environment.py   # Environment
│       │   ├── condition.py     # Condition, _test, _combine
│       │   ├── query.py         # parseMediaQuery
│       │   └── container.py     # ContainerQuery
│       ├── document/
│       │   ├── rule.py          # CSSRule, Keyframe(s), CSSDocument
│       │   ├── at_rules.py      # @font-face, @page, @property, @layer…
│       │   ├── parser.py        # parseCssFull, _ParseState
│       │   └── imports.py       # @import borné
│       ├── cascade/
│       │   ├── index.py         # _RuleIndex
│       │   ├── cache.py         # caches de styles
│       │   └── resolve.py       # resolveStyleSheet
│       └── content.py           # pseudoContent
```
