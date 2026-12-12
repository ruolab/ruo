# CSS : déjà implémenté, partiel, manquant

Source de vérité : `packages/ruo/src/ruo/style.py`, `packages/ruo/src/ruo/css.py`, `packages/ruo/src/ruo/layout.py`, renderers.
Checkout vérifié : **123 champs `Style`**, **87 alias CSS**, **303 tests**.
**Reconnu par le parser ≠ rendu par Skia / GSk / Cairo / Toga.** Unknown / unsupported = ignoré, jamais deviné. Cette liste n’est pas une liste d’erreurs runtime : une propriété acceptée sans effet reste une lacune.

## Légende

- **OK** : implémenté et testé en sous-ensemble, pas parité complète.
- **PARTIEL** : champ + parser + sous-ensemble, valeurs / backend / interactions manquants.
- **RECONNU / NON RENDU** : `Style` ou CSS accepte, aucun renderer effectif.
- **ABSENT** : pas de champ / parser / renderer / test.
- **BACKEND** : certains backends seulement.

---

# 1. Box model

| Famille | État | Détails |
|---|---|---|
| `box-sizing` | OK | `content-box`, `border-box`. Tests per-side + flex + parent / child + `padding`, `margin`, `border`, `gap`. |
| `width`, `height` | PARTIEL | lengths, `%`, auto / intrinsic sous-ensemble, viewport / container units, `calc`, `min`, `max`, `clamp`. Pas tous types CSS. |
| `min-width`, `max-width`, `min-height`, `max-height` | PARTIEL | clamp layout ; syntaxes / responsive / intrinsic incompletes. |
| `margin` | OK | shorthand 1–4 + `marginTop`, `marginRight`, `marginBottom`, `marginLeft`; `marginHorizontal`, `marginVertical`, `marginStart`, `marginEnd`; auto margins sous-ensemble. |
| `margin-top`, `margin-right`, `margin-bottom`, `margin-left` | OK | per-side. |
| `margin-inline`, `margin-block` | ABSENT | logical shorthands. |
| `margin-inline-start`, `margin-inline-end`, `margin-block-start`, `margin-block-end` | ABSENT | logical properties. Ruo `marginStart` / `marginEnd` ne sont pas les mêmes CSS aliases. |
| `margin-inline-start`, `margin-inline-end`, `margin-block-*` | ABSENT | noms explicites restent non reconnus. |
| `padding` | OK | shorthand 1–4 + per-side + horizontal / vertical + start / end. |
| `padding-top`, `padding-right`, `padding-bottom`, `padding-left` | OK | per-side. |
| `padding-inline`, `padding-block`, `padding-inline-start`, `padding-inline-end`, `padding-block-start`, `padding-block-end` | ABSENT | logical properties. `paddingStart` / `paddingEnd` internes ne sont pas aliasés automatiquement. |
| `inset` | PARTIEL | shorthand 1–4 + `top`, `right`, `bottom`, `left`. Logical `inset-*` absent. |
| `inset-inline`, `inset-block`, `inset-inline-start`, `inset-inline-end`, `inset-block-start`, `inset-block-end` | ABSENT | logical properties. |
| `border` | PARTIEL | shorthand basic `width`, `style`, `color`, `solid`, `dashed`, `dotted`, `double`, `none`, `hidden`, etc. ; **`borderStyle` rendu incomplet**. Per-side shorthands `border-top`, `border-right`, `border-bottom`, `border-left` incomplets / absents selon forme. |
| `border-width` | OK | shorthand 1–4 + `borderTopWidth`, `borderRightWidth`, `borderBottomWidth`, `borderLeftWidth`. |
| `border-top-width`, `border-right-width`, `border-bottom-width`, `border-left-width` | OK | rendu Skia + Cairo + GSk + layout. Toga absent. |
| `border-color` | OK | uniform + shorthand 1–4 + `borderTopColor`, `borderRightColor`, `borderBottomColor`, `borderLeftColor`. Rendu Skia + Cairo + GSk + layout-independant. Toga absent. |
| `border-top-color`, `border-right-color`, `border-bottom-color`, `border-left-color` | OK | per-side. Corner joins pixel-perfect non garantis ; `borderRadius` rendu uniforme. |
| `border-style` | RECONNU / NON RENDU | accepté / basic shorthand, renderer principalement solid. `border-style` reste lacune. |
| `border-top-style`, `border-right-style`, `border-bottom-style`, `border-left-style` | ABSENT | per-side style. |
| `border-block`, `border-inline`, `border-block-*`, `border-inline-*`, `border-start`, `border-end` | ABSENT | logical border. |
| `border-top-left-radius`, `border-top-right-radius`, `border-bottom-left-radius`, `border-bottom-right-radius`, `border-start-*-radius`, `border-end-*-radius`, `border-block-*`, `border-inline-*` | ABSENT | per-corner radius. `borderRadius` uniforme seulement. |
| `border-radius` | PARTIEL | radius numérique / px / CSS sous-ensemble ; pas per-corner `x / y`, ellipse per corner, per-corner independent. |
| `corner-shape`, `cornerShape` | PARTIEL | alias CSS + champ ; rendu Skia et Cairo des mots-clés `round` / `squircle` / `square` / `bevel` / `scoop` / `notch` et `superellipse()`, shorthand 1-4 valeurs ; pas per-corner radius, pas GSk / Toga. |
| `border-image`, `border-image-source`, `border-image-slice`, `border-image-width`, `border-image-outset`, `border-image-repeat` | ABSENT | border image. |
| `border-spacing`, `border-collapse`, `empty-cells`, `table-layout`, `caption-side` | ABSENT | table. |
| `gap`, `row-gap`, `column-gap` | OK | shorthand `gap` 1 ou 2 valeurs ; `gap:X`, `gap:X Y`, `rowGap`, `columnGap`, `column-gap`, `row-gap`. Bug `gap` corrigé. |
| `order` | OK | flex order. |
| `aspect-ratio` | PARTIEL | `aspectRatio` numérique ; pas `x / y`, `auto`, toutes combinaisons. |

