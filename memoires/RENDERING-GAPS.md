# Rendering : vectoriel, images, couleur, qualité, backends

## 1. Ce que veut dire “vectoriel”

Le rendu vectoriel conserve des formes : chemins, rectangles, ellipses, texte, gradients, transforms, clip-paths, shadows / filters lorsqu’ils peuvent rester en render nodes ou vector operations.
Le rendu vectoriel **n’est pas obligé d’être SVG**. Formats / pipelines possibles : SVG, PDF, PostScript, GSk render nodes, Skia canvas, HTML/CSS, Canvas vectoriel, WebGPU / WebGL, OpenGL, Cairo vector operations.

**Mais le final écran est en pixels.** Une scène vectorielle est re-rasterisée à la résolution écran, zoom, DPR, device scale. Qualité et netteté dépendent renderer, output resolution, antialiasing, source image, fonts, color profile, display.

**Responsive reflow ≠ simple scale.** Une SVG agrandie scale une scène déjà layoutée ; responsive HTML / Ruo recalcule layout + styles pour nouvelle taille. `renderSvg` produit pour `width`, `height` ; pas auto reflow interne. Générer per breakpoint ou adapter output SVG `viewBox`, `width`, `height`, `preserveAspectRatio`. Root `@media`, `@container`, `Root.setSize`, `@layer`, `@supports`, `clamp`, `fit-content`, `flex`, grid sont partiels.

**Ce qui peut rester vectoriel** : shapes, text, SVG inline / source, borders, gradients, clip, transforms.
**Ce qui peut être rasterisé** : PNG / JPEG / WebP / AVIF source ; SVG conversion via `_rasterSvgMarkup`, `_texture`, Skia `_loadImage`, `_renderSvg`, `_rasterSvgMarkup`, `Gdk.Texture`, `saveLayer`, blur, shadows, filters, backdrop, masks, complex compositing, animations ; output raster final.
**Ruo restoration** : `renderSvg` `_restoreInlineSvgs` remplace PNG intermédiaire pour SVG inline / file source en nested SVG, testé `Dashboard`, mais pas vectoriser images raster.

---

## 2. Renderers Ruo

| Backend | Type rendu | Sorties | État |
|---|---|---|---|
| **GSk** `ruo_skia.gsk.run`, `Painter` | GTK4 `GtkSnapshot`, vector render nodes + bitmap image components + effects | window GTK4, pixels écran ; pas SVG export | vector + raster mixed ; CSS partial ; responsive partial ; pas backdrop blur ; pas text selection complet ; scale `widget.get_scale_factor`. |
| **Skia** `SkiaBackend` | Skia Canvas → pixels / PNG / SVG | `renderPng`, `renderSvg`, `renderPixels`, `renderPixelsIncremental`, `SkiaBackend.run` | SVG + PNG + pixels ; sous-ensemble ; rendering `renderPng`, not vector-only. `renderSvg` only Skia. |
| **Skia `renderPng`** | Raster PNG | PNG bytes `scale` | output pixelated si agrandi ; `scale=2/4` pour PNG sharp mais pas vector. `scale` min 0.5. Not no-PNG. |
| **Skia `renderSvg`** | SVG | SVG bytes | vector pour contenu supporté ; pas `viewBox` racine ; pas responsive auto ; pas output PDF ; sources / effets bitmap possibles. |
| **Skia `renderPixels` / `renderPixelsIncremental`** | Premultiplied BGRA pixels | pixels + width + height ; GTK `Gdk.MemoryTexture` | pixel output, not vector ; incremental damage ; `scale`. |
| **Cairo** `_renderPngCairo`, `_drawNodeCairo` | Cairo → PNG | PNG bytes `scale` | output raster PNG ; shapes rendered vector into Cairo before output ; partial CSS. Fallback for `renderPng` if no skia. Not output SVG / PDF. Cairo `SVGCanvas` possible séparément mais pas exposé. |
| **Toga** `TogaBackend` | Widgets natifs | native OS window | not rendering vector scene ; no renderPng / renderSvg / renderPixels. `userSelect`, `display`, basic styles ; Toga placement. `_renderSvg`, `_renderSvg`, `_svgPixbuf`, `_svgMarkupPixbuf`, `_renderSvg` icons rasterize SVG icons to pixbuf. Not output vector. |
| **HTML web** | Browser DOM + CSS + vector + raster | screen / browser print / screenshot / PDF by browser | **Ruo n’a pas backend web.** En navigateur, HTML rendering n’est pas PNG, mais mixed vector / raster + rasterized frame. Full HTML rendering ≠ Ruo HTML rendering. |
| **GSk output** | scene render nodes | GTK rendering | no `renderPng`, no renderSvg ; `RUO_SCREENSHOT` concerne `SkiaBackend.run`, pas GSk `run`. |

