# Backlog Ruo

Chaque tâche ci-dessous doit être vérifiée contre le checkout actuel avant implémentation. Ne pas reprendre une feature déjà livrée. Voir `memoires/CSS-GAPS.md`, `memoires/RENDERING-GAPS.md`, `memoires/CONTINUITY.md`.
**Ordre conseillé** dans `task/NEXT-STEPS.md`.

---

## P0 — Correction / base fiable

### `CSS-STYLE-INVENTORY`

- **Priorité** P0
- **But** Produire un tableau exact par propriété : CSS property → `Style` field → CSS alias → shorthand → layout → Skia → GSk → Cairo → Toga → `renderSvg` → test.
- **Pourquoi** `Style` accepté ≠ CSS rendue ; liste actuelle manuelle, scan regex incomplet pour accès dynamiques.
- **Fichiers** `style.py`, `css.py`, `layout.py`, `packages/ruo-skia`, `packages/ruo-toga`, `examples/css_gallery`, `memoires/CSS-GAPS.md`.
- **Acceptation**
  - chaque champ `Style` classé OK / PARTIEL / RECONNU / NON RENDU / ABSENT par backend ;
  - chaque `STYLE_ALIASES`, `_SHORTHAND_FIELDS`, shorthand scan ;
  - rendu testé ou explicitement unsupported ;
  - liste régénérée automatiquement si possible.
- **Vérification** tests + typecheck + lint + `renderSvg` + screenshots + `examples/css_gallery`.
- **Commit** `docs(css): complete backend gap inventory` ou `test(css): verify property coverage`.

### `CSS-UNCONSUMED-FIELDS`

- **Priorité** P0/P1
- **But** Corriger les champs vérifiés reconnus mais non rendus avant d’ajouter de nouveaux.
- **Déjà fait** per-side border widths / colors ; GSk word wrapping ; Toga `userSelect`, `display`; `renderSvg`; `gap`.
- **Candidates** `borderStyle`, `cornerShape`, `backdropBlur`, `backdropFilter`, `cursor`, `transitionTimingFunction`, `transitionDelay`, `contentVisibility`, `contain`, `textDecorationColor`, `textDecorationStyle`, `wordBreak`, `overflowWrap`, `hyphens`, `userSelect`, `margin*`, `padding*`, etc. Vérifier accès dynamiques.
- **Acceptation** alias + shorthand + inheritance + `_PAINT_ONLY_STYLE_FIELDS` / `_styleLayoutKey` + layout + renderer + test output.
- **Ne pas confondre** `Style` field avec rendering.

### `LOCAL-CHECKS-USER-INIT`

- **Priorité** P0 si checkout local contaminé
- **But** Nettoyer `F401`, `E722`, blank line dans `packages/ruo/src/ruo/__init__.py`, **mais seulement si travail appartient à l’agent**.
- **Problème actuel** additions locales `from ruo_skia.gsk import run`, `__all__.append("run")`, `except:` nu.
- **Acceptation** `ruff check`, `ruff format`, `mypy`, `pytest`, preserve user changes.
- **Ne pas** overwrite `packages/ruo/src/ruo/__init__.py`.

### `REGRESSION-TESTS-BROWSER-COMPARISON`

- **Priorité** P1
- **But** Screenshot + responsive tests contre HTML/CSS rendu browser en référence, pas seulement unit tests.
- **Scenarios** simple box, flex row / column, grid, per-side border, radius, shadow, text wrapping, `@media`, `@container`, transforms, gradients, filters, images, `@layer`, `@supports`, `@keyframes`, responsive shrink.
- **Acceptation** output diff + tolerance + sizes + DPR + fonts + color + dark + print + accessibility.

---

## P1 — CSS / rendering high impact

### `CSS-BORDER-STYLE`

- **But** `borderStyle`, `border-top-style`, `border-right-style`, `border-bottom-style`, `border-left-style`, `border-block-style`, `border-inline-style`, per-side + `none`, `hidden`, `solid`, `dashed`, `dotted`, `double`, `groove`, `ridge`, `inset`, `outset`.
- **Renderer** Skia + GSk + Cairo + `renderSvg`.
- **Layout** `borderStyle=none` / `hidden` removes border width + reservation like CSS when appropriate.
- **Tests** `border-style`, per-side shorthands, `border` shorthand, `@supports`, override, render output + no render.
- **Depends** per-side border widths / colors done.