---

# 2. Display, position, flow

| Famille | État | Détails |
|---|---|---|
| `display` | PARTIEL | `flex`, `block`, `grid`, `none`. Pas `inline`, `inline-block`, `inline-flex`, `inline-grid`, `inline-table`, `table`, `table-*`, `list-item`, `contents`, `run-in`, `flow`, `flow-root`, `ruby`, `math`, `grid` submodes, `none` ok. |
| `position` | PARTIEL | `static`, `relative`, `absolute`, `fixed`, `sticky`. |
| `top`, `right`, `bottom`, `left`, `inset` | PARTIEL | lengths + auto + `calc`, `%`, viewport / container units sous-ensemble. Anchor positioning absent. |
| `float`, `clear` | ABSENT | floating / clearing. |
| `vertical-align` | ABSENT | inline alignment. |
| `direction`, `writing-mode`, `unicode-bidi`, `text-orientation`, `print-color-adjust` | ABSENT | direction / writing modes. |
| `overflow`, `overflow-x`, `overflow-y` | PARTIEL | `visible`, `hidden`, `scroll`, `auto`, `clip`; scroll + scrollbars + snap sous-ensemble. `overflow-clip-margin`, `overflow-anchor`, `scrollbar-gutter`, `scrollbar-color`, `scrollbar-width`, `scrollbar-*`, `overscroll-behavior`, `overflow-wrap` confusion attention. |
| `overflow-wrap` | PARTIEL | GSk `normal`, `break-word`, `anywhere`; Skia sous-ensemble ; `wordWrap`. Pas tous alias / layout intrinsic cases. |
| `scroll-snap-type`, `scroll-snap-align` | PARTIEL | scroll snap ; `scroll-snap-stop`, `scroll-padding`, `scroll-margin`, `scroll-behavior`, `scroll-snap-*`, `scroll-timeline`, `view-timeline` incomplets. |
| `scroll-margin`, `scroll-padding`, `scroll-behavior`, `scrollbar-*`, `overscroll-behavior` | ABSENT | détails scroll. |
| `z-index` | PARTIEL | stacking order sous-ensemble. `isolation`, `z-index` auto / contexts incomplets. |
| `clip-path` | PARTIEL | `inset`, `circle`, `ellipse`, `polygon`, radius sous-ensemble. `path`, `url`, `shape`, `fill-rule`, `clip`, `mask`, `mask-*`. |
| `mask`, `mask-*`, `mask-border`, `mask-composite`, `mask-mode`, `mask-origin`, `mask-position`, `mask-repeat`, `mask-size`, `mask-type` | ABSENT | masks. |
| `content-visibility` | RECONNU / NON RENDU | champ + CSS alias. Pas skip rendering / layout. |
| `contain`, `contain-*`, `will-change`, `content`, `content-visibility` | RECONNU / NON RENDU ou ABSENT | `contain` reconnu non rendu ; pas containment complet. `content-visibility` reconnu non rendu. `will-change`, `content`, `counter`, `quotes`, `list` absents. |

---

# 3. Flexbox

**Implémenté OK / PARTIEL :** `flexDirection`, `flex-direction`, `row`, `column`, `row-reverse`, `column-reverse`, `flexWrap`, `flex-wrap`, `wrap`, `wrap-reverse`, `justifyContent`, `justify-content`, `alignItems`, `align-items`, `alignSelf`, `align-self`, `alignContent`, `align-content`, `flex`, `flexGrow`, `flex-grow`, `flexShrink`, `flex-shrink`, `flexBasis`, `flex-basis`, `order`, `gap`, `minWidth`, `maxWidth`, `minHeight`, `maxHeight`, `boxSizing`, `margin`, `padding`, `border`.
Layout vérifié en ligne + colonne + `gap`, `padding`, `margin`, `flex`, `fit-content`, `@media`.

**Manquant / incomplet :**

- `place-items`, `place-content`, `place-self`, `justify-items`, `justify-self`, `justify-items`, `justify-content` values incomplets.
- `align-items: baseline`, `align-self`, `align-content` tous modes CSS.
- `flex-basis` keywords + intrinsic + `min-content`, `max-content`, `fit-content` syntaxes complètes.
- `flex` shorthand `1 1 auto`, `none`, `auto`, `initial`, `unset`, `revert` etc. sous-ensemble.
- automatic min-size / min-width auto details.
- flex `row-gap` / `column-gap`, wrap line spacing, `flex-wrap` edge cases.
- `order` + `z-index`, reverse edge cases.
- `flex` grid interactions, percentages indefinite, nested intrinsic, baseline.
- `align-items`, `justify-content` CSS `normal`, `stretch`, `safe`, `unsafe`, `left`, `right`, `space-*`, `start`, `end`, `self-start`, `self-end`.
- `margin`, `padding`, `border` per-side + logical interactions.

---

# 4. Grid