**Important correction :** `renderPng` n’est pas rendering PNG source only ; it rasterizes a vector Ruo scene to PNG. But it **is output PNG**. If requirement says no PNG, choose GSk or `renderSvg`, while accepting any source-image raster content. `renderSvg` doesn’t prove all output vector if Skia emits `<image>` or bitmap effects. `renderSvg` doesn’t produce PNG file.

---

## 3. `renderSvg` details

```python
svg: bytes = backend.renderSvg(rootNode, width, height)
```

- `SkiaBackend.renderSvg`, no `scale`, no `renderPng`.
- Requires `skia-python`.
- `skia.SVGCanvas.Make(skia.Rect.MakeWH(width, height), stream)`.
- `DynamicMemoryWStream`, `copyTo`, `flush`, `bytesWritten`, canvas `flush`, `del canvas`, `stream.flush`, cleanup.
- Reuses `_drawNode`, `_drawDocumentScrollbarSkia`, scroll `_paintScroll=(0,0)`, `_scale=1`, `_lastViewport`.
- `_renderSvg` scratch not conflict.
- `_restoreInlineSvgs`.
- `_tagAttr`.
- Source inline SVG `<svg...>...</svg>`, source SVG `.svg` read.
- Original source can contain `fill`, `stroke`, `stroke-width`, `viewBox`, `xmlns`, `x`, `y`, `width`, `height`, `id`, etc.; `x`, `y`, `id`, `width`, `height`, conflicts removed on nested root ; `viewBox`, `fill`, `stroke`, `stroke-width`, attrs preserved. `id` reassigned `img_N`, original `id` stripped.
- Skia `img_N`, `<defs>`, `<use>`, `<clipPath>`, `cl_N`, output valid XML tested.
- Original `Dashboard` : `Image` nodes 13 inline SVG ; output no `<image>`, no embedded `data:image/png`, `data:image/*`; output vector + 82 `<text>`. `Dashboard` uses inline SVG icons, no requirement source path.
- No conversion PNG / JPEG / WebP / AVIF source to SVG.
- No output `renderSvg` if `skia is None` ; error `SVG rendering requires skia-python`.
- `renderSvg` output `<svg width height>`, not automatic `viewBox`. Add `viewBox="0 0 W H"` manually or implement in renderer. `preserveAspectRatio`, responsive output not added.
- **Output bounds.** Skia `SVGCanvas` culls output outside `width`,`height`. `renderSvg(width,height)` renders only content inside output bounds, not automatically `root.contentSize`. Full document `renderSvg(width, int(root.contentSize.height))`, `renderSvg(width, int(root.contentSize.width))`, `viewBox`, output `width`,`height`, scroll reset. Responsive render per breakpoint separate.
- **`_SvgCanvas`.** `saveLayer`→`save`, no output drop inside layer for base vector content. No opacity groups / blur / filters / shadows compositing guarantee. `renderSvg`, `renderPng`, `renderPixels` distinct. Source PNG / JPEG / WebP not vectorized. Root minHeight + overflow not renderSvg root injection.
- `renderSvg` output uses `<text>` where Skia emits it ; font embedding not added. Viewer fonts + `@font-face` not included.
- Output scene rendered at `width`,`height`, render per size for responsive. `@media`, `@container` evaluated at render time for current Ruo scene ; they don’t make output SVG responsive unless output SVG itself has CSS `@media`, which renderSvg doesn’t inject.
- `renderSvg` not animated SVG output.
- `renderSvg` not accessibility output full ; text may remain `<text>`, structure not guaranteed `<title>`, `<desc>`, `<metadata>`, `aria`.
- `renderSvg` + `renderPng` outputs can coexist ; don’t use renderPng if vector output required. `renderPng` + `renderSvg` test separate.
- `renderSvg` final output `tmp/showcase-render/showcase-vector.svg` test artifact not committed.