### `CSS-BORDER-RADIUS-PER-CORNER`

- **But** `borderTopLeftRadius`, `borderTopRightRadius`, `borderBottomLeftRadius`, `borderBottomRightRadius`, `border-top-left-radius`, `border-top-right-radius`, `border-bottom-left-radius`, `border-bottom-right-radius`, ellipse `x / y`, logical radii.
- **Renderer** `RRect` per-corner Skia ; Cairo rounded rect ; GSk rounded + per-side border if supported ; SVG.
- **Tests** per-corner render + border per-side + `boxSizing`, `overflow`, `clip-path`, shadows, `@supports`.

### `CSS-BORDER-SHORTHANDS`

- **But** `border-top`, `border-right`, `border-bottom`, `border-left`, per-side `width/style/color`, `border-block`, `border-inline`, `border-block-start`, `border-block-end`, `border-inline-start`, `border-inline-end`, `border-block-*`, `border-inline-*`.
- **Tests** expansion + specificity + important + overrides + rendering.
- **Preserve** `_expandShorthands`, `setdefault`, `mergeStyles`, user-set specific sides + shorthands.

### `CSS-SELECTORS`

- **But** simple compound + `:root` extend.
- **First** `:hover`, `:focus`, `:focus-visible`, `:focus-within`, `:active`, `:checked`, `:disabled`, `:enabled`, `:required`, `:optional`, `:valid`, `:invalid`, `:read-only`, `:read-write`, `:placeholder-shown`.
- **Then** `:first-child`, `:last-child`, `:only-child`, `:nth-child`, `:nth-last-child`, `:nth-of-type`, `:nth-last-of-type`, `:first-of-type`, `:last-of-type`, `:only-of-type`, `:empty`, `:not`, `:is`, `:where`, `:has`, `:scope`, `:dir`, `:lang`.
- **Then** ` `, `>`, `+`, `~`, attributes + `i` / `s`, `::before`, `::after`, `::selection`, `::placeholder`, `::marker`, `::first-line`, `::first-letter`, `::backdrop`.
- **Runtime** state tracking, invalidation, pseudo-element rendering + generated content if pseudo.
- **Tests** matching + non-matching + specificity + inheritance + invalidation + rendering.
- **Do not** claim pseudo-classes already supported.

### `CSS-AT-RULES`

- **But** `@font-face`, `@property`, `@scope`, `@starting-style`, `@page`, `@import`, `@namespace`, `@counter-style`, `@position-try`, `@view-transition`, `@scroll-timeline`, `@view-timeline`, `@color-profile`.
- **Focus first** `@font-face`, `@property`, `@scope`, `@starting-style`.
- **Also** `@media`, `@supports`, `@container`, `@layer`, `@keyframes` complete forms + `@container style`, scroll-state, `@layer revert-layer`, `@import layer`.
- **Tests** nested + conditions + order + specificity + invalidation + rendering.

### `CSS-MEDIA-CONTAINER`

- **But** complete `@media` features + range + `screen` / `print` + `not` / `or` + lists + `@container` + named + size + style + scroll-state + layout accuracy.
- **Renderer** GSk `syncSize`, `Root.setSize`, `Environment`, viewport, container, `@media`, `@container`.
- **Tests** matching + non-matching + resize + container resize + name + `inline-size`, `block-size`, `size`, `orientation`, `hover`, `pointer`, `prefers-*`, `@supports`, `@layer`.
- **Known** container type `size` vs `inline-size`, first layout / evaluation timing.

### `CSS-VALUES`

- **But** `calc`, `min`, `max`, `clamp`, `var`, `env`, `attr`, `toggle`, `if`, `mix`, `round`, `mod`, `rem`, `abs`, `sin`, `cos`, `tan`, `pow`, `sqrt`, `hypot`, `log`, `exp`, `fit-content`, `min-content`, `max-content`, `stretch`, intrinsic sizing, percentage / indefinite sizing, viewport / container units.
- **Unit** `px`, `%`, `em`, `rem`, `vw`, `vh`, `vmin`, `vmax`, `dvw`, `dvh`, `svw`, `svh`, `lvw`, `lvh`, `cqw`, `cqh`, `cqi`, `cqb`, `cqmin`, `cqmax`, `pt`, `pc`, `in`, `cm`, `mm`, `Q`, `ch`, `ex`, `ic`, `lh`, `rlh`, `cap`.
- **Tests** matching + clamp + nested + invalidation + inheritance + responsive.
- **Do not** accept syntax without renderer support.