**Présent sous-ensemble :** `display="grid"`, `gridTemplateColumns`, `gridTemplateRows`, `grid-auto-flow`, `grid-template-columns`, `grid-template-rows`, `gap`, `rowGap`, `columnGap`, margins, padding, borders, `min`, `max`, `fr`, etc. sous-ensemble selon parser layout.

**Manquant / incomplet :**

- `grid-template-areas`
- `grid-template` shorthand
- `grid` shorthand
- `grid-area`, `grid-row`, `grid-column`, `grid-row-start`, `grid-row-end`, `grid-column-start`, `grid-column-end`
- `grid-row-gap`, `grid-column-gap`, `grid-auto-rows`, `grid-auto-columns`
- `grid-auto-flow: dense`, full row / column + dense
- `grid-auto-flow`, `grid-auto-*`
- `subgrid`, `masonry`, `repeat`, `auto-fill`, `auto-fit`, `minmax`, `fit-content`, `span`, `line-names`, named areas syntaxes incompletes
- `grid-template-columns`, `grid-template-rows` syntaxes avancées
- `place-items`, `place-content`, `justify-items`, `justify-self`, `align-*`, `justify-*` full
- implicit tracks + sizing + responsive complex scenarios
- `grid` + flex nested + intrinsic sizing edge cases

---

# 5. Typographie

**Présent sous-ensemble :** `fontFamily`, `font-family`, `fontSize`, `font-size`, `fontWeight`, `font-weight`, `lineHeight`, `line-height`, `letterSpacing`, `letter-spacing`, `textAlign`, `text-align`, `textIndent`, `text-indent`, `textTransform`, `text-transform`, `textDecorationLine`, `text-decoration-line`, `text-decoration`, `textShadow`, `text-shadow`, `whiteSpace`, `white-space`, `wordBreak`, `word-break`, `overflowWrap`, `overflow-wrap`, `hyphens`, `lineClamp`, `line-clamp`, `-webkit-line-clamp`, `textOverflow`, `text-overflow`, `textDecorationColor`, `textDecorationStyle`, `textDecorationColor` reconnu / non rendu, `textDecorationStyle` reconnu / non rendu.

**Rendering GSk** : Pango `WORD`, `CHAR`, `WORD_CHAR`, `word-break`, `overflow-wrap`, hyphens non complet. Ruo syntax + text transform + whitespace + ellipsis + wrapping sous-ensemble Skia.

**Manquant / incomplet :**

- `font` shorthand
- `font-style`, `font-variant`, `font-variant-*`, `font-stretch`, `font-size-adjust`, `font-optical-sizing`, `font-kerning`, `font-feature-settings`, `font-variation-settings`, `font-language-override`, `font-palette`, `font-synthesis`
- `@font-face`, `@font-feature-values`, `@font-palette-values`, variable fonts, local / remote fonts, font embedding SVG / PDF
- `font-weight`, `font-size`, `line-height` value syntaxes incompletes
- `letter-spacing`, `word-spacing`, `text-indent`, `tab-size`
- `text-decoration-thickness`, `text-underline-offset`, `text-underline-position`, `text-decoration-skip`, `text-decoration-skip-ink`, `text-decoration-inset`, `text-decoration-trim`
- `text-decoration-color`, `text-decoration-style` renderer ; `double`, `dotted`, `dashed`, `wavy`, per-side
- `text-emphasis`, `text-emphasis-*`, `text-shadow` combinaisons
- `text-align`, `text-align-last`, `text-justify`, `hanging-punctuation`, `line-break`, `word-break`, `overflow-wrap`, `word-wrap`, `hyphens`, `hyphenate-character`, `hyphenate-limit-*`
- `hyphens=auto`, `hyphens=manual`, explicit soft hyphen `&shy;`, `hyphens=none` sémantique exacte
- `white-space`, `white-space-collapse`, `text-wrap`, `text-wrap-mode`, `text-wrap-style`, `text-wrap: balance`, `text-wrap: pretty`, `text-overflow`, `line-clamp` details
- `text-transform`, `text-rendering`, `text-shadow` complete, `text-shadow` blur + offset + color combinations
- `direction`, `writing-mode`, `vertical-align`, `ruby`, `list`, `quotes`, `content`, `counter`, `::first-letter`, `::first-line`, `::selection`, `::placeholder`, `::marker`
- `user-select`, `cursor`, `caret-color`, `caret-shape`, `pointer-events` full
- `text-rendering`, `speak`, `speech`, `voice-*`, `list-*`, `line-height-step`, `ruby`, `unicode-range`

---

# 6. Couleurs

**Présent sous-ensemble :** `color`, `background-color`, `border-color`, per-side border colors, outline color, shadow color, gradient stops. `_parseCssColor` accepte hex `#RGB`, `#RGBA`, `#RRGGBB`, `#RRGGBBAA`, named colors, `rgb`, `rgba`, `hsl`, `hsla`, `hwb`, alpha. `_colorText`, `/alpha`, theme tokens sous-ensemble.

**Rendering color :** Skia `skia.Color` 8-bit sRGB principalement ; GSk `Gdk.RGBA` + GTK output selon display ; Cairo `set_source_rgba` floats mais source parsed sRGB. `renderSvg` pas profil ICC. Pas HDR prouvé. Pas P3 / Rec.2020 prouvé. Pas wide gamut prouvé. Pas 16-bit / 32-bit output. Pas color profile.

**Manquant / incomplet :**

