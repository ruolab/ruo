# Événements JS dans Ruo : cablage pointer/mouse/contextmenu/wheel

Portée : plan d'implémentation, aucune modification de fichier. Toutes les références
`fichier:lignes` renvoient à l'état du dépôt sur disque au 2026-12-13, y compris les
changements non commités (`git status`).

## 1. runtime.py : flux des props, onPress/onHover/onKey, point d'accroche du dispatch

### Takeaway
Aucun dispatch central n'existe dans le runtime : `_hostProps` recopie tel quel tout
prop d'élément (donc déjà `onPointerDown`, `onMouseDown`, etc.) et chaque backend
appelle directement les handlers stockés dans les props. `onPress` et `onHover` sont
les seuls événements traités par le framework (wrappers pseudo-classes) ; `onKey`
n'existe pas comme prop. Le point d'accroche naturel est un registre de listeners sur
`Root` alimenté par `_mountHost`/`_reconcile` et consommé par `Root.dispatch`.

### Cited Findings
- `Root.__init__` ne tient aucun registre d'événements (host, container, styles, size,
  scroll, timers) : `packages/ruo/src/ruo/runtime.py:1291-1342`.
- `_hostProps` copie **tous** les props de l'élément sauf `key` : `runtime.py:2516`
  (`props = {name: value for name, value in element.props.items() if name != "key"}`).
  Aucun filtrage des handlers, aucun renommage : `onPointerDown` arrive tel quel au
  backend. La fonction complète couvre `runtime.py:2508-2676`.
- `_injectPseudoEvents` est le seul traitement d'événements du runtime :
  `onHover` pour `:hover` (`runtime.py:2202-2215`), `onFocus` pour
  `:focus`/`:focus-visible`/`:focus-within` (`runtime.py:2217-2230`), `onPress` pour
  `:active` (`runtime.py:2232-2246`). Les états sont stockés dans
  `_pseudoStates` (`runtime.py:403`) et relus par `_withBackendPseudo`
  (`runtime.py:2184-2188`).
- Montage : `_mountHost` crée le nœud via `root.host.createInstance(kind, props)`
  (`runtime.py:2892`), l'attache (`:2893`), injecte les pseudo-événements (`:2894`)
  puis `root.host.updateInstance(node, interactive, previousProps)` (`:2899`).
  `HostInstance.props = interactive` (`:2900`) sert de `previous` au prochain diff.
- Mise à jour : dans `_reconcile`, branche host `runtime.py:2828-2865`,
  `_hostProps` (`:2834-2841`), `_injectPseudoEvents` (`:2842-2844`),
  `root.host.updateInstance(instance.node, props, instance.props)` (`:2847`).
- Démontage : `_unmount` (`runtime.py:2726-2785`), suppression effective du nœud à
  `:2783` (`_removeChildSafe`), avec un retour anticipé pour les animations de sortie
  (`:2755-2779`).
- `onKey` n'est **pas** une prop consommée : aucune occurrence de
  `props.get("onKey")` dans le dépôt. Les fonctions nommées `onKey` sont des
  callbacks GTK internes à `packages/ruo-skia/src/ruo_skia/gsk.py:2685-2814` et
  `packages/ruo-skia/src/ruo_skia/__init__.py:8427+` (focus, activation Entrée/Espace,
  édition de texte). Le web ne transmet aucune touche.
- Géométrie : les frames de layout sont poussées au backend par
  `self.host.setFrame(node, box.frame)` dans `_applyLayout`
  (`runtime.py:1629-1630`) ; c'est la seule source de coordonnées côté runtime.
- API existante la plus proche d'un point d'accroche : `Root.setScroll` /
  `Root.subscribeScroll` (`runtime.py:1431-1448`), `Root.scheduleUpdate`
  (`runtime.py:1506-1517`).
