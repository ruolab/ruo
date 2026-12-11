# Prochaines étapes recommandées

## État déjà fait : ne pas refaire

- `@layer`, `@container`, `@media`, `@supports`, `@keyframes`, `@layer` ordre / nested / important sous-ensemble.
- `@container` name + size + `inline-size` + `block-size`, viewport + `@media`, `@supports`, `@layer`.
- `renderSvg`, SVG output + inline SVG restoration + Dashboard verification.
- `renderPng`, `renderPixels`, `renderPixelsIncremental`, GSk, Skia, Cairo sous-ensemble.
- per-side border widths + colors, shorthands, Skia + GSk + Cairo layout + render.
- responsive row shrink test + `@media`, `flex-direction`, `gap`, `width`, `Root.setSize`.
- `gap` shorthand corrected.
- GSk word wrapping `Pango.WrapMode.WORD`, opt-in breaks.
- Toga `display`, `userSelect`.
- protocol `ruo://`.
- text editing + focus + forms + dialog + sheet + animations sous-ensemble.

Lire `memoires/CONTINUITY.md`.

## Avant toute modification

```bash
cd /home/espoir-loemba/work/python/ruo
git status --short
git diff --check
git pull --ff-only
```

**Protéger les modifications locales.** Au dernier check : `examples/showcase/dashboard.py`, `packages/ruo/src/ruo/__init__.py`. Ne pas stash / reset / checkout / clean / add-A. Ne pas reformater `.`, ne pas committer hors de ses fichiers.

## Choix suggérés

### Option A — améliorer correction renderer / CSS avec petit incrément

1. **`CSS-BORDER-STYLE`.**
   Ajouter `borderStyle` rendu + `border-*-style` per-side, `none`, `hidden`, `solid`, `dashed`, `dotted`, `double`, etc.
   **Fichiers** `style.py`, `css.py`, `layout.py`, Skia `_drawBorders`, Cairo `_drawNodeCairo`, GSk `_borders`, `renderSvg`.
   **Tests** CSS parsing + layout reservation + renderer output + per-side + shorthands + `@supports`.
   **Ne pas réutiliser** per-side widths / colors déjà livrés.

2. **`CSS-BORDER-RADIUS-PER-CORNER`.**
   Ajouter `borderTopLeftRadius`, `borderTopRightRadius`, `borderBottomLeftRadius`, `borderBottomRightRadius` + CSS aliases.
   **Tests** output per-corner + border per-side + `boxSizing`, `clip-path`, shadows.
   **Ne pas** casser `borderRadius`.

3. **`CSS-TEXT-DECORATION`.**
   Rendre `textDecorationColor`, `textDecorationStyle`, `textDecorationLine`, `textDecorationThickness`, `textUnderlineOffset`.
   **Tests** `solid`, `dotted`, `dashed`, `wavy`, `double`, `underline`, `overline`, `line-through`, `none`, color + inheritance.
   **Rester** dans renderer supporté + `renderSvg`.

4. **`CSS-FONT-STYLE-VARIANT`.**
   `font-style`, `font-variant`, `font-stretch`, `font-kerning`, `word-spacing`.
   **Tests** rendering + shaping + inheritance + renderSvg.

### Option B — rendering vectoriel propre

1. **`RENDER-SVG-VIEWBOX`.**
   Injecter `viewBox="0 0 W H"`, `width`, `height`, `preserveAspectRatio`.
   **Tests** scaling externe + preserve aspect + render per breakpoint + output XML + no `<image>` check only for no-bitmap scene.
   **Ne pas confondre** viewBox scaling avec responsive reflow.

2. **`RENDER-SVG-RESPONSIVE`.**
   Generate output per breakpoint + `@media`, `@container`, `fit-content`, `clamp`, renderSvg at sizes.
   **Tests** shrink + expand + breakpoint + output + root `viewBox`.

3. **`RENDER-SVG-FONT`.**
   `@font-face`, font embed, `@font-face`, `src`, `font-family`, `font-weight`, `font-style`, `unicode-range`.
   **Tests** same output across viewer + no reliance system fonts + output size + licenses.

4. **`RENDER-PDF`.**
   Ajouter `renderPdf`, `@page`, print CSS, `@media print`, `@page`, `@margin`, page size + margins + `@layer`, vector + raster fallback + `@font-face`.
   **Tests** PDF output + `@page`, `@media`, `@container`, `@layer`, `@supports`, `@keyframes`, `@font-face`, `@property`, `@scope`, `@starting-style`.

### Option C — selectors + pseudo-classes

1. **`CSS-SELECTORS-STATE`.**
   `:hover`, `:focus`, `:focus-visible`, `:focus-within`, `:active`, `:checked`, `:disabled`, `:enabled`, `:required`, `:optional`, `:valid`, `:invalid`, `:read-only`, `:read-write`, `:placeholder-shown`.
   **Runtime** state + invalidation + matching + tests.
2. **`CSS-SELECTORS-STRUCTURE`.**
   `:first-child`, `:last-child`, `:nth-child`, `:nth-of-type`, `:only-child`, `:empty`, `:not`, `:is`, `:where`, `:has`.