- `oklch`, `oklab`, `lab`, `lch`, `color()`, `color-mix`, `color-contrast`, `relative color`, `light-dark`, `device-cmyk`, `currentColor`, `transparent` partout, `system-color`, `AccentColor`, `LinkText`, `Highlight`, `HighlightText`, `Canvas`, `CanvasText`, `ButtonFace`, `ButtonText`, `Field`, `FieldText`, `GrayText`, `Mark`, `MarkText`, `SelectedItem`, `SelectedItemText`
- `color-scheme`, `forced-colors`, `prefers-contrast`, `prefers-color-scheme`, `prefers-reduced-transparency`, `prefers-reduced-motion` partiel, `dynamic-range`, `color-gamut`, `video-dynamic-range`
- `@color-profile`, `@property`, `ICC`, `rendering-intent`, `sRGB`, `display-p3`, `a98-rgb`, `prophoto-rgb`, `rec2020`, `xyz`, `XYZ`, `sRGB-linear`, `HDR`, `PQ`, `HLG`, `scRGB`
- `opacity`, `mix-blend-mode`, `background-blend-mode`, `isolation`, `backdrop-filter`, `filter` color operations incomplets
- CSS `color-scheme`, `color-adjust`, `forced-color-adjust`, `print-color-adjust`, `appearance`, `accent-color`
- `contrast`, `brightness`, `saturate`, `hue-rotate`, `grayscale`, `invert`, `sepia`, `drop-shadow`, `blur`, `opacity`, `url` filters incomplets
- output **WebP / JPEG / PNG high-bit-depth** pas implémenté ; `renderPng`, `renderSvg`, `renderPixels` output sRGB 8-bit principalement. Pas `renderWebp`, `renderJpeg`, `renderPdf`. “WebPEG” n’existe pas ; voir WebP, JPEG, AVIF, PNG.

---

# 7. Backgrounds, borders, shadows, outlines, effects

**Présent sous-ensemble :** `backgroundColor`, `background-color`, `backgroundImage`, `background-image`, `background`, `backgroundImage` gradients `linear-gradient`, `radial-gradient`, `conic-gradient`, `repeating-*`, stops, `borderRadius`, `border-radius`, `boxShadow`, `box-shadow`, inset shadows, `outline`, `outlineColor`, `outlineWidth`, `outlineOffset`, `outline-*`, `filter`, `opacity`, `transform`, `clipPath`, `zIndex`. `backdropFilter`, `backdrop-filter`, `backdropBlur` reconnus partiels. `borderStyle`, `cornerShape`, `contentVisibility`, `contain` reconnus mais non rendus.

**Manquant / incomplet :**

- `background-image` `url()`, `image-set`, `cross-fade`, `element`, `paint`, `image-rendering`, `background-attachment`, `background-blend-mode`, `background-clip`, `background-origin`, `background-position`, `background-position-x`, `background-position-y`, `background-repeat`, `background-size`, `background` shorthand complet
- `background` gradients radial / conic / linear syntaxes incompletes, `radial-gradient`, `conic-gradient`, `repeating-*`, `from`, `at`, `closest-side`, `farthest-side`, `ellipse`, per-corner, interpolation `in`, `oklch`, `hue`, color space, stops `calc`, multi-stop positions
- `border-style`, per-side styles ; `solid`, `dashed`, `dotted`, `double`, `groove`, `ridge`, `inset`, `outset`, `hidden`, `none`, `border-style` semantic layout `none` disabling border
- `border-top`, `border-right`, `border-bottom`, `border-left`, `border-block`, `border-inline`, `border-block-*`, `border-inline-*` shorthands complets
- `border-*-color`, `border-*-style`, `border-*-width`, `border-*-radius`, `border-image`, `border-spacing`, `border-collapse`, logical border
- `border-radius` per-corner + ellipse + logical + clamping + renderer rounded per-side pixel-perfect
- `box-shadow`, `text-shadow` full syntax, multiple shadows + color space + blur + spread + inset + `currentColor`, `box-shadow` + `overflow`, shadow clipping + `drop-shadow`
- `outline`, `outline-style`, `outline-color`, `outline-width`, `outline-offset`, `outline` rendering complet, `outline-style` not separate, `outline-offset`, `outline` + `border-radius`
- `box-decoration-break`, `background-clip`, `paint-order`, `shape-outside`, `shape-margin`, `shape-image-threshold`
- `backdrop-filter`, `backdropBlur`, `backdropFilter`, `backdrop-filter`, `filter`, `filter` `url`, `opacity`, `drop-shadow`, SVG filters, `mix-blend-mode`, `isolation`, `mask`, `clip`, `clip-path`, `shape`
- `backdrop-filter` réel sur fond ; **GSk bloqué : `GtkSnapshot` ne donne pas snapshot backdrop** ; `push_blur` floute contenu élément, pas fond. Skia backdrop currently applies filters to content layer, pas backdrop complet.
- `filter`, `backdropFilter`, `boxShadow`, `drop-shadow`, `blur`, etc. exact rendering per backend + SVG export limitations
- `cornerShape` per-corner / GSk / Toga, `corner-shape` `cut`, per-corner shapes

---

# 8. Transforms

**Présent sous-ensemble :** `transform`, `transformOrigin`, `transform-origin`, `translate`, `translateX`, `translateY`, `scale`, `scaleX`, `scaleY`, `rotate`, `skew`, `skewX`, `skewY`, `transform-box`, non supporté ; `transform` liste + calls sous-ensemble ; `rotate`, `scale`, `skew` transforms ; GSk `Gsk.Transform` affine 2D complet ; Skia 2D affine ; `_transformMatrix`, `_transformOrigin`. `_parseTransforms`.