### `CSS-SHORTHANDS`

- **But** `font`, `background`, `border`, `outline`, `margin`, `padding`, `inset`, `gap`, `borderWidth`, `borderColor`, `flex`, `grid`, `place`, `overflow`, `list`, `animation`, `transition`, `transform`.
- **Known `gap` done.**
- **Tests** 1–4 values, logical order, `setdefault`, specificity, important, shorthand + per-side overrides, invalid parts.

### `CSS-TYPOGRAPHY`

- **But** `font-style`, `font-variant`, `font-variant-*`, `font-stretch`, `font-kerning`, `font-feature-settings`, `font-variation-settings`, `font-optical-sizing`, `font-synthesis`, `font-palette`, `font-size-adjust`, `font-language-override`, `word-spacing`, `text-decoration-*`, `text-underline-*`, `text-wrap`, `text-wrap-style`, `text-wrap-mode`, `text-align-last`, `text-justify`, `line-break`, `hyphens`, `hyphenate-*`, `tab-size`, `letter-spacing`, `line-height`, `line-clamp`.
- **Renderer** Pango + Skia + SVG + print.
- **Tests** lines + wrapping + hyphenation + ellipsis + `hyphens=none/manual/auto`, `wordBreak`, `overflowWrap`, `whiteSpace`, `textTransform`, `letterSpacing`, `wordSpacing`.
- **Known** GSk word wrapping implemented ; hyphens auto incomplete.

### `CSS-FONT-FACE`

- **But** `@font-face`, `font-family`, `src`, `font-style`, `font-weight`, `font-stretch`, `font-display`, `unicode-range`, `font-feature-settings`, `font-variation-settings`, `ascent-override`, `descent-override`, `line-gap-override`, `size-adjust`.
- **Formats** WOFF / WOFF2, TTF / OTF, variable fonts, local / remote + embed + SVG / PDF output.
- **Tests** matching + weights + styles + ranges + fallback + rendering + licenses.

### `CSS-COLOR`

- **But** `oklch`, `oklab`, `lab`, `lch`, `color()`, `color-mix`, `relative`, `light-dark`, `color-contrast`, `currentColor`, `system-color`, `@property`, `@color-profile`.
- **Tests** conversion + clamping + hue + alpha + interpolation + `color-gamut`, `dynamic-range`, `forced-colors`, `prefers-color-scheme`.
- **Renderer** color pipeline + output + profile.
- **Known** currently hex / named / rgb / hsl / hwb + sRGB.

### `CSS-BACKGROUNDS`

- **But** `background-position`, `background-size`, `background-repeat`, `background-attachment`, `background-origin`, `background-clip`, `background-blend-mode`, `background` full, `url`, `image-set`, `cross-fade`, `paint`, `element`, `image-rendering`.
- **Tests** layers + intrinsic + repeated + fit + position + clip + print + SVG + render.

### `CSS-FILTER-EFFECTS`

- **But** `filter`, `backdrop-filter`, `backdropBlur`, `mask`, `mask-*`, `mix-blend-mode`, `isolation`, SVG filters, `drop-shadow`, `opacity`, `url`, `backdrop-filter`.
- **Known** backdrop blur not real ; Skia backdrop applies content filters.
- **Renderer** backdrop capture + recomposite + mask + layer + output + SVG.
- **Tests** content + backdrop + nested + clip + opacity + transform + scroll + output.

### `CSS-CLIP-OUTLINE-SHADOW`

- **But** `clip-path`, `mask`, `boxShadow`, `textShadow`, `outline`, `border`, `shape`, `contain`, `content-visibility`, `cornerShape`.
- **First** `clip-path path`, `clip-path url`, `shape`, `fill-rule`, `cornerShape`, `outline-style`, `outline` rendering, per-corner.
- **Tests** inset + edge + clip + transforms + shadow + overflow.

### `CSS-TRANSFORMS`