**Output `renderSvg` no PNG test** verifies raw doesn’t start with PNG signature, no `<image>`, no `data:image/png`, no `data:image/*`. Simple test checks `<path` / `<rect`, `id`, `viewBox`, `stroke`, `stroke-width`, `<text`. Separate test checks `renderSvg` simple shape output.

---

## 4. Vector rendering : avantages

- Netteté responsive / zoom pour contenu vectoriel.
- Re-render sharp at screen DPI, HiDPI, print, any output resolution.
- Re-render at breakpoint + size instead of scaling low-res bitmap.
- Smaller output possible for simple vector content.
- Editable shapes, strokes, fills, transforms, layers.
- `SVG` reusable + diff + style overrides if not converted to `<image>`.
- Shared scene + renderer reuse.
- Fonts + text preserved if output `<text>`.
- `@media`, `@container`, `@layer`, `@supports`, `@keyframes`, `@property`, etc. possible if renderer implements + tests.
- Better responsive + accessibility possible if renderer preserves semantic structure + hooks.
- No need PNG-pixel pipeline for vector content.
- CSS source-vector icons shown correctly if not accidentally `_rasterSvgMarkup`.

**Tradeoffs** : complex scenes output heavy XML / render nodes ; filters / blur / shadows / images can require bitmap ; vectorization can cost CPU ; fonts + profiles + HDR + full CSS + accessibility remain.

---

## 5. Image formats, source quality

### Currently source image loading

- Skia `_loadImage`, `skia.Image.MakeFromEncoded`, `_rasterSvgMarkup`, `_renderPngCairo`, `_renderSvg`, `_svgPixbuf`, `_svgMarkupPixbuf`, `_renderSvg`, `_loadImage`, `_rasterSvgMarkup`, `_svgIntrinsicSize`, `_objectFitRect`, `_objectPosition`.
- `Image`, `_image`, `renderPng`, `renderSvg`, `renderPixels`.
- `Image` rendering + `objectFit`, `objectPosition`, `render` scale, frame target.
- GSk `_image`, `_texture`, `Gdk.Texture`, `Gdk.pixbuf_get_from_surface`, `Gdk.MemoryTexture`, SVG `Rsvg`.
- Toga `_applyImage`, `_svgPixbuf`, `_svgMarkupPixbuf`, `_renderSvg`, `_svgHandle`, `_renderSvg`, `Image`.
- SVG inline restoration in `renderSvg`.

### Formats

**Vector** : SVG. Potential PDF source not implemented.
**Raster source** : PNG, JPEG, GIF, WebP, AVIF, BMP, TIFF, etc. only if Skia / GTK / platform / Toga codec installed ; not all guaranteed. PNG and JPEG baseline. `WebP`, `JPEG`, `AVIF`, `PNG`, `SVG`. **WebPEG not a standard format ; intended likely `WebP`, `JPEG`, `WebP`, `AVIF`, `PNG`, `SVG`.**