Attention : les propriétés CSS séparées `translate`, `scale`, `rotate`, `skew`, `translate-*`, `scale-*`, `rotate-*` ne sont pas automatiquement aliasées ; les transforms implémentés sont les **fonctions** dans `transform`.

**Manquant / incomplet :**

- `matrix`, `matrix3d`, `translateZ`, `translate3d`, `translate`, `translateX`, `translateY`, `translateZ`, `scale`, `scaleX`, `scaleY`, `scaleZ`, `scale3d`, `rotate`, `rotateX`, `rotateY`, `rotateZ`, `rotate3d`, `rotate`, `skew`, `skewX`, `skewY`, `skew`, `perspective`, `perspective-origin`, `transform-style`, `backface-visibility`, `rotate`, `scale`, `translate`, `transform-box`, `transform-origin`, `transform-style`, `will-change`
- `transform` percentages + `em`, `rem`, `vw`, `vh`, `calc`, `var`, individual transforms, 3D, `perspective`, `matrix`, `matrix3d`, `rotate3d`, `translate3d`, `scale3d`, `transform-origin`, z component
- `translate`, `scale`, `rotate`, `skew` separate CSS properties
- `transform` + `overflow`, `clip`, filters, shadows, paint order + 3D + SVG transforms + `transform` rendering parity
- `transform-origin`, `transform-box`, `transform-style`, `backface-visibility`, `perspective`, `perspective-origin`, `transform`, `offset`, `offset-path`, `offset-distance`, `offset-position`, `offset-anchor`, `offset-rotate`
- CSS motion path `@scroll-timeline`, `@view-timeline`, `scroll-driven animations`, `animation-timeline`, `view-timeline`, `scroll-timeline`, `timeline-scope`

---

# 9. Animations, transitions, `@keyframes`

**Présent sous-ensemble :** `transition`, `transitionProperty`, `transitionDuration`, `transitionTimingFunction`, `transitionDelay`, `transition-property`, `transition-duration`, `transition-timing-function`, `transition-delay` reconnus ; `transitionProperty`, `transitionDuration` appliqués ; `_startTransitions`, `_ANIMATABLE`, `_transitionProperties`, `_transitionDuration`. `animation`, `@keyframes`, `AnimationSpec`, `Keyframes`, `Keyframe`, `_parseAnimation`, `_interpolateDeclarations`, `_easing`, `_ease`, `_interpolate`. `@keyframes`, `@-webkit-keyframes`. Default motion + customization. `@media prefers-reduced-motion`.

**`_ANIMATABLE` réel** actuellement principalement `backgroundColor`, `color`, `opacity`, `borderRadius`, `borderColor`, transforms / numeric selon `_canAnimate`, `_interpolate` ; ne pas promettre animation de toutes propriétés. Re-vérifier `_ANIMATABLE`, `_canAnimate`, `_interpolate`, `_CssAnimation`.

**Manquant / incomplet :**

- `transition-timing-function`, `transition-delay` propriétés séparées ; standalone **RECONNU / NON RENDU** actuellement ; `transition` shorthand peut contenir timing / delay sous-ensemble.
- `transition` `all`, `none`, `allow-discrete`, `normal`, `initial`, `revert`, `revert-layer`, `unset`, `inherit`, `property`, `duration`, `delay`, `timing`, multiple comma-separated transitions.
- timing functions `cubic-bezier`, `steps`, `linear()`, `ease`, `ease-in`, `ease-out`, `ease-in-out`, `ease`, `linear`, `step-start`, `step-end`, `frames`, `spring`, `cubic-bezier`, `steps(..., jump-start|jump-end|jump-none|jump-both)`, `start`, `end`. Actuel `_easing`, `_ease` simplifiés ; pas tous.
- `transition-behavior`, `@starting-style`, `transition` discrete properties, `display`, `content-visibility`, `overlay`, `popover`, `dialog` transitions.
- `animation-name`, `animation-duration`, `animation-timing-function`, `animation-delay`, `animation-iteration-count`, `animation-direction`, `animation-fill-mode`, `animation-play-state`, `animation-composition`, `animation-timeline`, `animation-range`, `animation-range-start`, `animation-range-end`, `animation-trigger`, `animation` multiple.
- `animation-play-state`, `AnimationSpec.playState`, `playState`, `paused`, `running`, `animation-direction`, `animation-fill-mode`, `animation-iteration-count`, `animation-name`, `animation-duration`, `animation-timing-function`, `animation-delay`, `animation-composition`, `animation-timeline`, `animation-range`.
- `@keyframes` interpolation de toutes propriétés CSS ; currently sous-ensemble. `@keyframes` keyframes `from`, `to`, `%`, `!important`, variables, nested, `@media`, `@supports`, `@layer`, `@keyframes` namespaces.
- `@keyframes` `animation` `forwards`, `backwards`, `both`, `none`, `alternate`, `alternate-reverse`, `reverse`, `normal`, `infinite`, `iterations`, `fill`, `direction`, `delay`, `playState`, `timing`, `easing`, `composition`, `replace`, `add`, `accumulate`, `auto`.
- `@keyframes` `@supports`, `@layer`, `@media`, `@container`, `@starting-style`, `@scroll-timeline`, `@view-timeline`, `@position-try`.
- `Animation`, `animationTimeline`, `scroll`, `view`, `CSS.registerProperty`, `CSSKeyframesRule`, JS Web Animations API, `element.animate`, `getAnimations`, `pause`, `reverse`, `cancel`, `finish`, `commitStyles`, `persist`, `composite`.
- `transition`, `animation`, `motion` reduced-motion full behavior + testing.

