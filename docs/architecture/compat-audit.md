# Audit de compatibilité multiplateforme

Objectif : une application Ruo doit avoir **le même rendu et le même comportement** sur le web, le desktop et le mobile. Aujourd'hui le backend web délègue le CSS au navigateur, qui gère tout, alors que les backends natifs réimplémentent chaque propriété : c'est la source des écarts.

Méthode : `tmp/audit/audit.py` (non versionné) cherche chaque champ de `Style` (214 champs) et chaque type d'événement (70 types de base, dérivés des 125 props `on*`) dans le code de chaque backend, du moteur de mise en page Python et du cœur natif. Un champ absent du code n'est **pas** pris en charge ; un champ présent n'est pas forcément complet. Les résultats marqués « à vérifier » peuvent être lus dynamiquement (par exemple `margin` + côté).

## Backends

| Backend | Rendu | Styles non trouvés | Événements non trouvés |
|---|---|---|---|
| `ruo-web` | navigateur (CSS natif) | 0 (tout passe par `_styleToCss`) | 19 |
| `ruo-skia` (desktop, GSK) | Skia, réimplémenté | 31 | 21 |
| `ruo-toga` (natif via Toga) | widgets natifs | 125 | 67 |
| mobile (Ruo Go iOS) | web view de `ruo-web` | comme le web | comme le web |

## Styles absents de `ruo-skia`

`marginTop` · `marginRight` · `marginBottom` · `marginLeft` · `marginStart` · `marginEnd` · `paddingStart` · `paddingEnd` · `positionTryFallbacks` · `borderTopStyle` · `borderRightStyle` · `borderBottomStyle` · `borderLeftStyle` · `backdropBlur` · `scrollbarGutter` · `maskType` · `fontKerning` · `fontVariantAlternates` · `fontVariationSettings` · `transformStyle` · `columnRule` · `columnSpan` · `tableLayout` · `borderCollapse` · `borderSpacing` · `captionSide` · `listStyleType` · `listStylePosition` · `listStyleImage` · `containerType` · `containerName`

À vérifier en priorité : marges et paddings par côté (probablement lus dynamiquement), styles de bordure par côté, `backdropBlur`, `fontVariationSettings`, `transformStyle` (3D), tableaux, listes, colonnes multiples, requêtes de conteneur.

## Styles absents de `ruo-toga`

125 champs sur 214 : Toga n'expose qu'un sous-ensemble de mise en forme. Il ne peut pas atteindre la parité sans un moteur de rendu à soi (voir le moteur graphique Ruo).

## Événements non émis

- **Web :** AuxClick · DoubleTap · ExitComplete · Hover · LongPress · MouseEnter · MouseLeave · MouseOut · MouseOver · Pan · Pinch · PointerEnter · PointerLeave · PointerOut · PointerOver · Resolve · Rotate · Swipe · Tap
- **Skia :** AuxClick · BeforeInput · DoubleTap · Error · ExitComplete · Invalid · LongPress · MouseEnter · MouseLeave · MouseOut · MouseOver · Pan · PointerEnter · PointerLeave · PointerOut · PointerOver · Reset · Resolve · ScrollEnd · Swipe · Tap
- **Toga :** 67 types sur 70.

Les gestes (`Tap`, `DoubleTap`, `LongPress`, `Pan`, `Pinch`, `Rotate`, `Swipe`) et `Hover` peuvent être synthétisés par le runtime à partir des événements pointeur : à confirmer par des tests de parité plutôt que par recherche de texte.

## Conclusions

1. Le web sert de référence : chaque backend doit produire le même rendu pixel et la même séquence d'événements que le navigateur, vérifiés par des tests de parité (captures comparées, traces d'événements).
2. Toga ne peut pas assurer la parité : la gestion des fenêtres et des événements doit venir d'une couche Ruo dédiée (`ruo-window`), et le rendu d'un moteur Ruo (`ruo-graphics`) commun au desktop et au mobile.
3. Le mobile passe aujourd'hui par une web view : la parité y est celle du web, mais sans rendu natif.

Suivi : voir les issues liées dans le dépôt `ruolab/ruo`.