**Output** : SVG `renderSvg`; PNG `renderPng`, `_renderPngCairo`, `renderPng`, `renderPixels`; pixels `renderPixels`, `renderPixelsIncremental`. No output `renderWebp`, `renderJpeg`, `renderPng` high-bit, `renderPdf`, `renderSvg` GSk / Cairo / Toga. No automatic WebP output. `renderPng(scale=4)` output PNG high resolution not WebP.

**Quality requirements not currently satisfied** :

- no guarantee source upscaling improves image quality ;
- no guarantee image-rendering property (`auto`, `smooth`, `crisp-edges`, `pixelated`, `high-quality`) ;
- no guarantee `srcset`, `sizes`, `picture`, `source`, responsive images, art direction ;
- no guarantee `renderSvg` responsive `viewBox`, per breakpoint output, `@media`, `@container` inside output SVG ;
- no guarantee original `viewBox`, `preserveAspectRatio`, `fill`, `stroke`, `style`, `class`, `id`, `x`, `y`, `width`, `height` all preserved except tested subset ; `_restoreInlineSvgs` removes conflicts, preserves core tested attrs, but not full XML passthrough ;
- no guarantee `<defs>`, `<symbol>`, `<use>`, `<g>`, `<path>`, `<circle>`, `<rect>`, `<ellipse>`, `<line>`, `<polygon>`, `<polyline>`, `<text>`, `<tspan>`, `<image>`, `<style>`, `<animate>`, `<filter>`, `<mask>`, `<pattern>`, `<marker>`, `<foreignObject>`, `<clipPath>`, `<linearGradient>`, `<radialGradient>`, `<stop>`, `<title>`, `<desc>`, `<metadata>`, `<a>`, `<switch>`, `<set>`, `<animateTransform>`, `<animateMotion>`, `<cursor>`, `<font>`, `<font-face>`, `<glyph>`, `<missing-glyph>`, `<hkern>`, `<vkern>`, `<altGlyph>`, `<textPath>`, `<tref>`, `<color-profile>`, `<cursor>`, `<view>`, `<script>`, `<handler>`, `<listener>`, `<solidColor>`, `<mesh>`, `<fe*>` full preservation.

---

## 6. Color rendering

**Currently** `_parseCssColor`, `_NAMED_COLORS`, `_colorText`, `_component`, `_colorArgs`, `_hslToRgb`, `_hwbToRgb`, `_parseColor`, `_parseCssColor`, `_cairoColor`, `_skColor`, `_gradientColorAt`, `_applyColorMatrix`, `_filterMatrix`, `_tiledStops`, `_interpolate`.

**Supported syntax** : CSS named, hex, `rgb`, `rgba`, `hsl`, `hsla`, `hwb`, alpha ; sRGB. **No `oklch`, `oklab`, `lab`, `lch`, `color()`, `color-mix`, `relative`, `light-dark`, wide gamut, HDR.**

**Output** : Skia `skia.Color`, 8-bit sRGB ; Cairo `set_source_rgba`, sRGB ; GSk `Gdk.RGBA`, GTK output color management perhaps possible at platform but not exposed by Ruo ; SVG output no ICC profile guarantee.

**Missing** :

```text
16-bit integer / 32-bit float output
scRGB / sRGB-linear / P3 / Display P3 / A98-RGB / ProPhoto-RGB / Rec.2020 / XYZ
ICC profile embedding / rendering intent
HDR (PQ / HLG / SDR tone mapping / EDR / HDR10 / Dolby Vision)
CSS Color Level 4 / 5 / 6
dynamic-range / color-gamut / prefers-contrast
forced-colors / accent-color / color-scheme
```

**Quality comparison** requires test on actual output + monitor + profile + browser + Skia + GTK + print. A claim “superior competition” cannot come from implementation list alone.

---

## 7. Text rendering + fonts

**Present** : Pango GSk, Skia `_font`, `_family`, `_drawText`, `_drawTextInput`, `_textLines`, `_transformText`, `_splitWord`, `_ellipsize`, `_wrap`, letter spacing sous-ensemble, font weight / family / size, `lineHeight`, `textAlign`, `textTransform`, `textOverflow`, `lineClamp`, `hyphens` partial, `wordBreak`, `overflowWrap`, `whiteSpace`, shadows sous-ensemble. `renderSvg` `<text>`.