- Le modèle DOM existe déjà mais n'est branché nulle part :
  `dispatch(event, path, listeners)` dans `packages/ruo/src/ruo/events.py:194-218`,
  types `PointerEvent` (`:71-82`), `MouseEvent` (`:84-89`), `WheelEvent` (`:91-96`),
  `Listeners = dict[str, dict[str, Handler]]` avec clés `"capture:<type>"`
  (`:37-39`). Seul `packages/ruo/tests/test_events.py` l'importe ; `ruo/__init__.py`
  ne l'exporte pas. Historique : ajouté par `3f9232a` puis `d41a065`
  (« feat(events): cover the remaining JS event families »).

### Matrice des props proposée
| Prop | Type DOM | Variante capture |
|---|---|---|
| `onPointerDown` | `pointerdown` | `onPointerDownCapture` |
| `onPointerMove` | `pointermove` | `onPointerMoveCapture` |
| `onPointerUp` | `pointerup` | `onPointerUpCapture` |
| `onPointerCancel` | `pointercancel` | `onPointerCancelCapture` |
| `onMouseDown` | `mousedown` | `onMouseDownCapture` |
| `onMouseUp` | `mouseup` | `onMouseUpCapture` |
| `onMouseMove` | `mousemove` | `onMouseMoveCapture` |
| `onDblClick` | `dblclick` | `onDblClickCapture` |
| `onContextMenu` | `contextmenu` | `onContextMenuCapture` |
| `onWheel` | `wheel` | `onWheelCapture` |

Les handlers reçoivent un objet `Event` (au lieu de zéro argument pour `onPress` et
d'un booléen pour `onHover`, qui restent inchangés) avec `.x`/`.y` **locaux à la
cible**, `.button`, `.buttons`, `.deltaX/Y`, `.preventDefault()`,
`.stopPropagation()`.

### Plan d'implémentation (runtime.py)
1. `Root.__init__` (autour de `runtime.py:1334-1342`) : ajouter
   `self._listeners: Listeners = {}` (import de `Listeners`/`dispatch` depuis
   `ruo.events`) et éventuellement `self._capture: PointerCapture | None = None`.
2. Nouvelle méthode `Root.dispatch(self, event: Event, path: list[str]) -> DispatchResult`
   juste après `subscribeScroll` (`runtime.py:1448`) :
   `return dispatch(event, path, self._listeners)`.
3. Nouvelle méthode `Root.syncListeners(self, node: Any, props: Mapping[str, Any])`
   (ou fonction module `_syncListeners(root, node, props)`) : construit
   `{eventType: handler}` depuis `EVENT_PROPS` (voir `events.py`) et stocke sous
   `str(id(node))` ; supprime l'entrée si plus aucun listener. Clé indépendante du
   backend (`WebNode`, `_Node`, `Node` headless partagent `id(obj)`), le backend
   convertit ses ids sérialisés en `str(id(node))`.
4. Appels : dans `_mountHost` après `interactive = _injectPseudoEvents(...)`
   (`runtime.py:2894`) ; dans `_reconcile` après `runtime.py:2844` ; nettoyage dans
   `_unmount` juste avant `_removeChildSafe` (`runtime.py:2783`).
5. `_injectPseudoEvents` (`runtime.py:2191-2247`) : pour `:active`, wrapper aussi
   `onPointerDown` (ajoute `active`), `onPointerUp`/`onPointerCancel` (retire
   `active`), en composant avec le wrapper `onPress` existant (`:2232-2246`) sans
   perdre le handler d'origine.
6. Optionnel : exporter `ruo.events` dans `packages/ruo/src/ruo/__init__.py` pour les
   type hints utilisateur (`_exportOptional("ruo.events", ...)`).

### Inferences
- Comme `_hostProps` ne filtre rien, aucune modification n'est nécessaire pour que
  les nouvelles props atteignent les backends : le travail est dans le dispatch et
  les backends.
- Centraliser les listeners dans `Root` évite de dupliquer la sémantique
  capture/target/bubble dans les trois backends et rend `HeadlessBackend` testable
  sans DOM.

### Gaps
- Aucune convention existante pour l'objet reçu par un handler (aucun handler
  n'en reçoit aujourd'hui) : la forme exacte (`Event` mutable partagé pendant la
  propagation, comme le DOM) reste à valider avec l'auteur du framework.