---

# 10. CSS cascade, at-rules, selectors, variables

**Présent sous-ensemble :** `StyleSheet`, `mergeStyles`, `stylesheetFromCss`, `parseCss`, `parseCssDocument`, `resolveStyleSheet`, `styleFromMapping`, `_expandShorthands`, `_substituteVariables`, `CSSRule`, `Condition`, `Selector`, `Environment`, `ContainerQuery`, `Keyframe`, `Keyframes`, `@media`, `@supports`, `@keyframes`, `@container`, `@layer`, `@layer base, components`, nested `@layer`, `@layer` + `@media`, `@supports`, `@container`, `!important`, layer order + specificity + inheritance sous-ensemble, `@media`, `@supports`, `@container`, `@layer`, `@keyframes`, `@media`, `@supports`, CSS variables `--x`, `var(--x, fallback)`, `var`, `calc`, `min`, `max`, `clamp`, viewport / container units sous-ensemble, `@container` query + name + `inline-size`, `block-size`, `width`, `height`, `orientation`, `@container style()` non supporté, `@container` + `@layer` combinations sous-ensemble.

**Sélecteurs présents** : `*`, `View`, `.class`, `.a.b`, `#id`, `View.card#id`, `:root`, multiple selectors `.a,.b`, simple compound + matching kind / id / classes. `className`, `id`. Pas combinateurs.

**Sélecteurs manquants** :

```text
A B       descendant
A > B     child
A + B     adjacent sibling
A ~ B     general sibling
A B C     complex chains
[attr], [attr=value], [attr~=], [attr|=], [attr^=], [attr$=], [attr*=], [attr=i], [attr=s]
:hover :focus :focus-visible :focus-within :active :checked :disabled :enabled
:required :optional :valid :invalid :read-only :read-write :placeholder-shown
:first-child :last-child :only-child :nth-child :nth-last-child
:nth-of-type :nth-last-of-type :first-of-type :last-of-type :only-of-type
:empty :root variants :not :is :where :has :dir :lang
:link :visited :target :target-within :scope :defined :modal :popover-open
:fullscreen :autofill :user-valid :user-invalid :state :host :host-context
::before ::after ::marker ::first-line ::first-letter ::selection
::placeholder ::backdrop ::file-selector-button ::cue ::part ::slotted
```

**Pseudo-class runtime** à ajouter + rendu + tests si requis ; `hover`, `pressed`, `focused`, `checked`, `disabled`, `valid`, etc. Ruo peut restyler avec state manuelle `useState`, mais pas CSS pseudo-class automatique.

**At-rules présentes** : `@media`, `@supports`, `@keyframes`, `-webkit-keyframes`, `@container`, `@layer`, `@media`, `@supports`, `@container`, `@layer` combinations.

**At-rules manquantes** :

```text
@import
@charset
@namespace
@font-face
@font-feature-values
@font-palette-values
@property
@page
@page :first/:left/:right
@margin
@supports complete forms
@media complete features + range + media types + print + screen + not/and/or + list syntax
@container style() / scroll-state() / scope / named + style query
@container size details + size/inline-size distinction + layout behind
@layer revert-layer + @import layer + @layer ordering details + layered vs unlayered revert
@starting-style
@scope
@counter-style
@position-try
@position-area
@view-transition
@scroll-timeline
@view-timeline
@color-profile
@document
```

**`@media` features vérifiés / incomplets** : width, height + range, orientation, `@media`, viewport, `prefers-color-scheme`, `prefers-reduced-motion`, `hover`, `pointer`, `any-hover`, `any-pointer`, `@supports`. Manquants / incomplets : `resolution`, `aspect-ratio`, `min-aspect-ratio`, `max-aspect-ratio`, `color`, `color-index`, `monochrome`, `color-gamut`, `dynamic-range`, `video-*`, `prefers-contrast`, `forced-colors`, `prefers-reduced-transparency`, `prefers-reduced-data`, `scripting`, `update`, `overflow`, `scan`, `grid`, `print`, `screen`, `all`, `not`, `only`, `and`, `or`, `media type`, `media query list`, `environment` detection native GTK / OS.

**`@supports` incomplet** : property recognized + condition syntax + `not` / `and` / `or` sous-ensemble ; pas `selector()`, `font-tech()`, `font-format()`, `@supports` unknown at-rule / property render check real + nested `@media`, `@layer`, `@container`, `@supports`, `@supports` selector, `@supports` font.

**Variables incomplet** : CSS custom properties `--*`, `var`, fallback ; pas `@property`, typed variables, `initial-value`, `syntax`, `inherits`, `inherits`, `registered custom properties`, `@layer`, `@media`, `@container`, `@supports`, environment `env`, `var` nested edge cases. Pas `env(safe-area-inset-*)`, `env()`, `constant()`, `local()`, `global`, `attr`, `toggle`, `if`, `if()`, `mix`, `container`, `viewport`, `media`, `supports`, `prefers`, `device`, `dynamic`, `relative`, `color`, `fluid`, `spacing`, `type`, `size`, `scale`, `width`, `height`, `viewport`, `safe-area`, `insets`, `notch`, `cutout`. `calc`, `min`, `max`, `clamp`, viewport / container units sous-ensemble.