3. **`CSS-SELECTORS-COMBINATORS`.**
   ` `, `>`, `+`, `~`, attributes, `:scope`, `:root`.
4. **`CSS-PSEUDO-ELEMENTS`.**
   `::before`, `::after`, `::selection`, `::placeholder`, `::marker`, `::first-line`, `::first-letter`.
   **Ne pas** simplement accepter syntax sans renderer.

### Option D — animations complet

1. Separate `animation-*`, `transition-timing-function`, `transition-delay`, `transition-behavior`.
2. `cubic-bezier`, `steps`, `linear()`, `ease`, `ease-in`, `ease-out`, `ease-in-out`, `linear`, `spring`.
3. `@starting-style`, `@property`, `@scroll-timeline`, `@view-timeline`, `@view-transition`.
4. `@keyframes` interpolation + playState + composition + timeline + reduced motion.
5. Tests restart + cancel + reverse + fill + iteration + direction + discrete + frames + atomic commits.

### Option E — interaction + accessibility

1. Rendered `Text` selection + `userSelect`.
2. `Ctrl+A`, `Ctrl+C`, `Ctrl+X`, `Ctrl+V`, `Cmd`, clipboard + `Gtk.Clipboard`, selection range + render.
3. IME + Unicode + mouse + keyboard + scroll + wrapped lines + focus.
4. `cursor`, `caret-color`, `touchAction`, `pointerEvents`, `FocusScope`, accessibility roles + names + live + testing.
5. Comparer `Toga` native `TextInput` + rendered `Text`, GSk + Skia separately.

### Option F — color + images + typography

1. Wide gamut + HDR + ICC + `oklch`, `oklab`, `lab`, `lch`, `color()`, `color-mix`.
2. `renderWebp`, `renderJpeg`, output `scale`, `quality`, `colorSpace`, transparent + metadata. **WebP vs JPEG vs AVIF vs PNG ; no `renderPng` if no PNG output allowed ; `renderSvg` if vector output required.**
3. `srcset`, `sizes`, `picture`, `source`, `image-rendering`, `@font-face`, variable fonts.
4. `renderPng`, `renderSvg`, `renderPixels`, `renderSvg`, `renderSvg` tests + real device + print.

---

## Première session concrète proposée

```bash
# 1. Re-scan
grep -n 'borderStyle' packages/ruo/src/ruo packages/ruo-skia/src -R
grep -n 'STYLE_ALIASES' packages/ruo/src/ruo/css.py

# 2. Tests actuels
xvfb-run -a .venv/bin/python -m pytest -q
.venv/bin/python -m mypy packages tests
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
```

Puis choisir **une** tâche `task/BACKLOG`, créer branch atomique, ajouter test rouge, implémenter, vérifier, commit + push + PR + checks + merge, pull + push.

### Template test rouge

```python
def test_feature() -> None:
    sheet = stylesheetFromCss(".card { PROPERTY: VALUE; }")
    style = resolveStyleSheet(sheet, "card", viewport=Size(800, 600))
    assert getattr(style, "fieldName") == "expected"
```

Ajouter ensuite test **rendering** : pixel / XML SVG / GSk snapshot / Cairo output / Toga native, pas seulement assertion parser.

### Acceptation

```text
format OK
lint OK
mypy OK
tests OK
rendering test OK
responsive test si layout
renderSvg test si vector output
CSS @supports test si property
renderer parity table update
memoires/CSS-GAPS.md update
task/BACKLOG.md status update
CI checks OK
commit + push + PR + merge
git pull + push
```

---

## Ne pas confondre

- `renderPng` n’est pas `renderSvg`.
- `renderPixels` n’est pas rendering vectoriel.
- Renderer vectoriel n’est pas obligé SVG.
- GSk vector render nodes peuvent contenir images / bitmap effects.
- HTML browser rendering n’est pas Ruo HTML rendering.
- CSS reconnu n’est pas CSS rendu.
- `Style` champ n’est pas alias + shorthand + renderer.
- PNG source haute résolution n’est pas conversion vectorielle.
- `renderSvg` vector output + `renderSvg`, `renderPng`, `renderPixels`, `renderPixelsIncremental`, `renderSvg`.
- `@layer` livré sous-ensemble ; `@container` livré sous-ensemble ; `@keyframes` livré sous-ensemble ; `@supports` livré sous-ensemble ; `@media` livré sous-ensemble.
- `@font-face`, `@property`, `@scope`, `@starting-style`, `@page`, `@margin`, `@import`, `@namespace`, `@counter-style`, `@color-profile`, `@scroll-timeline`, `@view-timeline`, `@view-transition`, `@position-try` ne pas inventer.
- `ruo://`, pas `ruoview://`.
- `RuoViewUrl`, `parseRuoview`, `resolveRuoview`, si présents, sont noms API ; protocol reste `ruo://`.
- No AI co-author. No force push. No scratch commit. No full claim without verified checks.