- `onKey` n'étant pas câblé, savoir s'il faut le traiter dans le même chantier
  (depuis `KeyboardEvent` déjà défini dans `events.py:99-106`) n'est pas tranché.

## 2. ruo-web : sérialisation, sendEvent, SSE et listeners JS

### Takeaway
Le navigateur ne reçoit qu'un booléen `press` par nœud et ne renvoie que
`{id, type, value}` : aucune coordonnée, aucun chemin, aucun événement pointer. Les
listeners sont un simple `click` délégué sur `<body>` plus `input` sur les champs.
Les nouveaux événements demandent d'étendre la sérialisation, `sendEvent`, le
payload, `WebApp.handleEvent`, et d'ajouter des listeners délégués (avec capture
implicite côté JS).

### Cited Findings
- `WebNode` porte `id` (compteur global), `parent` et `frame` :
  `packages/ruo-web/src/ruo_web/__init__.py:31-40`. `WebBackend._byId` indexe
  nœuds et textes (`:164-171`).
- `_serializeNode` (`ruo_web/__init__.py:107-149`) : `pressable` = `onPress`
  callable (`:111`), `data["press"] = True` (`:134-135`), `role` (`:136-138`),
  `value`/`placeholder`/`change` pour les inputs (`:139-143`), `src`/`href`
  (`:144-146`), `frame` sérialisée en `[x, y, w, h]` (`:147-148`). Aucun autre
  handler n'est sérialisé.
- `WebBackend.press` (`:223-232`) et `change` (`:234-242`) appellent directement
  `node.props[...]` et renvoient `True` si un handler a tourné.
- `WebApp.handleEvent` (`packages/ruo-web/src/ruo_web/server.py:181-194`) ne gère
  que `"press"` (`:187-188`) et `"change"` (`:189-190`), puis re-render + publish
  (`:191-194`).
- JS client (`server.py:229-343`) :
  - `sendEvent(id, type, value)` : POST `/event` JSON `{id, type, value}`
    (`:234-240`), pas de coordonnées ni de chemin.
  - `renderNode` (`:242-282`) : flags `data-ruo-press`/`data-ruo-id` (`:268-272`),
    listener `input` par champ (`:273-279`), remplacement complet des enfants.
  - Délégation `click` unique sur `<body>` (`:284-289`), `applyToBody`
    (`:291-300`), `renderTree` qui fait `document.body.replaceChildren()` à chaque
    message SSE (`:302-315`).
  - `EventSource("/events")` + `renderTree(JSON.parse(...))` (`:332-342`).
  - CSS `[data-ruo-press] { cursor: pointer; }` (`:206`).
- Serveur : SSE `GET /events` (`server.py:412-428`), POST `/event` et
  `/resize` (`:461-488`), `serve()` (`:493-531`).

### Plan d'implémentation (web)
1. `ruo_web/__init__.py`
   - `_serializeNode` (`:107-149`) : calculer la liste des types DOM écoutés depuis
     les props (`pointerdown`, `pointermove`, `pointerup`, `pointercancel`,
     `wheel`, `contextmenu`, `dblclick`) et émettre `data["events"] = [...]`
     (garder `data["press"]` pour compatibilité). Les événements mouse sont
     synthétisés côté serveur, donc pas de flag `mousedown` séparé.
   - Nouvelle méthode `WebBackend.eventFromPayload(payload) -> tuple[Event, list[str]] | None]` :
     construit `PointerEvent`/`MouseEvent`/`WheelEvent` depuis `x, y, button,
     buttons, pointerId, pointerType, modifiers, detail, deltaX, deltaY`, résout
     `id` et `path` (ids entiers sérialisés) via `_byId`, puis convertit chaque
     nœud en `str(id(WebNode))` (format attendu par `Listeners`).
   - `WebApp.handleEvent` (`server.py:181-194`) : dispatcher via
     `self.root.dispatch(event, path)` ; synthétiser `mousedown` après
     `pointerdown`, `mouseup` après `pointerup`, `mousemove` après `pointermove`,
     `dblclick` si `detail == 2`, `contextmenu` sur bouton secondaire ; ne
     re-render/publier que si l'arbre change (comparer `serialize`) ou pour les
     événements discrets (down/up/dblclick/contextmenu), jamais pour chaque
     `pointermove`/`wheel`.