**Alias / shorthand** : `STYLE_ALIASES`, `_SHORTHAND_FIELDS`, `margin`, `padding`, `inset`, `gap`, `borderWidth`, `borderColor`, `border`, `background`, per-side border ; autres shorthands CSS `font`, `background`, `border`, `outline`, `list`, `flex`, `grid`, `place`, `overflow`, `animation`, `transition`, `@layer`, `@container`, `@media`, `@supports`, `@page`, `@font-face`, `@property`, `@keyframes`, `@scope`, `@starting-style`, `@position-try`, `@view-transition`, `@scroll-timeline`, `@view-timeline`, `@counter-style`, `@color-profile`, `@document`, `@layer`, `@import`, `@namespace`, `@charset`, `@font-face`, `@page`, `@margin`, `@viewport`, `@supports`, `@media`, `@keyframes`, `@container`. Ne pas lister comme supporté sans vérifier `_expandShorthands`.

---

# 11. Ruo `Style` fields inventory

Tous les champs `Style` actuels, classés. Les champs **OK** sont implémentés en sous-ensemble, pas exhaustifs.

## Layout

```text
OK / PARTIEL  display position inset top right bottom left width height minWidth maxWidth
              minHeight maxHeight aspectRatio margin marginHorizontal marginVertical
              marginTop marginRight marginBottom marginLeft marginStart marginEnd
              padding paddingHorizontal paddingVertical paddingTop paddingRight paddingBottom
              paddingLeft paddingStart paddingEnd gap rowGap columnGap flex flexDirection
              flexWrap justifyContent alignItems alignSelf alignContent justifyItems justifySelf
              placeItems placeContent flexGrow flexShrink flexBasis order gridTemplateColumns
              gridTemplateRows gridAutoFlow boxSizing
PARTIEL       gridAutoFlow gridTemplateColumns gridTemplateRows
ABSENT        float clear inline* table* list* columns* region* anchor*
```

## Paint / borders

```text
OK            backgroundColor color borderWidth borderColor borderTopWidth borderRightWidth
              borderBottomWidth borderLeftWidth borderTopColor borderRightColor borderBottomColor
              borderLeftColor borderRadius borderStyle(reconnu non rendu)
              outline outlineColor outlineWidth outlineOffset
PARTIEL       backgroundImage borderRadius borderStyle outline boxShadow opacity
              filter backdropFilter backdropBlur visibility
RECONNU       borderStyle backdropBlur contentVisibility contain
ABSENT        borderTopStyle borderRightStyle borderBottomStyle borderLeftStyle
              borderTopLeftRadius borderTopRightRadius borderBottomLeftRadius borderBottomRightRadius
              borderImage* borderSpacing borderCollapse borderImageOutset borderImageRepeat
```

`cornerShape` : champ `Style` + alias `corner-shape`, rendu Skia et Cairo des mots-clés et `superellipse()`, shorthand 1-4 valeurs ; pas GSk / Toga, pas per-corner radius.
`backdropBlur` : champ `Style`, pas alias `backdrop-blur`, pas renderer.
`backdropFilter` : `backdrop-filter` + champ, rendu incomplet.
`filter` : `filter`, `_parseFilters`, `_filterMatrix`, sous-ensemble.
`boxShadow` : `box-shadow`, inset + `_parseShadows`, sous-ensemble.
`clipPath` : `clip-path`, `_parseClipPath`, `inset`, `circle`, `ellipse`, `polygon`, sous-ensemble.
`backgroundImage` : `background-image`, `_parseGradient`, gradients ; pas `url`.
`borderStyle` : accepté `solid`, `dashed`, `dotted`, `double`, `none`, `hidden`, `border-style`, pas rendu.
`userSelect` : `user-select`, Toga `set_selectable`, **GSk rendered `Text` selection** `_renderedText`, `_selectionRects`, `_textSelectable`, `_wordRange`, `Ctrl/Cmd+A`, `Ctrl/Cmd+C`, `Shift`, `Home`, `End`, `Escape`; pas mouse-drag / cut / paste / full IME. Skia rendered `Text` pas GSk level.
`cursor` : `cursor`, inherited + runtime, pas rendu renderer.
`pointerEvents` : `pointer-events`, `_hit`, `auto`, `none`, etc. sous-ensemble.

## Typographie

```text
OK / PARTIEL  fontFamily fontSize fontWeight lineHeight textAlign textIndent
              letterSpacing textShadow lineClamp hyphens textDecorationLine
              textDecorationColor(reconnu non rendu) textDecorationStyle(reconnu non rendu)
              textTransform whiteSpace wordBreak overflowWrap textOverflow
              fontWeight lineHeight textDecorationLine textTransform
ABSENT        fontStyle fontVariant fontStretch fontKerning wordSpacing
              textDecorationThickness textUnderlineOffset textRendering
```

## Media / object

```text
OK / PARTIEL  objectFit objectPosition
RENDU         Image Video Audio Embed Media
PARTIEL       Video Audio Embed Media real playback ; objectFit objectPosition ; Image
```

## Transforms / motion

```text
OK / PARTIEL  transform transformOrigin transition transitionProperty transitionDuration
              transitionTimingFunction(reconnu non rendu standalone) transitionDelay(reconnu non rendu standalone)
              animation
RECONNU       transitionTimingFunction transitionDelay
ABSENT        translate scale rotate separate props ; matrix3d ; perspective ; transformStyle
              animationName animationDuration animationTimingFunction animationDelay
              animationIterationCount animationDirection animationFillMode animationPlayState
              animationComposition animationTimeline animationRange
```

