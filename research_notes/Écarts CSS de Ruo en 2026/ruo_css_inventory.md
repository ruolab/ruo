# Inventaire CSS de Ruo (synthesis vérifiée)

Source : exploration du dépôt au 12 décembre 2026 (`style.py`, `css.py`, `layout.py`,
`runtime.py`, `motion.py`, `ruo_skia/__init__.py`, `gsk.py`, `ruo_toga/__init__.py`, tests).
Cette fiche condense l'inventaire : pour un détail exact, grep les fichiers cités.

## Chiffres

- **185 champs `Style`** (`packages/ruo/src/ruo/style.py`), **241 alias** (`STYLE_ALIASES`, `css.py`).
- `memoires/CSS-GAPS.md` annonce 123 champs / 87 alias : **périmé**.
- Tout champ reçoit automatiquement son alias kebab-case ; les noms camelCase sont aussi acceptés.

## Familles de champs `Style`

- Layout (54) : `display position inset top right bottom left width height minWidth maxWidth minHeight maxHeight aspectRatio margin marginHorizontal marginVertical marginTop/Right/Bottom/Left marginStart marginEnd padding… gap rowGap columnGap flex flexDirection flexWrap justifyContent alignItems alignSelf alignContent justifyItems justifySelf placeItems placeContent flexGrow flexShrink flexBasis order gridTemplateColumns gridTemplateRows gridAutoFlow boxSizing`.
- Anchor positioning (5) : `positionTryFallbacks positionTryOrder positionTryStyles positionAnchor anchorName`.
- Paint/texte (73) : `backgroundColor colorScheme backgroundImage color borderRadius borderTopLeftRadius borderTopRightRadius borderBottomRightRadius borderBottomLeftRadius cornerShape borderWidth borderColor borderTop/Right/Bottom/LeftWidth borderTop/Right/Bottom/LeftColor borderStyle borderTop/Right/Bottom/LeftStyle borderImage borderAlign opacity backdropBlur backdropFilter filter boxShadow outline outlineColor outlineWidth outlineOffset overflow overflowX overflowY scrollbarWidth scrollbarColor scrollbarThumbColor scrollbarTrackColor scrollbarRadius scrollbarGutter clipPath scrollSnapType scrollSnapAlign zIndex cursor pointerEvents userSelect visibility fontFamily fontSize fontWeight lineHeight textAlign textIndent textShadow lineClamp hyphens letterSpacing textDecorationLine textDecorationColor textDecorationStyle textTransform whiteSpace wordBreak overflowWrap textOverflow objectFit objectPosition`.
- Motion/interaction (32) : `transform transformOrigin perspective perspectiveOrigin transformStyle backfaceVisibility offsetPath offsetDistance offsetRotate offsetAnchor offsetPosition offset transition transitionProperty transitionDuration transitionTimingFunction transitionDelay transitionBehavior animation animationName animationDuration animationTimingFunction animationDelay animationIterationCount animationDirection animationFillMode animationPlayState animationComposition animationTimeline animationRangeStart animationRangeEnd animationRange`.
- Flux/tables/colonnes/direction (16) : `direction writingMode float clear verticalAlign columnCount columnWidth columnRule columnSpan tableLayout borderCollapse borderSpacing captionSide listStyleType listStylePosition listStyleImage`.
- Container (5) : `containerType containerName container contentVisibility contain`.

## At-rules : effet réel

| At-rule | Effet |
|---|---|
| `@media`, `@supports`, `@container`, `@layer`, `@scope` | oui (voir limites ci-dessous) |
| `@keyframes`, `@-webkit-keyframes` | oui dans Skia/Cairo ; sans effet GSk/Toga |
| `@starting-style` | oui au montage (Skia) |
| `@property` | partiel : `inherits` + `initial-value` ; `syntax` stockée non validée |
| `@font-face` | partiel Skia : `url()` local + `unicode-range` ; `local()`, `font-display`, `font-weight/style` inertes |
| `@page` | métadonnée : uniquement si l'appelant passe `resolvePageStyle()` à `renderPdf` |
| `@counter-style` | oui pour les marqueurs de liste |
| `@view-transition` | stocké, **aucun effet** |
| `@scroll-timeline`, `@view-timeline` | oui dans le chemin Skia (réécrits en `animationTimeline`) |
| `@position-try` | oui pour les boîtes absolues/fixes |
| `@import` | oui si `base` fourni ; `layer()`/`supports()` non interprétés |
| `@apply` (non standard) | oui dans le même texte CSS |
| `@charset`, `@namespace`, `@document`, `@color-profile`, `@font-feature-values`, `@font-palette-values`, `@margin`, `@viewport` | ignorées |

Limites : les at-rules métadonnées imbriquées perdent leur condition (`@media`/`@supports`/`@layer`) ; `revert-layer` absent ; pas de proximité `@scope` ; `@container` ne cherche que le premier ancêtre container et combine tout par `and` ; unités `cq*` non résolues par le layout.