**Missing / incomplete** : `@font-face`, `@font-feature-values`, `@font-palette-values`, variable fonts, `font-style`, `font-variant`, `font-stretch`, `font-kerning`, `font-feature-settings`, `font-variation-settings`, `font-optical-sizing`, `font-synthesis`, `font-palette`, `font-size-adjust`, `font-language-override`, `font-rendering`, `text-rendering`, `word-spacing`, `text-wrap`, `text-wrap-style`, `text-wrap-mode`, `hyphens=auto`, `hyphens=manual`, `hyphenate-*`, `line-break`, `word-break`, `overflow-wrap`, `text-justify`, `text-align-last`, `hanging-punctuation`, `tab-size`, `white-space-collapse`, `text-overflow`, `line-clamp`, `max-lines`, `block-ellipsis`, `continue`, `orphans`, `widows`, `page`, `print`, `vertical-align`, `direction`, `writing-mode`, `bidi`, `unicode`, `lang`, `hyphenation dictionaries`, `shaping`, `ligatures`, `kerning`, `OpenType`, `COLR`, `CBDT`, `SVG fonts`, `WOFF`, `WOFF2`, `TTF`, `OTF`, `system fonts`, `font embedding`, `fallback`, `font metrics`, `ascent`, `descent`, `line gap`, `baseline`, `x-height`, `cap-height`, `ch`, `ex`, `ic`, `lh`, `rlh`, `em`, `rem`, `cap`, `ch`, `ex`, `ic`, `lh`, `vh`, `vw`, `vmin`, `vmax`, `cqw`, `cqh`, `cqi`, `cqb`, `cqmin`, `cqmax`, `dvw`, `dvh`, `svw`, `svh`, `lvw`, `lvh`.

**We previously tested** no `-` added by Ruo wrapping ; existing `-`, soft hyphen, explicit breaks semantics incomplete. `hyphens=none`, `hyphens=auto`, `hyphens=manual`, `wordBreak`, `overflowWrap`, `whiteSpace`, `textWrap` need exact matrix.

---

## 8. Effects / filters / shadows / clip / mask

**Present subset** : `boxShadow`, inset shadows, `textShadow`, `filter`, `backdropFilter`, `backdropBlur`, `_parseFilters`, `_parseShadows`, `_parseGradient`, `_paintGradientCairo`, `_paintGradient`, `_applyColorMatrix`, `_filterMatrix`, `_dropShadow`, `drop-shadow`, `blur`, `brightness`, `contrast`, `grayscale`, `hue-rotate`, `invert`, `saturate`, `sepia`, `drop-shadow`, `_parseClipPath`, `_clipPathSkia`, `_clipPathCairo`, `clipPath`, `outline`, `transform`, `opacity`, `borderRadius`.

**Missing / incomplete** : real `backdrop-filter`, `backdrop-blur`, `mask`, `mask-*`, `mix-blend-mode`, `background-blend-mode`, `isolation`, `filter:url`, `filter:opacity`, SVG filters, `drop-shadow` combinations, shadow layers + color space, `box-shadow` `spread`, `inset`, `offset`, `blur`, `currentColor`, `text-shadow`, `clip-path` `path`, `url`, `shape`, `fill-rule`, `shape-outside`, `shape-margin`, `shape-image-threshold`, `contain`, `content-visibility`, `will-change`, `transform-style`, `backface-visibility`.

**GSk backdrop blur blocked** : `GtkSnapshot` n’expose pas d’API backdrop snapshot ; `push_blur` blurs element content, not backdrop. Need render-to-texture backdrop capture + recomposite or GTK API, not simple `push_blur`.

**Renderer rendering pipeline** can silently rasterize vector effects ; `renderSvg` can emit `<image>` bitmap for effects even if base scene vector.

