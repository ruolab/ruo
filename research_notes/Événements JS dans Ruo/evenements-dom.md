# Événements DOM/JS : modèle complet et contrat cible pour Ruo

Recherche du 13 décembre 2026, basée sur les specs WHATWG/W3C (DOM Standard, UI Events, Pointer Events 3, Touch Events, HTML Drag and Drop, CSSOM View, CSS Animations, CSS Transitions, Clipboard API) et MDN.

Conventions dans ce document :
- **B** = `bubbles`, **C** = `cancelable` (valeurs par défaut de l'événement, pas de l'usage).
- Identifiants (noms d'événements, champs) en anglais, prose en français.
- Une valeur entre parenthèses après un événement indique une exception ou une nuance.

Sources principales :
- DOM Standard, dispatch : <https://dom.spec.whatwg.org/#concept-event-dispatch>
- UI Events : <https://www.w3.org/TR/uievents/>
- Pointer Events 3 : <https://www.w3.org/TR/pointerevents3/>
- Touch Events : <https://w3c.github.io/touch-events/>
- HTML Drag and Drop : <https://html.spec.whatwg.org/multipage/dnd.html>
- CSSOM View : <https://drafts.csswg.org/cssom-view/>
- CSS Animations : <https://drafts.csswg.org/css-animations/#events>
- CSS Transitions : <https://drafts.csswg.org/css-transitions/#transition-events>
- MDN, référence des événements : <https://developer.mozilla.org/en-US/docs/Web/Events>

---

## 1. Modèle de flux d'événement standard

### 1.1 Chemin et phases

Tout événement est dispatché sur un `EventTarget` (nœud) et construit un **chemin** (`event.path`) :
`target` → parent → … → racine (`Document`, puis `Window` à la fin pour les événements qui atteignent la fenêtre).

Trois phases (constantes de `Event`) :

| Phase | `eventPhase` | Ordre |
| --- | --- | --- |
| Capture | `CAPTURING_PHASE` = 1 | racine → parent du target |
| À la cible | `AT_TARGET` = 2 | target |
| Bouillonnement | `BUBBLING_PHASE` = 3 | parent du target → racine |
| Aucune | `NONE` = 0 | avant/après dispatch |

Déroulé exact du dispatch (DOM Standard) :
1. Construire le chemin target → racine.
2. Phase de capture : parcourir le chemin **en sens inverse** (racine → target) et invoquer les listeners `capture: true`. Sur la cible elle-même, les listeners capture sont invoqués avec `eventPhase = AT_TARGET`.
3. Phase cible : sur le target, invoquer les listeners non-capture (`capture: false`), toujours `AT_TARGET`. Les listeners non-capture du target sont donc après les listeners capture du target.
4. Phase de bouillonnement : uniquement si `event.bubbles = true`, parcourir target → racine et invoquer les listeners non-capture.

Conséquence : un événement non-bubblant reste observable en capture sur les ancêtres (ex. `focus`, `mouseenter`, `scroll` sur élément).

### 1.2 API d'écoute

`target.addEventListener(type, listener, options)` avec `options` :
- `capture: bool` (défaut `false`) : écoute en phase de capture.
- `once: bool` : retire le listener après la première invocation.
- `passive: bool` : promesse de ne pas appeler `preventDefault()` ; si appelé quand même, l'appel est ignoré (avertissement console). Les navigateurs rendent passifs par défaut `touchstart`/`touchmove`/`wheel` sur `window`, `document`, `body` (optimisation de scroll).
- `signal: AbortSignal` : retire le listener à l'abort.

`removeEventListener` doit recevoir le même triplet (type, listener, capture).

Propriétés d'écoute « historiques » : `on<type>` (ex. `el.onclick = fn`) ; retourner `false` depuis un handler `on<type>` équivaut à `preventDefault()` (sauf `onerror`), mais ce n'est **pas** vrai pour un listener `addEventListener`.

### 1.3 Annulation et arrêt de propagation

| Méthode / propriété | Effet |
| --- | --- |
| `preventDefault()` | Annule l'action par défaut **si `cancelable = true`** ; sinon no-op. Pose `defaultPrevented = true`. |
| `defaultPrevented` | `true` si annulé. `dispatchEvent()` renvoie alors `false`. |
| `stopPropagation()` | Empêche la propagation aux **nœuds suivants** du chemin. Les autres listeners du **même nœud** continuent. |
| `stopImmediatePropagation()` | Empêche les listeners restants du même nœud **et** la propagation. |
| `returnValue = false` | Alias historique de `preventDefault()`. |
| `cancelBubble = true` | Alias historique de `stopPropagation()`. |

`preventDefault()` pendant la capture ou au target empêche aussi l'action par défaut et n'empêche pas le bouillonnement (sauf si le défaut est lui-même un événement).

### 1.4 Propriétés communes de `Event`

`type`, `target`, `currentTarget`, `eventPhase`, `bubbles`, `cancelable`, `composed`, `defaultPrevented`, `isTrusted`, `timeStamp` (`DOMHighResTimeStamp`, relatif au time origin), `srcElement` (legacy), `composedPath()`.

`composed` : `true` si l'événement traverse la frontière du Shadow DOM. La plupart des événements UI sont `composed: true` ; exceptions : `mouseenter`/`mouseleave`, `pointerenter`/`pointerleave`, `load`, `focus`/`blur` sont composés (oui pour focus/blur), `scroll` non composé.

### 1.5 Événements non-bubblants et non-annulables notables

- Non-bubblants : `focus`, `blur`, `mouseenter`, `mouseleave`, `pointerenter`, `pointerleave`, `scroll`/`scrollend` sur élément, `load`, `unload`, `error`, `abort`, `resize`, `DOMFocusIn`/`DOMFocusOut` (legacy).
- Non-annulables : `focus`, `blur`, `focusin`, `focusout`, `input`, `scroll`, `scrollend`, `animation*`, `transition*`, `pointercancel`, `pointerrawupdate`, `gotpointercapture`, `lostpointercapture`, `mouseenter`, `mouseleave`, `pointerenter`, `pointerleave`, `touchcancel`, `dragend`, `dragleave`, `select`, `change`.

### 1.6 Shadow DOM (pour mémoire)

Retargeting : `event.target` est réécrit vers l'hôte du shadow tree pour les listeners extérieurs ; `composedPath()` donne le chemin réel. Un événement `composed: false` s'arrête à la frontière du shadow root. La majorité des événements souris/clavier sont `composed: true`, ce qui permet de les déléguer depuis le document.

---

## 2. Familles d'événements

### 2.1 Pointer (`pointerdown`, `pointerup`, `pointermove`, …)

Interface `PointerEvent extends MouseEvent` (Pointer Events 3, table normative). B/C confirmés par la table de la spec.

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `pointerover` | oui | oui | entre/sortie de frontière, `relatedTarget` = élément quitté |
| `pointerenter` | **non** | **non** | comme `mouseenter`, pas composé |
| `pointerdown` | oui | oui | capture implicite sur les périphériques de manipulation directe (touch/pen) |
| `pointermove` | oui | oui | |
| `pointerrawupdate` | oui | **non** | haute fréquence, sans compatibilité souris |
| `pointerup` | oui | oui | |
| `pointercancel` | oui | **non** | l'UA révoque le pointeur (pan/zoom, perte de capture, drag HTML…) |
| `pointerout` | oui | oui | `relatedTarget` = élément entré |
| `pointerleave` | **non** | **non** | pas composé |
| `gotpointercapture` | oui | **non** | après `setPointerCapture()` |
| `lostpointercapture` | oui | **non** | après `releasePointerCapture()` ou implicitement |

Payload `PointerEvent` (en plus de `MouseEvent`) :
- `pointerId` : `long`, unique parmi les pointeurs actifs ; `-1` réservé aux événements générés sans pointeur ; la souris vaut en pratique 1.
- `pointerType` : `"mouse"`, `"pen"`, `"touch"` ou `""`.
- `isPrimary` : `bool`, seul un pointeur primaire génère les événements souris de compatibilité.
- `width`, `height` : `double` en CSS px (géométrie de contact ; souris = 1).
- `pressure` : `float` 0..1 (`0.5` bouton pressé / `0` survol pour une souris sans capteur).
- `tangentialPressure` : `float` -1..1.
- `tiltX`, `tiltY` : `long` -90..90 ; `twist` : `long` 0..359.
- `altitudeAngle` : `double` 0..π/2 (défaut π/2) ; `azimuthAngle` : `double` 0..2π.
- `getCoalescedEvents()`, `getPredictedEvents()`.

Valeurs `button` (PointerEvent) : -1 = aucun changement, 0 = principal/toucher/contact, 1 = milieu, 2 = secondaire/barrel, 3 = X1 (retour), 4 = X2 (avance), 5 = gomme.
`buttons` (masque) : 1 principal, 2 secondaire, 4 milieu, 8 X1, 16 X2, 32 gomme.

Modèle de capture : `setPointerCapture(id)`, `releasePointerCapture(id)`, `hasPointerCapture(id)` sur `Element`. Un `pointerdown` sur touch/pen capture implicitement la cible.

### 2.2 Mouse (`click`, `dblclick`, `mousedown`, …)

Interface `MouseEvent extends UIEvent` (définie dans Pointer Events 4 ; historiquement UI Events). Les événements de compatibilité sont émis après les événements pointer.

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `click` | oui | oui | bouton principal ; `detail` = nombre de clics |
| `auxclick` | oui | oui | bouton non principal (milieu, secondaire…) |
| `dblclick` | oui | oui | après deux `click` |
| `mousedown` | oui | oui | |
| `mouseup` | oui | oui | |
| `mousemove` | oui | oui | |
| `mouseover` | oui | oui | `relatedTarget` = élément quitté |
| `mouseout` | oui | oui | `relatedTarget` = élément entré |
| `mouseenter` | **non** | **non** | pas composé |
| `mouseleave` | **non** | **non** | pas composé |
| `contextmenu` | oui | oui | clic droit ou touche menu |

Payload `MouseEvent` (en plus de `UIEvent.view`, `UIEvent.detail`) :
- `screenX`, `screenY` : coordonnées écran.
- `clientX`, `clientY` : viewport (sans scroll).
- `pageX`, `pageY` : document (avec scroll).
- `offsetX`, `offsetY` : relatif à la padding edge du target.
- `movementX`, `movementY` : delta depuis le dernier mouvement.
- `x`, `y` : alias de `clientX`, `clientY`.
- `button`, `buttons` (cf. 2.1) ; `relatedTarget` ; `detail` (compteur de clics pour `click`/`dblclick`/`auxclick`).
- `ctrlKey`, `shiftKey`, `altKey`, `metaKey`, `getModifierState(key)`.

Ordre typique d'un clic : `pointerover` → `pointerenter` → `pointerdown` → `mousedown` → (`pointermove`/`mousemove`) → `pointerup` → `mouseup` → `click` (→ `dblclick` au second clic).

### 2.3 Wheel (`wheel`)

Interface `WheelEvent extends MouseEvent`.

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `wheel` | oui | oui | action par défaut = scroll ; annulable sauf listener passif |

Payload : `deltaX`, `deltaY`, `deltaZ` (`double`) et `deltaMode` (`unsigned long`) :
- `DOM_DELTA_PIXEL` = 0x00 (défaut, navigateurs récents),
- `DOM_DELTA_LINE` = 0x01,
- `DOM_DELTA_PAGE` = 0x02.

`wheel` précède le `scroll` résultant. `mousewheel` et `DOMMouseScroll` sont non standard/dépréciés.

### 2.4 Keyboard (`keydown`, `keyup`)

Interface `KeyboardEvent extends UIEvent` (UI Events). `keypress` est legacy (UI Events §8.3).

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `keydown` | oui | oui | action par défaut : saisie, activation, déplacement du focus… |
| `keyup` | oui | oui | non annulable utile |
| `keypress` | oui | oui | déprécié, `charCode`/`keyCode` legacy |

Payload :
- `key` : valeur logique de la touche (`"a"`, `"A"`, `"Shift"`, `"Enter"`, `"ArrowLeft"`, `"F1"`, `"Dead"`) ; dépend de la disposition et des modificateurs.
- `code` : position physique indépendante de la disposition (`"KeyA"`, `"ShiftLeft"`, `"NumpadEnter"`, `"ArrowLeft"`).
- `location` : `0` standard, `1` gauche, `2` droite, `3` pavé numérique (`DOM_KEY_LOCATION_*`).
- `repeat` : `bool`, auto-répétition.
- `isComposing` : `bool`, vrai pendant une composition IME.
- `ctrlKey`, `shiftKey`, `altKey`, `metaKey`, `getModifierState(key)` (ex. `"CapsLock"`, `"NumLock"`).
- Legacy : `keyCode`, `charCode`, `which`.

Ordre : `keydown` → (`beforeinput` → `input` éventuels) → `keyup` ; pendant une composition IME, `keydown` avec `keyCode = 229` et `isComposing = true`.

### 2.5 Touch (`touchstart`, `touchend`, `touchmove`, `touchcancel`)

Interface `TouchEvent extends UIEvent` (Touch Events, API legacy, Pointer Events recommandée).

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `touchstart` | oui | variable | composé ; annulable sauf si aucun listener non-passif |
| `touchmove` | oui | variable | idem |
| `touchend` | oui | variable | annuler empêche les événements souris/click de compatibilité |
| `touchcancel` | oui | **non** | toucher interrompu |

Le `cancelable` « variable » est expliqué par la spec : pour préserver la perf du scroll, l'UA peut marquer l'événement non annulable quand il n'observe aucun listener non-passif.

Payload `TouchEvent` : `touches` (tous les points actifs), `targetTouches` (ceux ayant commencé sur la cible), `changedTouches` (ceux qui ont contribué à cet événement), `altKey`/`metaKey`/`ctrlKey`/`shiftKey`, `getModifierState`.
Un `Touch` : `identifier`, `target`, `clientX/Y`, `pageX/Y`, `screenX/Y`, `radiusX/Y`, `rotationAngle`, `force` 0..1, `altitudeAngle`, `azimuthAngle`, `touchType` (`"direct"` | `"stylus"`).

Séquence de compatibilité : `touchstart` → `touchmove`* → `touchend` → `mousemove` → `mousedown` → `mouseup` → `click` (si non annulé).

### 2.6 Focus (`focus`, `blur`, `focusin`, `focusout`)

Interface `FocusEvent extends UIEvent`.

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `focus` | **non** | **non** | composé ; sur l'élément qui reçoit |
| `blur` | **non** | **non** | composé ; sur l'élément qui perd |
| `focusin` | oui | **non** | équivalent bubbling de `focus` |
| `focusout` | oui | **non** | équivalent bubbling de `blur` |

Payload : `relatedTarget` (`EventTarget | null`) — pour `focus`/`focusin`, l'élément qui perd le focus ; pour `blur`/`focusout`, celui qui le reçoit. Plus `view`, `detail = 0`.

Ordre lors d'un déplacement du focus : `blur` (ancien) → `focusout` (ancien) → `focus` (nouveau) → `focusin` (nouveau).
API associées : `element.focus()`, `element.blur()`, `document.activeElement`, `tabindex`, `:focus-visible`.

### 2.7 Input (`beforeinput`, `input`)

Interface `InputEvent extends UIEvent` (UI Events).

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `beforeinput` | oui | oui | avis avant modification ; annulable = on peut bloquer la saisie |
| `input` | oui | **non** | modif déjà appliquée |

Payload : `data` (`DOMString | null` : texte inséré/supprimé, `null` sinon), `inputType` (ex. `insertText`, `insertCompositionText`, `insertFromPaste`, `deleteContentBackward`, `deleteContentForward`, `deleteByCut`, `historyUndo`, `historyRedo`, `formatBold`…), `isComposing`, `dataTransfer` (`DataTransfer | null`), `getTargetRanges()`.

`change` (non-InputEvent) : bulle, non annulable ; pour un champ texte, au blur ou Enter ; immédiat pour checkbox/radio/select. `select` : bulle, non annulable.

### 2.8 Composition IME (`compositionstart`, `compositionupdate`, `compositionend`)

Interface `CompositionEvent extends UIEvent`.

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `compositionstart` | oui | oui | annuler empêche la composition |
| `compositionupdate` | oui | **non** | chaîne provisoire |
| `compositionend` | oui | **non** | chaîne validée |

Payload : `data` (`DOMString`) : texte en cours de composition (`compositionend` : texte final). Pendant la composition : `keydown` (`isComposing = true`), `beforeinput`/`input` avec `inputType = insertCompositionText`.

### 2.9 Clipboard (`copy`, `cut`, `paste`)

Interface `ClipboardEvent extends Event` (Clipboard API).

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `copy` | oui | oui | annulable = on remplace le contenu copié |
| `cut` | oui | oui | |
| `paste` | oui | oui | |

Payload : `clipboardData` (`DataTransfer`) avec `getData(type)`, `setData(type, data)`, `types`, `files`, `items`. Types usuels : `"text/plain"`, `"text/html"`, `"text/uri-list"`, `"Files"`. Pendant `copy`/`cut`, `setData` remplace la sélection ; pendant `paste`, `getData` lit le presse-papiers. `clipboardchange` n'est pas encore largement standardisé.

### 2.10 Drag and drop (`dragstart`, `drag`, `dragenter`, `dragleave`, `dragover`, `drop`, `dragend`)

Interface `DragEvent extends MouseEvent` (HTML Standard).

| Événement | B | C | Cible | Remarques |
| --- | --- | --- | --- | --- |
| `dragstart` | oui | oui | source | data store en écriture |
| `drag` | oui | oui | source | toutes les ~350 ms |
| `dragenter` | oui | oui | cible | annuler = accepter la cible |
| `dragover` | oui | oui | cible | **doit être annulé** pour autoriser `drop` |
| `dragleave` | oui | **non** | ancienne cible | |
| `drop` | oui | oui | cible | data store en lecture seule |
| `dragend` | oui | **non** | source | dernier événement, sur la source |

Le HTML Standard initialise `cancelable` à `true` sauf pour `dragleave` et `dragend` (vérifié dans l'algorithme « fire a DND event »).

Payload : `dataTransfer` (`DataTransfer | null`) avec `dropEffect` (`"none" | "copy" | "link" | "move"`), `effectAllowed`, `types`, `getData`/`setData`/`clearData`, `items`, `files`, `setDragImage(element, x, y)`. Plus les champs `MouseEvent` (coordonnées, bouton). `relatedTarget` est renseigné pour `dragenter`/`dragleave`.

### 2.11 Scroll (`scroll`, `scrollend`)

Interface `Event` simple (CSSOM View). Pas de payload : la position se lit sur la cible (`scrollTop`, `scrollLeft`, `scrollX`, `scrollY`).

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `scroll` | oui sur `Document`/`VisualViewport`, **non sur élément** | **non** | algorithme CSSOM View : « fire an event named type that bubbles at target » seulement si `target` est un `Document` ; sinon dispatch simple. |
| `scrollend` | idem `scroll` | **non** | émis quand le scroll est terminé ; pas émis si la position n'a pas changé |

Déclencheurs : `scroll`, `scrollTo`, molette, clavier, `scrollIntoView`, geste tactile, scroll snap (`scrollsnapchange`, `scrollsnapchanging`). Haute fréquence : throttler avec `requestAnimationFrame`.

### 2.12 Animation (`animationstart`, `animationend`, `animationiteration`, `animationcancel`)

Interface `AnimationEvent extends Event` (CSS Animations).

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `animationstart` | oui | **non** | après `animation-delay` (délai négatif : fire immédiat avec `elapsedTime` = valeur absolue du délai) |
| `animationend` | oui | **non** | |
| `animationiteration` | oui | **non** | fin de chaque itération sauf la dernière |
| `animationcancel` | oui | **non** | quand `animationend` ne sera pas émis |

Payload : `animationName` (`CSSOMString`), `elapsedTime` (`double`, secondes, hors pause), `pseudoElement` (`CSSOMString`, `"::before"`… ou `""`).

### 2.13 Transition (`transitionrun`, `transitionstart`, `transitionend`, `transitioncancel`)

Interface `TransitionEvent extends Event` (CSS Transitions).

| Événement | B | C | Remarques |
| --- | --- | --- | --- |
| `transitionrun` | oui | **non** | création, au début du délai |
| `transitionstart` | oui | **non** | fin du délai, début de la durée |
| `transitionend` | oui | **non** | fin normale |
| `transitioncancel` | oui | **non** | transition annulée |

Payload : `propertyName` (`CSSOMString`, longhand), `elapsedTime` (`double`, secondes), `pseudoElement`.

---

## 3. Tableau récapitulatif des payloads par interface

| Interface | Champs propres | Hérite de |
| --- | --- | --- |
| `Event` | `type`, `target`, `currentTarget`, `eventPhase`, `bubbles`, `cancelable`, `composed`, `defaultPrevented`, `isTrusted`, `timeStamp`, `composedPath()` | — |
| `UIEvent` | `view`, `detail` | `Event` |
| `MouseEvent` | `screenX/Y`, `clientX/Y`, `pageX/Y`, `offsetX/Y`, `movementX/Y`, `x`, `y`, `button`, `buttons`, `relatedTarget`, `ctrlKey`, `shiftKey`, `altKey`, `metaKey`, `getModifierState()` | `UIEvent` |
| `WheelEvent` | `deltaX`, `deltaY`, `deltaZ`, `deltaMode` | `MouseEvent` |
| `PointerEvent` | `pointerId`, `pointerType`, `isPrimary`, `width`, `height`, `pressure`, `tangentialPressure`, `tiltX`, `tiltY`, `twist`, `altitudeAngle`, `azimuthAngle`, `getCoalescedEvents()`, `getPredictedEvents()` | `MouseEvent` |
| `KeyboardEvent` | `key`, `code`, `location`, `repeat`, `isComposing`, modificateurs, `getModifierState()` | `UIEvent` |
| `TouchEvent` | `touches`, `targetTouches`, `changedTouches`, modificateurs, `getModifierState()` | `UIEvent` |
| `FocusEvent` | `relatedTarget` | `UIEvent` |
| `InputEvent` | `data`, `inputType`, `isComposing`, `dataTransfer`, `getTargetRanges()` | `UIEvent` |
| `CompositionEvent` | `data` | `UIEvent` |
| `ClipboardEvent` | `clipboardData` | `Event` |
| `DragEvent` | `dataTransfer` | `MouseEvent` |
| `AnimationEvent` | `animationName`, `elapsedTime`, `pseudoElement` | `Event` |
| `TransitionEvent` | `propertyName`, `elapsedTime`, `pseudoElement` | `Event` |

Champs `EventInit` communs à tous les constructeurs : `bubbles`, `cancelable`, `composed`.

---

## 4. Ordre d'émission (interactions typiques)

- **Clic souris** : `pointerover` → `pointerenter` → `pointerdown` → `mousedown` → `pointerup` → `mouseup` → `click` → (`dblclick` au second).
- **Tap tactile** : `touchstart` → `touchmove`* → `touchend` → `mousemove` → `mousedown` → `mouseup` → `click` (événements souris supprimés si touch annulé).
- **Touches** : `keydown` → `beforeinput` → `input` → `keyup` ; composition : `compositionstart` → `compositionupdate`* → `compositionend`.
- **Focus** : `blur` → `focusout` → `focus` → `focusin`.
- **Molette** : `wheel` → `scroll` (→ `scrollend`).
- **Drag** : `dragstart` → `drag` → `dragenter` → `dragover` → (`dragleave`) → `drop` → `dragend`.
- **Animation** : `animationstart` → `animationiteration`* → (`animationend` | `animationcancel`).
- **Transition** : `transitionrun` → `transitionstart` → (`transitionend` | `transitioncancel`).

---

## 5. Contrat cible pour Ruo

Point de départ : `packages/ruo/src/ruo/events.py` (dataclasses `Event`, `PointerEvent`, `MouseEvent`, `WheelEvent`, `KeyboardEvent`, `TouchEvent`, `FocusEvent`, `InputEvent`, `CompositionEvent`, `ClipboardEvent`, `DragEvent`, `ScrollEvent`, `AnimationEvent`, `TransitionEvent` + `dispatch`).

### 5.1 Défauts `bubbles`/`cancelable` (écart actuel)

Aujourd'hui `Event` définit `bubbles = True` et `cancelable = True` pour **tout**. Le DOM a des défauts par type. Contrat cible : chaque backend construit l'événement avec les valeurs de la section 2 (ou chaque sous-classe/`__init__` les fixe). Valeurs à appliquer en priorité :

| Événement Ruo | `bubbles` cible | `cancelable` cible |
| --- | --- | --- |
| `pointerenter`, `pointerleave` | `False` | `False` |
| `pointerrawupdate`, `pointercancel`, `gotpointercapture`, `lostpointercapture` | `True` | `False` |
| `mouseenter`, `mouseleave` | `False` | `False` |
| `focus`, `blur` | `False` | `False` |
| `focusin`, `focusout` | `True` | `False` |
| `input` | `True` | `False` |
| `compositionupdate`, `compositionend` | `True` | `False` |
| `touchcancel` | `True` | `False` |
| `scroll` (élément) | `False` | `False` |
| `scroll` (`Document`) | `True` | `False` |
| `animation*` | `True` | `False` |
| `transition*` | `True` | `False` |
| `dragleave`, `dragend` | `True` | `False` |

### 5.2 Champs à compléter par classe

| Classe Ruo | Champs actuels | Manques importants (DOM) |
| --- | --- | --- |
| `Event` | `type`, `bubbles`, `cancelable`, `target`, `phase`, `default_prevented`, `propagation_stopped`, `immediate_stopped`, `path` | `currentTarget`, `composed`, `is_trusted`, `timeStamp`, `composed_path()` |
| `PointerEvent` | `x`, `y`, `button`, `buttons`, `pointer_id`, `pointer_type`, `modifiers`, (`target`) | `related_target` (over/out/enter/leave), `is_primary`, `pressure`, `width`, `height`, `tilt_x`, `tilt_y`, `twist`, capture (`set_pointer_capture`/`release`/`has`) |
| `MouseEvent` | + `detail` | `related_target`, `screen_x/y`, `page_x/y`, `offset_x/y`, `movement_x/y` |
| `WheelEvent` | + `delta_x`, `delta_y` | `delta_z`, `delta_mode` (`0` pixel, `1` ligne, `2` page) |
| `KeyboardEvent` | `key`, `code`, `repeat`, `modifiers` | `location`, `is_composing` |
| `TouchEvent` | `touches`, `changed_touches` | `target_touches`, `modifiers` ; `TouchPoint` : `radius_x/y`, `force`, `rotation_angle`, `touch_type` |
| `FocusEvent` | `related_target` | — (complet) |
| `InputEvent` | `data`, `input_type` | `is_composing`, `data_transfer` |
| `CompositionEvent` | `data` | — (complet) |
| `ClipboardEvent` | `data` (str) | `types`/`files` si multi-format ; `data` reste un raccourci `text/plain` acceptable |
| `DragEvent` | champs pointeur + `data` | `data_transfer` (`types`, `drop_effect`, `effect_allowed`, `files`), `related_target` |
| `ScrollEvent` | `scroll_x`, `scroll_y` | extension Ruo au-delà du DOM (le DOM n'a pas de payload) : garder |
| `AnimationEvent` | `animation_name`, `elapsed_time` | `pseudo_element` |
| `TransitionEvent` | `property_name`, `elapsed_time` | `pseudo_element` |

Règle de portabilité proposée : un champ est **requis** s'il est calculable par tous les backends (x/y, button, buttons, modifiers, key, code, data, related_target…) ; il est **optionnel** s'il dépend du matériel (pressure, tilt, twist, force, radiusX/Y, altitudeAngle, azimuthAngle, coalesced events) avec une valeur neutre documentée (0 ou 0.5).

### 5.3 `dispatch()` : écarts avec le DOM

1. **Phase cible** : le DOM invoque les listeners capture du target avant les listeners non-capture ; `dispatch` n'exécute que `event.type` sur `path[0]` et ignore `capture:<type>` au target. À corriger.
2. **Plusieurs listeners par nœud** : `Listeners` = `dict[node][key] -> handler` (un seul). Le DOM autorise plusieurs listeners pour un même (type, phase), dans l'ordre d'ajout. Contrat cible : `dict[node][key] -> list[Handler]`.
3. **Options de listener** : `once`, `passive`, `signal` non modélisées ; `capture` est encodé dans la clé `"capture:<type>"` (acceptable, mais à documenter).
4. **`currentTarget`** : absent ; doit valoir le nœud courant pendant l'invocation (et `target` reste la cible).
5. **`eventPhase`** : `phase` est une chaîne (`"capture" | "target" | "bubble"`) ; le DOM expose des constantes numériques 1/2/3. Garder la chaîne comme API Ruo est acceptable, mais exposer des constantes nommées aide au mapping.
6. **`stopPropagation`** : Ruo coupe tout de suite ; le DOM laisse finir les autres listeners du même nœud (seul `stopImmediatePropagation` coupe). Avec un seul handler par nœud, l'écart est invisible aujourd'hui, mais deviendra visible avec (2).
7. **Actions par défaut** : `DispatchResult.default_prevented` est renvoyé, mais aucun hook de défaut n'existe ; le backend doit exécuter le défaut seulement si non annulé (focus, scroll, saisie, activation de bouton, drag).
8. **Pas de `preventDefault` en passif** : à ajouter avec `passive`.
9. **Chemins** : `path` est fourni par le backend (target first). Prévoir la liste capture complète (root → target) et bubble (target → root) dans les tests.

### 5.4 Sémantique de propagation à tester (contrat)

- Listener capture sur un ancêtre reçoit un événement non-bubblant (ex. `focus`, `scroll`).
- `stopPropagation()` dans un listener capture de l'ancêtre empêche target et bubble.
- `stopPropagation()` au target empêche bubble mais pas le reste des listeners du target.
- `preventDefault()` sur un événement `cancelable = False` laisse `default_prevented = False`.
- `dispatchEvent` (ici `DispatchResult.default_prevented`) reflète `preventDefault`.
- `mouseenter`/`pointerenter` ne bouillonnent pas mais sont capturables.
- Ordre des phases : capture racine → … → capture parent → capture target → bubble target → bubble parent → … → racine.

---

## 6. Sources et fidélité

Vérifié directement dans les specs pendant cette recherche :
- Tableau `Bubbles`/`Cancelable` des événements UI (`beforeinput`, `blur`, `composition*`, `focus*`, `input`, `keydown`, `keyup`, `select`) : <https://www.w3.org/TR/uievents/#event-types-list>.
- Tableau complet pointer (`pointerover` … `lostpointercapture`) : <https://www.w3.org/TR/pointerevents3/#event-summary>.
- Touch : tableau « List of TouchEvent types » et section « Cancelability of touch events » : <https://w3c.github.io/touch-events/>.
- Drag : algorithme « fire a DND event » (`cancelable` faux pour `dragleave`/`dragend`) et « Events summary » : <https://html.spec.whatwg.org/multipage/dnd.html#dndevents>.
- Scroll/scrollend : algorithme « run the scroll steps » (bubbles seulement pour `Document`) : <https://drafts.csswg.org/cssom-view/#scrolling-events>.
- Animation : `Bubbles: Yes`, `Cancelable: No` pour `animationstart/end/iteration/cancel` : <https://drafts.csswg.org/css-animations/#event-animationevent>.
- Transition : `Bubbles: Yes`, `Cancelable: No` pour `transitionrun/start/end/cancel` : <https://drafts.csswg.org/css-transitions/#event-transitionevent>.

Connus et stables mais non re-fetchés ici (référence MDN) :
- Événements souris/roue et leurs défauts : <https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent>, <https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent>, <https://developer.mozilla.org/en-US/docs/Web/API/Element/wheel_event>.
- `copy`/`cut`/`paste` : <https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent>.
- Flux d'événement et options de listener : <https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener>, <https://developer.mozilla.org/en-US/docs/Web/API/Event/stopPropagation>, <https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault>.

Écarts / zones d'ombre :
- `scroll`/`scrollend` : MDN ne documente pas toujours `bubbles` ; la valeur « élément non-bubblant, `Document` bubblant » vient de l'algorithme CSSOM View (fiable mais peu explicite dans la prose).
- `cancelable` des événements touch dépend de l'UA et des listeners passifs : ne pas promettre `True`.
- `dragleave`/`dragend` non annulables : vérifié dans l'algorithme HTML, mais les pages MDN par événement peuvent diverger (peu d'impact pratique).
- Pas de recherche dédiée sur les événements `pagehide`/`visibilitychange`/`submit` : hors périmètre demandé.