## Sélecteurs

Matchés : `*`, type, `#id`, `.classe`, listes, composés ; combinateurs descendant, `>`, `+`, `~` ; attributs `[a]`, `=`, `~=`, `|=`, `^=`, `$=`, `*=`, drapeau `i` ; `:root :scope :defined :hover :active :focus :focus-visible :focus-within :checked :selected :disabled :enabled :required :optional :read-only :read-write :valid :invalid :placeholder-shown :empty :first-child :last-child :only-child :nth-child :nth-last-child :first-of-type :last-of-type :only-of-type :nth-of-type :nth-last-of-type :nth-col :nth-last-col :not :is :where :matches :has :dir :lang :state`.

Pseudo-éléments générés/rendus : `::before` et `::after` (nœuds Text), `::marker` (marqueur par défaut de `list-item` + `@counter-style`), styles `::placeholder`, `::selection`, `::first-line`, `::first-letter` exposés en props. Jamais générés : `::backdrop`, `::file-selector-button`, `::cue`, `::part`, `::slotted`, `::target-text`, `::spelling-error`, `::grammar-error`, `::highlight`, `::view-transition*`.

- `:has()` descendant/child non câblé au runtime (children non remplis), `:has(+ …)`/`:has(~ …)` OK.
- `:lang`/`:dir` ne remontent pas les ancêtres.
- Pseudo-classes d'état de formulaire dépendent de props fournies par l'app.
- `[disabled]` matche `disabled={False}`.
- Pas de CSS-wide keywords `inherit/initial/unset/revert/all`.

## Backends

- **Skia (screen path = Cairo)** : `SkiaBackend.run` peint en Cairo ; `renderPng/renderSvg/renderPdf` en Skia ; `renderPixels*` en Cairo.
- Skia-only : `border-image`, styles de bordure par côté, `offset-*`, `backface-visibility`, projection 3D, scroll-snap backend, `@font-face` + `unicode-range`, timelines scroll/view, exports SVG/PDF.
- Cairo-only : vrai `backdrop-filter`, `text-shadow`, `text-decoration`.
- GSk-only : `color-scheme` du chrome, `append_border`, sélection texte `Text` interactive, Pango justification. Pas de transitions/animations CSS, `border-image`, `border-style`, `corner-shape`, `offset-*`, `text-transform`, `letter-spacing`, `text-indent`, `line-clamp`, `hyphens`, `text-overflow`, `scroll-snap`.
- Toga : widgets natifs ; `setFrame` no-op ; position/absolute/grid/ombres/transforms non rendus. Style natif limité (direction, flex, marges, padding, gap, border width/color, radius, opacity, background, couleur, polices, text-align, user-select, display none).

## Champs jamais lus hors tests

`backdropBlur perspective perspectiveOrigin transformStyle textDecorationColor textDecorationStyle scrollbarGutter positionTryOrder positionAnchor anchorName contentVisibility contain writingMode verticalAlign columnRule columnSpan tableLayout borderCollapse borderSpacing captionSide listStylePosition listStyleImage`

## Valeurs

- Longueurs : `px % em rem` (em/rem = 16), nombres nus, tokens de thème ; `calc/min/max/clamp` et unités viewport via layout ; `pt pc in cm mm q` seulement dans les expressions ; `env()` et `cq*` non résolus.
- Couleurs : hex, noms, `rgb/rgba`, `hsl/hsla`, `hwb`, alpha ; pas de `oklch`, `lab`, `color()`, `color-mix()`, `light-dark()`, `currentColor`.
- Variables : `--x`, `var()`, héritage, `@property` initial/inherits ; pas de variables typées.
- Gradients : linear/radial/conic/repeating dans Skia/Cairo ; GSk approximatif ; `background-image: url()` non rendu.
- Grid : `repeat(n)`, `minmax`, `fr`, `%`, `px`, `auto/min/max/fit-content` traités comme `1fr` ; pas de `auto-fill/auto-fit`, `subgrid`, `masonry`, placement explicite.

## Lacunes nettes

1. Champs acceptés sans renderer (liste ci-dessus).
2. Parité backends (3D, border-image/styles, offset, scroll-snap, timelines, text-shadow/decoration, backdrop-filter, color-scheme, Toga frames).
3. `:has()` descendants, héritage `:lang/:dir`.
4. `@view-transition` inerte ; `@page` manuel ; `@property` sans validation.
5. Valeurs : CSS-wide keywords, `currentColor`, `env()`, unités conteneur, `background-image: url()`, `oklch`/`color-mix`, `clip-path: path()`, radius elliptique en shorthand.
6. `Environment` média statique par défaut (pas de détection OS/GTK de `prefers-color-scheme`, `hover`, `pointer`, résolution).