- **But** `matrix`, `matrix3d`, `translate`, `translateX`, `translateY`, `translateZ`, `translate3d`, `scale`, `scaleX`, `scaleY`, `scaleZ`, `scale3d`, `rotate`, `rotateX`, `rotateY`, `rotateZ`, `rotate3d`, `skew`, `skewX`, `skewY`, `perspective`, `perspective-origin`, `transform`, `transform-origin`, `transform-box`, `transform-style`, `backface-visibility`.
- **Known** GSk `Gsk.Transform` 2D ; Skia 2D ; `_transformMatrix`.
- **Careful** distinguish `translate` transform function in `transform` vs separate CSS `translate` property.
- **Tests** origin + percentage + nested + transform order + perspective + paint order + screenshots + SVG.

### `CSS-ANIMATIONS`

- **But** full `@keyframes`, `@starting-style`, `@scroll-timeline`, `@view-timeline`, `@position-try`, `@view-transition`, `@property`, `@layer`, `@media`, `@supports`, `@container`, `@scope`.
- **Properties** `transition`, `transition-property`, `transition-duration`, `transition-timing-function`, `transition-delay`, `transition-behavior`, `animation-name`, `animation-duration`, `animation-timing-function`, `animation-delay`, `animation-iteration-count`, `animation-direction`, `animation-fill-mode`, `animation-play-state`, `animation-composition`, `animation-timeline`, `animation-range`.
- **Known** `transitionTimingFunction`, `transitionDelay` reconnus non rendus standalone ; `AnimationSpec.playState`, `timing`, `delay`, etc. partiel.
- **Easing** `cubic-bezier`, `steps`, `linear()`, `spring`, `ease`, `ease-in`, `ease-out`, `ease-in-out`, `linear`.
- **Renderer** keyframes + discrete + transforms + color + numeric + shadows + filters + gradients + `@property`.
- **Tests** `playState`, direction, iteration, fill, delay, timing, `@keyframes`, `@media prefers-reduced-motion`, cancellation + restart + invalidation.

### `INTERACTION-TEXT-SELECTION`

- **But** rendered `Text` selection + `userSelect`, `cursor`, `caret-color`, `caret-shape`, `pointerEvents`, `touchAction`, `resize`, `overscroll`, `scrollbar`, focus + selection.
- **First GSk or Skia** choose renderer ; currently `renderSvg`, GSk showcase, Skia.
- **Requirements** `selectionStart`, `selectionEnd`, `caretIndex`, `anchor`, focus, `Pango.Layout.xy_to_index`, `index_to_pos`, `get_cursor_pos`, selection rectangles, copy / cut / paste / select all, keyboard + mouse + touch, clipboard GDK `Clipboard`, `set_text`, `read_text`, `Ctrl+A`, `Ctrl+C`, `Ctrl+X`, `Ctrl+V`, `Cmd`, IME, Unicode, wrapped lines, scroll.
- **Toga** native `TextInput`, `Label.set_selectable`, `userSelect`, OS clipboard + accessibility verification.
- **Tests** click + drag + shift + keyboard + clipboard + Unicode + wrapped + scroll + focus + rendered `Text`.

### `ACCESSIBILITY`

- **But** semantic roles, accessible name, description, label, `id`, `aria-*`, `title`, `alt`, `placeholder`, `value`, focus order, focus restore, `FocusScope`, `Dialog`, `Sheet`, keyboard, screen reader, live regions, disabled, checked, expanded, pressed, selected, invalid, required, orientation, `@media`.
- **Renderer** accessibility tree + native Toga mapping + GSk / Skia `Gtk.Accessible`, `Gtk.Widget`, roles.
- **Tests** screen reader + keyboard + contrast + reduced motion + rendered tree + form + media.

### `MEDIA-PLAYBACK`

- **But** `Video`, `Audio`, `Embed`, `Media`, `Image`, `Media`, playback, controls, streaming, MIME, captions, subtitles, posters, `src`, `base`, protocol `ruo://`.
- **Renderer** native media + `Gtk.Picture`, `Gtk.Video`, `Gtk.MediaFile`, `Gdk.Paintable`, `Embed`, `WebKit`, etc. selon décision.
- **Tests** kinds + sources + `ruo://`, traversal protection + playback + events + fallback.

---

## P2 — Parité renderer + output vectoriel / print

### `RENDER-SVG-VIEWBOX`

