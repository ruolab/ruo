# Limites du routage des événements côté GSK / GTK

Ces limites viennent du toolkit, pas du modèle d'événements de Ruo (`ruo/events.py`).

## Routé aujourd'hui

- Pointer/mouse/wheel/dblclick/contextmenu, avec capture implicite.
- Touch : les pointer events GTK de type touch sont mappés vers `touchstart/move/end/cancel`.
  Le multi-touch vient des séquences Gdk brutes (`Gtk.EventControllerLegacy`) : chaque doigt
  garde son identifiant, et `Gdk.Event.get_axis` fournit `force` (PRESSURE) et
  `rotationAngle` (ROTATION) quand l'événement les porte. `pinch`/`rotate` passent aussi par
  `Gtk.GestureZoom` / `Gtk.GestureRotate`.
- Gestes de haut niveau (`ruo/gestures.py`, détecteur pur) : `tap`, `doubletap`,
  `longpress`, `pan`, `swipe`, `pinch`, `rotate`, exposés via `onTap`, `onDoubleTap`,
  `onLongPress`, `onPan`, `onSwipe`, `onPinch`, `onRotate`.
- Clavier, focus, scroll, clipboard, drag-and-drop, input/change.
- IME : `Gtk.IMContextSimple` attaché à la vue ; `preedit-changed` -> `compositionstart`/`compositionupdate`,
  `commit` -> `compositionend`/`input` (mapping pur `_imeEvents`, testable sans display).

## Non routable avec les primitives actuelles

- **Multi-touch** : les doigts viennent des séquences Gdk brutes, mais un seul contact reste
  confié à `Gtk.GestureClick` (qui normalise chaque contact en un pointeur) : dès le deuxième
  doigt, le contrôleur legacy prend le relais.
- **Radius de contact** : GDK4 n'expose aucun axe de rayon (`Gdk.AxisUse` n'a pas de RADIUS ;
  seuls X/Y/PRESSURE/XTILT/YTILT/WHEEL/DISTANCE/ROTATION/SLIDER/DELTA_X/DELTA_Y existent),
  donc `radiusX`/`radiusY` restent à 0. Il faudrait une géométrie de contact dans GdkEvent
  (absente de l'API publique) ou un backend Wayland/libinput dédié.
- **Animation/transition dans `gsk.py`** : pas de pump d'animations dans ce fichier ; seuls les
  événements drainés par `run()` (`takeAnimationEvents`) sont émis.

## Conséquence pour les tests

Avec un display, les tests GTK réels vivent dans `packages/ruo-skia/tests/test_gsk_gtk.py`
(vue GTK réelle, `Gtk.IMContextSimple`, signaux `Gtk.GestureZoom`/`Gtk.GestureRotate`) ;
sans display ils sont skippés, et les mappings purs (IME, touch, gestes) restent couverts
par les tests unitaires.

## Axes de contact (mise à jour)

- `force` (pression) et `rotation` sont routés depuis les axes GDK (`PRESSURE`, `ROTATION`)
  via `Gtk.EventControllerLegacy`.
- `radiusX`/`radiusY` restent à 0 : GDK n'expose aucun axe de rayon de contact. Pour les avoir,
  il faudrait un axe RADIUS fourni par le backend (Wayland/libinput dédié) - décision de backend,
  pas de mapping côté Ruo.

## Tests GTK sans display

`TMPDIR=tmp/xvfb xvfb-run -a .venv/bin/python -m pytest packages/ruo-skia/tests/test_gsk_gtk.py -q`
-> 5 passed : les tests GTK réels tournent sur un serveur X virtuel, sans display physique.