---

## 9. Animations + rendering

**Present** : `AnimationSpec`, `_parseAnimation`, `Keyframes`, `Keyframe`, `@keyframes`, `_CssAnimation`, `_startTransitions`, `_canAnimate`, `_interpolate`, `_easing`, `_ease`, `_lerpMatrix`, `_invert`, `_multiply`, `_applyColorMatrix`, transform interpolation sous-ensemble, `@media prefers-reduced-motion`, atomic frame commits + invalidation + `hasAnimations`, `advanceAnimations`.

**Missing** : full CSS animation / transition property list, `@starting-style`, `@scroll-timeline`, `@view-timeline`, `@position-try`, `@view-transition`, `@property`, `@keyframes` full interpolation, `animation-*`, `transition-*`, `animation-composition`, `animation-play-state`, `animation-timeline`, `animation-range`, `animation-direction`, `animation-fill-mode`, `animation-iteration-count`, `animation-timing-function`, `animation-delay`, `animation-name`, `animation-duration`, `animation-composition`, easings `cubic-bezier`, `steps`, `linear()`, `spring`, `scroll`, `view`, `CSS.registerProperty`, Web Animations API, discrete animations, `@keyframes` + `@layer`, `@container`, `@supports`, `@media`, `@scope`, `@property`, `@font-face`, `@starting-style`, `@scroll-timeline`, `@view-timeline`, `@position-try`, `@view-transition`.

**SVG output** `renderSvg` outputs static SVG ; no SVG animation export. **Print** no print rendering complete.

---

## 10. Interaction + accessibility

**Present** : `_hit`, hit testing, hover, press, focus, `FocusScope`, `Dialog`, `Sheet`, focus trap, focus restore, `Tab`, `Shift+Tab`, `Escape`, `Enter`, `Space`, `Delete`, `Backspace`, arrows, Home / End, PageUp / PageDown, forms, onSubmit, `cursor`, `pointerEvents`, `userSelect` Toga, text input caret + basic editing Skia, simple text input GSk, `@media hover`, `@media pointer`, `prefers-reduced-motion`.

**GSk rendered `Text` selection implémenté sous-ensemble** : `_renderedText`, `_textSelectable`, `_textLayout`, `_textIndexAt`, `_selectionRects`, `_wordRange`, `_charToByte`, `_byteToChar`. Sélection rendu `Text`, `user-select`, clic, `Shift` + clic, `Ctrl+A`, `Ctrl+C`, `Cmd` equivalents, clipboard `Gdk.Display.get_clipboard().set_text`, `Shift` + arrows, `Shift+Home`, `Shift+End`, `Home`, `End`, `Escape`, double-clic mot. Unicode helper tests. Mouse-drag selection **non**. **Missing / incomplete** : rendered `Text` selection in **Skia**, `Ctrl+X`, `Ctrl+V`, cut / paste rendered text, `Ctrl` / `Cmd` word movement / selection, `Delete`, `Backspace`, `Insert`, `F1`, `F2`, multi-line `TextInput`, rich text, `Gtk.EventControllerIM`, IME, accessibility `role`, `aria`, `label`, `labelledby`, `describedby`, `title`, `alt`, `screen reader`, `live`, `announce`, `focus-visible`, `hover`, `active`, `checked`, `disabled`, `required`, `invalid`, `valid`, `placeholder`, `value`, `selected`, `expanded`, `pressed`, `current`, `hidden`, `inert`, `scroll`, `popover`, `dialog`, `sheet`, `tooltip`, `menu`, `list`, `tree`, `grid`, `slider`, `switch`, `tab`, `accordion`, `combobox`, `autocomplete`, `keyboard`, `mouse`, `touch`, `pen`, `gamepad`, `voice`, `switch`, `reduced-motion`, `forced-colors`, `high-contrast`.