- **But** `renderSvg` emit root `viewBox`, `width`, `height`, `preserveAspectRatio`, `renderSvg` scalable output.
- **Currently** `renderSvg` output `<svg width height>`, no root `viewBox`.
- **Tests** external scaling + preserve aspect + render per breakpoint + no reflow + output XML.

### `RENDER-SVG-COMPLETE`

- **But** complete `renderSvg`, no accidental PNG, no `<image>`, no `renderPng`, no `renderPixels`.
- **Implemented subset** rectangles / paths / text / clip / SVG inline restoration.
- **Missing** SVG `@font-face`, filters, masks, `<pattern>`, `<symbol>`, `<use>`, `<defs>`, `<style>`, `@media`, animation, metadata, accessibility, source SVG passthrough + sanitize.
- **Tests** `Dashboard`, `examples/css_gallery`, generated screenshot + XML + `Rsvg`, vector check.
- **Do not** claim no `<image>` if source image or bitmap effect legitimately output.

### `RENDER-SVG-GSK`

- **But** `renderSvg` GSk `GtkSnapshot` render node serialization.
- **Tests** compare GSk `renderSvg` + Skia `renderSvg`.

### `RENDER-PDF`

- **But** `renderPdf`, print, PDF vector + raster fallback, page size, margins, `@page`, `@page :first`, `@margin`, `@layer`, print CSS, `@media print`, `print-color-adjust`, `forced-colors`, `color-profile`, font embed, tagging + links + outline + pagination + `orphans`, `widows`.
- **Tests** PDF XML / vector / raster check + screenshots + print + output size.

### `RENDER-OUTPUT-FORMATS`

- **But** `renderWebp`, `renderJpeg`, `renderPng`, `renderSvg`, `renderPdf`, `renderPixels`, output `scale`, `quality`, `colorSpace`, `transparent`, `background`, `metadata`, `density`.
- **Note** `renderPng` exists ; user no-PNG requirement means choose renderSvg, not remove renderPng.
- **Formats** WebP / JPEG / AVIF / PNG fallback. **WebPEG non-standard.**

### `RENDER-COLOR`

- **But** sRGB 8-bit → wide gamut + HDR + ICC + 16 / 32-bit + P3 + Rec.2020 + `oklch` + `color()`.
- **Tests** known color patches + rendered pixels + output profile + actual display + print + HDR.
- **Benchmark** color accuracy + gamut mapping + rendering intent + tone mapping.

### `RENDER-VECTOR-QUALITY`

- **But** pixel-perfect + vector parity + antialiasing + `_snap`, `renderSvg`, `renderPng`, `renderPixels`, GSk + Skia + Cairo.
- **Tests** responsive screenshots + zoom + DPR + fonts + hairlines + borders + shadows + gradients + clips + transforms + images + color.
- **Benchmark** output size + render time + memory + 4K / 8K + `renderSvg`, `renderPng`.

### `RENDER-RESPONSIVE`

- **But** renderSvg per breakpoint + root viewBox + responsive SVG + `@media`, `@container`, viewport + container + `fit-content`, `clamp`, `flex`, `grid`, images + font + reflow.
- **Tests** shrink / expand + breakpoint + container + orientation + DPR + scroll + safe area + print + screenshots.
- **Separate** vector scaling vs responsive reflow.

### `RENDER-GSK-PARITY`

- **But** fill GSk gaps : per-side border + `borderStyle`, `cornerShape`, per-corner radius, `clipPath`, `mask`, `backdropFilter`, `backdropBlur`, `filter`, `boxShadow`, `textShadow`, `letterSpacing`, `textDecoration`, `textTransform`, `whiteSpace`, `wordBreak`, `overflowWrap`, `hyphens`, `textOverflow`, `lineClamp`, `font`, `renderSvg`.
- **Known** `renderSvg` Skia only ; GSk `clipPath`, transforms, shadows, filters, gradients, scroll, outline, objectFit sous-ensemble ; backdrop blur blocked unless API.
- **Tests** per property + output + screenshots.

### `RENDER-SKIA-PARITY`

- **But** Skia rendering fields reconnus non rendus + output + transforms + CSS.
- **Tests** per property + renderPng + renderSvg + renderPixels + Cairo fallback.

### `RENDER-CAIRO-PARITY`