2. JS dans `server.py:229-343`
   - Étendre `sendEvent(id, type, extra)` en `{id, type, path, ...extra}`.
   - Remplacer/compléter la délégation `click` par des listeners délégués sur
     `<body>` pour `pointerdown`, `pointermove`, `pointerup`, `pointercancel`,
     `wheel`, `contextmenu`, `dblclick`. `wheel` et `contextmenu` en
     `{passive: false}`.
   - Trouver la cible : `event.target.closest("[data-ruo-id]")` puis remonter les
     ancêtres pour construire `path` (cible d'abord, racine ensuite).
   - Coordonnées locales : `x = event.clientX - rect.left`,
     `y = event.clientY - rect.top` avec `rect = el.getBoundingClientRect()`.
   - Capture implicite : `Map pointerId -> {id, rect}` au `pointerdown` ; les
     `pointermove`/`pointerup`/`pointercancel` suivants sont envoyés à cette cible
     (résolue par `data-ruo-id`, rect mémorisé si l'élément a été remplacé) ;
     suppression à `pointerup`/`pointercancel`. `setPointerCapture` est utilisable
     en complément mais devient invalide dès que `renderTree` remplace le DOM.
   - `contextmenu` : `event.preventDefault()` uniquement si la cible écoute ;
     `wheel` : `preventDefault()` si la cible écoute (le handler Python ne peut pas
     décider à temps), sinon laisser défiler.
3. Tests `packages/ruo-web/tests/test_web.py` : sérialisation des flags, POST
   `/event` pointer avec chemin et coordonnées locales, bubbling vers un parent,
   wheel delta, contextmenu, absence de re-render sur move non traité.

### Inferences
- Le protocole HTTP existant suffit : le chemin et les coordonnées tiennent dans le
  même JSON POST ; la SSE reste un flux d'arbres, inchangé.
- `renderTree` (`server.py:302-315`) est le principal obstacle à une capture
  durable : la capture doit être tenue par id, pas par référence DOM.

### Gaps
- `preventDefault` pour `wheel`/`contextmenu` ne peut pas dépendre du handler
  serveur (aller-retour asynchrone) : politique à trancher (toujours bloquer si
  handler, ou prop `passive`).
- Performances d'un POST par `pointermove` non mesurées ; un throttling
  `requestAnimationFrame` est probablement nécessaire.

## 3. ruo-skia/gsk.py : gestes GTK existants et ajouts pointer

### Takeaway
`gsk.py` possède déjà les contrôleurs nécessaires mais les utilise pour
press/hover/focus/scroll/selection, pas pour des événements pointer nommés :
`Gtk.GestureClick` (pressed/released), `Gtk.GestureDrag` (sélection et props
`onDrag*`), `Gtk.EventControllerMotion` (hover), `Gtk.EventControllerKey`,
`Gtk.EventControllerScroll` (scroll conteneurs/racine). Il manque la capture
implicite, le routage move/up vers la cible capturée, le bouton secondaire et
`onWheel` sur les nœuds.

### Cited Findings
- `state` : `hovered`, `pointer`, `dragging`, `dragAnchor`, `dragStart`, etc.
  (`packages/ruo-skia/src/ruo_skia/gsk.py:2092-2110`).
- `onClick(gesture, pressCount, x, y)` (`gsk.py:2607-2683`) : hit-test
  `_hit(node, x + scrollX, y + scrollY)` (`:2611`), focus (`:2612-2615`), caret
  input (`:2616-2630`), sélection texte avec `pressCount == 2` pour le mot
  (`:2631-2661`), boucle `onPress` du plus profond au plus haut (`:2662-2670`),
  lien (`:2671-2682`), `view._ruoPressedNode` pour `:active`
  (`:2665-2669`, styles `:541-542`).
- `onMotion` (`gsk.py:2816-2874`) : mémorise `state["pointer"]` (`:2820`), gère le
  drag de sélection (`:2822-2840`), calcule la cible hover/cursor
  (`:2841-2864`), appelle `onHover(False)`/`onHover(True)` (`:2865-2874`).
- Contrôleurs : `Gtk.GestureClick` pressed/released (`gsk.py:2876-2879`),
  `Gtk.GestureDrag` drag-begin/update/end (`:2881-2937`),
  `Gtk.EventControllerKey` (`:2938-2940`), `Gtk.EventControllerMotion`
  (`:2941-2943`), `Gtk.EventControllerScroll` + `onScroll` (`:2945-3002`).
- `onScroll` (`:2945-2998`) : hit-test (`:2957`), scroll des conteneurs
  `overflow: auto|scroll` (`:2958-2973`), sinon racine (`:2974-2997`), retourne
  toujours `True` (`:2998`).
- `_hit` est importé depuis `ruo_skia` (`gsk.py:28`) et défini dans
  `packages/ruo-skia/src/ruo_skia/__init__.py:7981-8079`.
- Deux fronts GTK coexistent : `gsk.py` et `ruo_skia/__init__.py:run()` (`:8099+`)
  avec sa propre boucle `onClick` (`:8379`), hover (`:8501-8524`) et contrôleurs
  (`:8662-8674`). Toute modification doit être répliquée ou factorisée.

### Plan d'implémentation (skia)
1. `_hit` / points locaux : dans `ruo_skia/__init__.py:7981-8079`, extraire
   `_hitPoints(node, x, y) -> list[tuple[_Node, float, float]]` qui enregistre au
   moment du hit `(item, pointX - shifted.x, pointY - shifted.y)` (le point a déjà
   subi les transforms inverses et les scrolls des ancêtres, `:7998-8011` et
   `:8062-8072`). Garder `_hit` comme wrapper `[n for n, _, _ in ...]` pour ne pas
   casser les appelants existants (`gsk.py:2513,2611,2843,2891,2957`).
2. `gsk.py` : importer `dispatch`, `PointerEvent`, `MouseEvent`, `WheelEvent`,
   `PointerCapture` depuis `ruo.events` ; ajouter à `state` (`:2092-2110`)
   `"capture": None`, `"buttons": 0`, `"pointerId": 0`.
3. `onClick` (`:2607-2683`) : lire `gesture.get_button()` et
   `gesture.get_current_event_state()` ; sur `pressed`, cible = premier hit avec
   listener, poser la capture, dispatcher `pointerdown` puis `mousedown`, émettre
   `dblclick` si `pressCount == 2`, `contextmenu` si bouton secondaire ; sur
   `released` (`:2878`), dispatcher `pointerup`/`mouseup` à la cible capturée puis
   libérer ; sur `stopped`/annulation, `pointercancel`. Conserver le comportement
   focus/sélection/`onPress` existant.
4. `onMotion` (`:2816-2874`) : si capture active, cible = capturée et coordonnées
   locales via `_localPoint(capture, x, y)` (ou offset mémorisé) ; sinon cible =
   hit sous le pointeur ; dispatcher `pointermove` puis `mousemove` avant/après la
   logique hover actuelle.
5. `onScroll` (`:2945-2998`) : avant le scroll, chercher le premier hit avec
   `onWheel`, construire `WheelEvent(delta_x=dx*step, delta_y=dy*step, x, y)`,
   dispatcher ; si `result.default_prevented`, retourner `True` sans faire défiler.
6. Gestes : vérifier le bouton par défaut de `Gtk.GestureClick` ; si primaire
   seulement, ajouter un second `GestureClick` avec `Gdk.BUTTON_SECONDARY`. Le
   `GestureDrag` existant (`:2883-2937`) peut servir de source de `pointermove`
   pendant un bouton enfoncé via `drag-update`, mais il est déjà réquisitionné par
   la sélection : prévoir un groupe de gestes ou un seuil avant de démarrer le drag.
7. Répliquer dans `ruo_skia/__init__.py:run()` (`:8379`, `:8501-8524`,
   `:8662-8674`) ou factoriser une fonction `_installPointerHandlers(view, state,
   dispatch)` partagée.

### Inferences
- Les informations nécessaires existent déjà dans les signaux GTK (`pressCount`,
  bouton, x/y, delta de scroll) : l'essentiel du travail est le routage et l'état de
  capture, pas l'accès aux entrées.
- `onDblClick` peut réutiliser `pressCount == 2` déjà exploité pour la sélection de
  mot, à condition de ne pas changer la sélection.

### Gaps
- Comportement exact de `Gtk.GestureClick` quand `GestureDrag` réclame la même
  séquence non testé ici (nécessite GTK et un display).
- Aucun test GTK automatisé des gestes dans `packages/ruo-skia/tests` (seuls le
  rendu et le backend Skia sont couverts).

## 4. ruo-test : simulation des pointer events dans les tests

### Takeaway
`HeadlessBackend` ne fait aucune hit-test ni dispatch : c'est un arbre en mémoire
et les tests existants appellent directement `node.props["onPress"]()` ou
`node.props["onHover"](True)`. Pour tester les pointer events, le minimum est
d'ajouter un lien parent aux `Node` et une méthode de dispatch qui réutilise
`ruo.events.dispatch` sur le chemin parent.

### Cited Findings
- `Node` : `kind`, `props`, `children`, `frame` (`packages/ruo-test/src/ruo_test/__init__.py:24-31`) ;
  pas de champ `parent`.
- `HeadlessBackend` : `createInstance` (`:42-43`), `updateInstance` (`:45-48`),
  `appendChild` (`:50-55`), `removeChild` (`:57-58`), `setFrame` (`:66-67`).
- Exemples de tests appelant les handlers directement :
  `packages/ruo/tests/test_controls.py:58` (`pressable(container).props["onPress"]()`),
  `packages/ruo/tests/test_css_extended_selectors.py:42`
  (`viewNode.props["onHover"](True)`).

### Plan d'implémentation (test)
1. Ajouter `parent: Node | None = None` à `Node` et le maintenir dans
   `appendChild`/`removeChild` (le champ n'entre pas dans `toDict`, `:80-88`).
2. Ajouter `HeadlessBackend.dispatch(self, node: Node, event: Event) -> DispatchResult` :
   construit `path = [str(id(n)) for n in reversed(chain(node))]` (cible d'abord),
   construit `Listeners` depuis `listenersFromProps(n.props)` pour chaque nœud du
   chemin, appelle `ruo.events.dispatch(event, path, listeners)`.
3. Ajouter un helper `HeadlessBackend.pointer(node, type, x=0, y=0, **fields)` qui
   fabrique `PointerEvent`/`MouseEvent`/`WheelEvent` et délègue à `dispatch`.
4. Pour la capture implicite, exposer `ruo.events.PointerCapture` (helper partagé)
   et l'utiliser dans les tests : down sur enfant, move hors de l'enfant doit
   toujours appeler le handler de l'enfant avec des coordonnées locales.
5. Les tests existants restent valides : les handlers `onPress`/`onHover` gardent
   leur signature actuelle.

### Inferences
- Comme `events.dispatch` est déjà testé isolément (`packages/ruo/tests/test_events.py`),
  le test headless peut se concentrer sur l'intégration runtime ↔ backend
  (enregistrement/nettoyage des listeners, capture, coordonnées).

### Gaps
- Aucune hit-test géométrique dans le headless : les tests devront fournir la cible
  explicitement (pas de simulation « clic à x,y » réaliste sans réimplémenter
  `_hit`).

## 5. Coordonnées disponibles et hit-testing aujourd'hui

### Takeaway
Les frames viennent du moteur de layout et sont poussées à chaque backend ; seul
Skia fait du hit-testing géométrique (paint order, transforms, clipping, scroll,
`pointer-events`). Le web s'appuie sur le DOM, le headless n'a rien. Aucun backend
ne calcule de coordonnées locales aujourd'hui.

### Cited Findings
- Layout → backend : `runtime.py:1629-1630` (`host.setFrame`).
- Web : `frame` sérialisée `[x, y, w, h]` (`ruo_web/__init__.py:147-148`) ;
  `WebBackend.setFrame` (`:204-205`) ; le navigateur hit-teste le DOM.
- Skia : `_Node.frame` (`ruo_skia/__init__.py:650-668`) ; `_hit`
  (`:7981-8079`) applique transforms inverses (`:7998-8011`), sticky
  (`:8012-8025`), clipping (`:8032-8061`), scrolls (`:8062-8072`),
  `pointer-events: none|box-none` (`:8040-8042`), tri z-index (`:8073-8076`).
- Headless : `Node.frame` via `setFrame` (`ruo_test/__init__.py:66-67`), aucune
  hit-test.
- Aucune capture implicite n'existe : la seule notion proche est
  `state["dragging"]`/`dragStart`/`dragAnchor` dans gsk (`gsk.py:2101-2103`,
  `:2822-2840`, `:2885-2932`), limitée à la sélection de texte/input.

### Plan d'implémentation (coordonnées)
- Convention : `event.x`/`event.y` sont locales à la cible de l'événement
  (comme `offsetX/offsetY` du DOM) ; les handlers qui bullent reçoivent le même
  objet, donc les coordonnées de la cible initiale.
- Skia : `_hitPoints` (section 3) fournit la locale exacte au hit ; pour la cible
  capturée sortie des bounds, ajouter `_localPoint(node, docX, docY)` qui rejoue la
  chaîne d'ancêtres (transforms inverses + scrolls) ou mémoriser l'origine au
  pointerdown et calculer `doc - origin` (approximation à documenter).
- Web : locale via `getBoundingClientRect` (le navigateur gère transforms, scroll,
  zoom) ; mémoriser le rect au pointerdown pour la capture si l'élément est
  remplacé.
- Headless : coordonnées fournies par le test, aucune conversion.

### Inferences
- La soustraction naïve `docX - target.frame.x` est fausse sous transform CSS et
  scroll imbriqué : il faut enregistrer le point pendant le hit-test.

### Gaps
- Les frames web sont en pixels logiques du layout Python alors que le DOM peut
  différer (polices, arrondis) : pour le web, `getBoundingClientRect` est la seule
  source fiable.

## 6. Risques, points de merge et vérification

### Takeaway
`runtime.py` contient un changement utilisateur non commité dans `_applyLayout`
(ajout de `baseline=getattr(self.host, "measureBaseline", None)`). Le plan touche
d'autres zones, mais il ne faut ni stash/rebase/checkout ce fichier ni lancer un
formateur global. Les autres risques majeurs sont le remplacement complet du DOM
web (perte de capture), les conflits de gestes GTK, et la double source
pointer/mouse.

### Cited Findings
- Diff non commité `runtime.py` : unique hunk `@@ -1614,7 +1614,13 @@` dans
  `_applyLayout`, appel `layout(..., baseline=getattr(self.host, "measureBaseline", None))`.
  `git status` liste aussi de nombreux autres fichiers modifiés (router, skia,
  toga, css, layout, style, term, tests) : le dépôt n'est pas propre.
- Zones proposées pour ce chantier : `runtime.py:403`, `:1334-1342`, `:1448`,
  `:2191-2247`, `:2726-2785`, `:2842-2847`, `:2894-2900` — aucune ne chevauche
  `:1614-1620`.
- `renderTree` remplace tous les enfants à chaque SSE : `server.py:302-315`.
- Conflit potentiel de gestes : `gsk.py:2876-2937` (Click + Drag sur la même vue).
- Double clic déjà utilisé pour la sélection de mot : `gsk.py:2651`.
- Deux fronts GTK dupliqués : `gsk.py` vs `ruo_skia/__init__.py:8099+`.

### Risques détaillés
1. **Merge runtime.py** : ne pas toucher `_applyLayout` ; rebase seulement après
   sauvegarde explicite du hunk ; re-lancer les tests runtime après toute mise à
   jour du fichier.
2. **Web re-render** : `replaceChildren` détruit les éléments entre deux événements
   d'une même séquence pointer ; la capture doit être tenue par id et le rect
   mémorisé. À terme, patch incrémental du DOM ou pause des publications pendant
   une séquence pointer.
3. **Flood d'événements** : chaque `pointermove`/`wheel` peut déclencher un POST,
   un render et une SSE ; throttler et ne publier que si l'arbre change.
4. **Double source** : écouter à la fois pointer et mouse produit deux fois les
   handlers ; choisir pointer natif + synthèse mouse.
5. **Conflit GTK Click/Drag** : ajouter pointermove/up peut casser la sélection de
   texte ou les props `onDrag*` existantes ; tester manuellement les deux.
6. **Bouton secondaire** : `Gtk.GestureClick` peut actuellement déclencher
   `onPress` sur clic droit ; `contextmenu` ne doit pas doubler `onPress`.
7. **`preventDefault` wheel/contextmenu côté web** : impossible à décider après
   l'aller-retour serveur ; politique explicite requise.
8. **Coordonnées sous transform/scroll** : ne pas se contenter de
   `doc - frame.x`.
9. **`:active`** : le wrapper pointer peut entrer en conflit avec le wrapper
   `onPress` existant (`runtime.py:2232-2246`) ; composer, pas remplacer.
10. **HeadlessBackend** : ajouter `parent` à `Node` change un dataclass utilisé par
    de nombreux tests ; vérifier que `toDict`/égalités d'objets ne comparent pas les
    parents.
11. **Toga** : le backend natif n'expose ni coordonnées ni pointer events
    (`ruo_toga/__init__.py:95-140`) ; documenter la limite ou ajouter une
    capability découverte.

### Vérification prévue
- `uv run pytest packages/ruo/tests/test_events.py packages/ruo/tests/test_runtime.py packages/ruo-web/tests/test_web.py packages/ruo-skia/tests/test_render.py`
- `uv run ruff check packages/ruo packages/ruo-web packages/ruo-skia packages/ruo-test`
- `uv run mypy packages/ruo packages/ruo-web packages/ruo-skia packages/ruo-test`
- `git diff --check` ; `git status` ; vérifier que le hunk `_applyLayout` est
  toujours présent avant tout commit.

### Inferences
- Le chantier peut être livré par étapes indépendantes : (1) `events.py` + runtime
  + headless, (2) web, (3) skia gsk, (4) réplication du second front GTK.
- `onPress`/`onHover`/`onFocus` restant inchangés, les tests existants servent de
  filet de non-régression.

### Gaps
- Aucune spécification écrite des noms de props attendus (`onDblClick` vs
  `onDoubleClick`, `onContextMenu` vs `onRightClick`) : la matrice proposée suit
  la convention DOM/React implicite du code existant (`onPress`, `onHover`).