**Toga** native widgets may provide native `TextInput` selection / clipboard / IME / accessibility, but Ruo does not implement all and does not map `userSelect` full. **GSk** rendered `Text` selection + `userSelect`, not `Ctrl+X`, `Ctrl+V`, mouse-drag. **Skia** `userSelect` recognized + inherited + `renderSvg` unaffected ; rendered `Text` not selectable.

---

## 11. Media

**Present** : `Video`, `Audio`, `Embed`, `Media`, `Image`, `Media`, `mediaKind`, `Video`, `Audio`, `Embed`, `Media`, `RuoViewUrl`, `parseRuoview`, `resolveRuoview`, `ruo://`.

**Protocol correction** : `ruoview://` → `ruo://`. Scheme `ruo`. Do not use `ruoview://`. API names can retain `RuoViewUrl` / `parseRuoview` / `resolveRuoview`, but no `ruoview` protocol.

**Missing** : actual `Video`, `Audio`, `Embed`, `Media` playback, playback controls, streaming, audio, captions, subtitles, posters, MIME types, `srcset`, `sources`, codecs, keyboard / accessibility, `Embed` sandboxing, `renderPng` output, printing, full `Image` formats, SVG full, `@font-face`.

---

## 12. Rendering performance / lightweight

**Existing** : incremental layout, damage repaint, `renderPixelsIncremental`, caches, `_imageCache`, `_textCache`, `_intrinsicCache`, `_minContentCache`, `_measureCache`, atomic `Root.batch`, frame scheduling, `_styleLayoutKey`, `_PAINT_ONLY_STYLE_FIELDS`, render invalidation, `_renderSvg`, damage, `Root`, `SkiaBackend`.

**Missing verification** : CPU / GPU time, frame p99, memory RSS, output size, allocation, layout reflow cost, paint cost, scene complexity, image memory, SVG output size, font cache, `renderSvg` output size, 4K / 8K, scroll, resize, DPR, large trees, CSS cascade cost, hit testing, render cache invalidation.

**Quality + lightweight** must be benchmarked, not inferred from vector output. Simple SVG can be lightweight ; complex scenes can contain embedded bitmap / huge XML. High-quality image output + full CSS + responsive + HDR + print + accessibility + performance are separate acceptance criteria.

**Competition** cannot be claimed without benchmark + screenshot / pixel / vector diff + feature matrix + rendering test matrix + color tests + typography + accessibility + performance + real apps.

---

## 13. Concrete rendering tasks

1. `renderSvg` emit root `viewBox`, `width`, `height`, `preserveAspectRatio`; test scaling + responsive per breakpoint.
2. `renderSvg` output `@font-face`, embed fonts or test system fonts + `@font-face`.
3. `renderSvg` full SVG passthrough + XML sanitization + `<image>` source handling + inline SVG + vectorization policy + image size.
4. `renderPdf`, `renderWebp`, `renderJpeg`, `renderPng`, `renderSvg`, `renderPixels`, `renderSvg`, output options `scale`, `colorProfile`, `transparent`, `background`, `quality`, `metadata`, `density`, `colorSpace`.
5. Skia color pipeline wide gamut + HDR + ICC + 16/32 bit.
6. GSk output `GtkSnapshot` serialization / `GskRenderNode` export + SVG / PDF if available.
7. GSk backdrop blur backdrop capture.
8. Renderer parity table generated + tests per property + screenshots + CSS gallery.
9. Rendered output `renderSvg`, `renderPng`, `renderPixels`, GSk screenshot + responsive screenshots per breakpoint + HiDPI + dark + color + fonts + print.
10. CSS gallery `examples/css_gallery`, `examples/showcase`, `Dashboard`, test `renderSvg`, `renderPng`, `renderSvg`, responsive screenshots.
11. No accidental `_rasterSvgMarkup`, no `renderPng` when vector output requested, no upscaling raster as vector claim, no `<image>` check only simplistic when `<image>` legitimate raster.
12. Benchmark + optimization + cache bounds + memory + output + resource cleanup.