## Container

```text
OK / PARTIEL  containerType containerName @container
RECONNU       container
ABSENT        container shorthand complete ; @container style ; scroll-state ; scope
PARTIEL       containerType size vs inline-size ; containerName matching ; layout timing
```

## Interaction

```text
OK / PARTIEL  cursor pointerEvents userSelect visibility
ABSENT        userSelect full ; caretColor ; caretShape ; touchAction ; resize
              overscroll ; focusVisible ; pseudo-classes ; pseudo-elements
```

---

# 12. Priorité des tâches CSS

Ordre conseillé pour maximiser correction + vérifié :

1. **Inventory exact par propriété** : `Style`, CSS alias, shorthand, renderer Skia / GSk / Cairo / Toga, tests. Ne pas ajouter un champ sans renderer. Corriger mismatch reconnu / non rendu.
2. **Box model** : `borderStyle`, per-side styles, per-corner radius, border shorthands per-side, `border-style`, `border-*-style`, `border-*-radius`, `border-image`, `border-block`, `border-inline`, logical border. Vérifier `boxSizing`, `margin`, `padding`, `gap`, `flex`, `min/max`, absolute, grid.
3. **Typographie** : `textDecorationColor`, `textDecorationStyle`, `wordBreak`, `overflowWrap`, `hyphens`, `textDecoration*`, `fontStyle`, `fontVariant`, `fontStretch`, `@font-face`, `wordSpacing`, `textWrap`, `textAlign`, `whiteSpace`, `letterSpacing`, `lineClamp`, `textOverflow`.
4. **Selectors** : `:hover`, `:focus`, `:focus-visible`, `:focus-within`, `:active`, `:checked`, `:disabled`, `:enabled`, `:first-child`, `:last-child`, `:nth-child`, `:nth-of-type`, `:not`, `:is`, `:where`, `:has`, `:empty`, `:root`, combinators ` `, `>`, `+`, `~`, attributes, pseudo-elements `::before`, `::after`, `::selection`, `::placeholder`. Sync state + invalidation.
5. **Media queries + container queries** : full `@media`, `@container`, `@supports`, `@layer`, `@property`, `@scope`, `@starting-style`, `@font-face`, `@page`, print, `dynamic-range`, `color-gamut`, `prefers-contrast`, `forced-colors`, `resolution`, `aspect-ratio`, `screen`, `print`, `not`, `or`, `and`, `selector`, `font-*`.
6. **CSS values** : full `calc`, `min`, `max`, `clamp`, `var`, `env`, `attr`, `toggle`, `if`, `color-mix`, `oklch`, `oklab`, `lab`, `lch`, `color()`, `relative`, `light-dark`, `round`, `mod`, `rem`, `abs`, `sin`, `cos`, `tan`, `pow`, `sqrt`, `hypot`, `log`, `exp`, `fit-content`, `min-content`, `max-content`, percentages / intrinsic.
7. **Renderer parity** : Skia vs GSk vs Cairo vs Toga table per property. Fill high impact first : border styles, border radius per-corner, backgrounds, shadows, filters, gradients, transforms, text, overflow, `backdrop-filter`, `mask`, `outline`, `contain`, `content-visibility`.
8. **Animations** : `@starting-style`, `@keyframes`, `@layer`, `@media`, `@container`, `@supports`, `@property`, `transition` complete, `transition-timing-function`, `transition-delay`, `animation-*`, easings, playState, composition, timeline, discrete, reduced-motion, testing.
9. **Interaction + accessibility** : `userSelect`, `cursor`, `caret-color`, `caret-shape`, `touchAction`, `pointerEvents`, `FocusScope`, selection, clipboard, IME, `Tab`, `Shift+Tab`, `Escape`, `Enter`, `Space`, `Delete`, `Backspace`, arrows, Home / End, PageUp / PageDown, keyboard, mouse, touch, hover, active, checked, disabled, `@media` pointer / hover, `prefers-reduced-motion`, screen reader, labels, roles, accessible names, alt text, focus order, focus restore, dialog / sheet.
10. **HTML-like components** : inline / block / table / list / rich text / `content`, `pseudo`, `text`, `ruby`, `object`, `form`, `fieldset`, `label`, `legend`, `select`, `option`, `textarea`, `button`, `checkbox`, `radio`, `file`, `range`, `color`, `date`, `time`, `number`, `email`, `password`, `search`, `tel`, `url`, `image`, `submit`, `reset`, `disabled`, `readonly`, `required`, `placeholder`, `autocomplete`, `name`, `id`, `value`, `checked`, `selected`, `multiple`, `min`, `max`, `step`, `pattern`, `form`, `aria`, `role`, `data`. Keep Ruo not HTML but compare HTML rendering tests.
11. **Responsive** : breakpoints, viewport, `@container`, `@media`, `fit-content`, `clamp`, `aspectRatio`, image responsiveness, `srcset`, `sizes`, `objectFit`, `objectPosition`, safe area, orientation, HiDPI, `renderSvg per breakpoint`, `renderSvg` `viewBox`, renderer reflow, resize tests + screenshots.
12. **Rendering** : vector + raster + color + quality + performance. Voir `RENDERING-GAPS`.
13. **Docs + exemples + tests** : `examples/css_gallery`, `examples/showcase`, `Dashboard`, generated screenshots + `renderSvg`, matrix per OS, regression tests, benchmarks, `@layer`, `@container`, `renderSvg`, `userSelect`, responsive.