- **But** Cairo rendering fields + output + rendering + print + vector.
- **Output** Cairo SVG / PDF possible separately but not exposed.
- **Tests** compare Skia + Cairo + output XML + screenshots.

### `RENDER-TOGA-PARITY`

- **But** Toga native + CSS + layout + rendering + output + `userSelect`, `display`, `padding`, `borderRadius`, `boxShadow`, `backdropBlur`, `position`, `absolute`, `fixed`, `margin`, `padding`, `font`, `style`.
- **Known** Toga owns widget placement ; frames computed Ruo not exact.
- **Decision required** : choose **native Toga layout**, **custom Toga container placing Ruo frames**, **Skia custom renderer**, **GSk custom renderer**, or **drop Toga**. No arbitrary choice.
- **Tests** per OS + native + layout + accessibility + output.

### `PERFORMANCE`

- **But** rendering lightweight + quality + incremental layout + damage + cache + rendering.
- **Benchmark** CPU + GPU + memory + allocation + output + frame p99 + `renderSvg`, `renderPng`, GSk `renderPixelsIncremental`, `Root.batch`, `_styleLayoutKey`, `_PAINT_ONLY`, scroll, resize.
- **Tests** large trees + `renderSvg`, `renderPng`, GSk, Skia + Cairo + Toga + CSS gallery + showcase.
- **No** claim superiority without measured baseline.

---

## P3 — Research / niche

- CSS standard recent + experimental features inventory + version + browser compatibility + `@media`, `@container`, `@layer`, `@scope`, `@starting-style`, `@property`, `@font-face`, `@page`, `@scroll-timeline`, `@view-timeline`, `@position-try`, `@view-transition`, `@counter-style`, `@color-profile`.
- `content`, `counter`, `quotes`, `list`, `ruby`, `table`, `inline`, `multi-column`, `fragmentation`, `page`, `float`, `clear`, `vertical-align`, `writing-mode`, `direction`, `bidi`, `print`.
- `ViewTransition`, `scroll-driven`, `popover`, `dialog`, `anchor`, `top-layer`, `interest`, `invoker`, `command`.
- `paint`, `Houdini`, `CSS.registerProperty`, `CSS.register`, `CSS.worklet`, `CSS.paint`, `CSS.animation`, `CSS.element`, `CSS.parse`.
- Web rendering backend optional ; no `ruo-web` ; protocol `ruo://`.
- WASM Skia + WebGPU + Canvas output vector + raster + responsive.
- SVG optimizer + vectorization + raster trace + image conversion ; no automatic vectorization promise.
- Image quality `EXIF`, `ICC`, `AVIF`, `WebP`, `JPEG`, `PNG`, `SVG`, `PDF`, `HEIC`, `HDR`.
- Fonts, accessibility, i18n, `Unicode`, `Bidi`, `Shaping`, `Color`.
- Benchmark against browser HTML + CSS + SVG + PDF + Skia + GSk + Toga + competing renderer on same machine + version + tests.

---

## Blocked / needs decision

1. **Toga architecture** : choose native Toga layout, custom Toga container placing Ruo frames, GSk / Skia custom renderer, or drop Toga.
2. **Rendering target** : prioritize GSk vector screen, `renderSvg`, `renderPdf`, `renderPng`, `renderPixels`, print, web, HDR, P3, accessibility.
3. **CSS completeness vs renderer parity vs performance vs “beat competition”** : set acceptance matrix.
4. **Hardware / display** : HiDPI, P3, HDR, print, OS rendering + profiles if unavailable.
5. **Fonts / licenses** : choose bundled vs system vs downloaded fonts, `@font-face`, variable fonts, icons.
6. **Media** : choose native media pipeline + codecs + streaming + captions.
7. **Credentials** : no publishing / pushing alternate remotes / registry without credentials.
8. **Breaking API** : decide whether `RuoViewUrl`, `parseRuoview`, `resolveRuoview`, `Style`, `StyleSheet`, `renderPng`, `renderPixels`, `renderSvg`, `GSk` renames vs aliases. Protocol itself fixed `ruo://`.
9. **Scratch cleanup** : delete only known created `tmp/<task>` outputs, never user scratch.
10. **Research report** : previous `tmp/research` accidentally removed ; regenerate only if requested. Not required for CSS correctness unless linking research.
