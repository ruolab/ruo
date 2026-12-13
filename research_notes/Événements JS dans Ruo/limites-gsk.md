# Limites du routage des événements côté GSK / GTK

Ces limites viennent du toolkit, pas du modèle d'événements de Ruo (`ruo/events.py`).

## Routé aujourd'hui

- Pointer/mouse/wheel/dblclick/contextmenu, avec capture implicite.
- Touch : les pointer events GTK de type touch sont mappés vers `touchstart/move/end/cancel`.
- Clavier, focus, scroll, clipboard, drag-and-drop, input/change.
- IME : `Gtk.IMContextSimple` attaché à la vue ; `preedit-changed` -> `compositionstart`/`compositionupdate`,
  `commit` -> `compositionend`/`input` (mapping pur `_imeEvents`, testable sans display).

## Non routable avec les primitives actuelles

- **Multi-touch** : `Gtk.GestureClick` normalise chaque contact en un pointeur ; `force`, `radius`
  et `rotation` ne sont pas exposés. Le modèle Ruo gère plusieurs `TouchPoint`, GSK n'en fournit
  qu'un à la fois.
- **Animation/transition dans `gsk.py`** : pas de pump d'animations dans ce fichier ; seuls les
  événements drainés par `run()` (`takeAnimationEvents`) sont émis.

## Conséquence pour les tests

Aucun test GTK réel n'est possible sans display : seuls les mappings purs (IME, touch, drag) sont
couverts par des tests unitaires.
