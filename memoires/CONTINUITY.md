# Continuité Ruo

## 1. Reprendre le travail

```bash
cd /home/espoir-loemba/work/python/ruo

# Ne pas effacer les changements présents
git status --short
git diff --check

# Recevoir les changements vérifiés, sans écraser les changements locaux
git pull --ff-only

# Environnement projet
source .venv/bin/activate
```

Si `git pull --ff-only` échoue parce que des changements locaux sont présents, inventorier ces changements ; ne pas `stash`, `reset`, `checkout --`, ni `clean`. Sauvegarder / comparer les diffs utilisateur avant toute action.

**Working directory tests :** `/home/espoir-loemba/work/python/ruo`.
**Python :** `.venv/bin/python`, pas `python`.
**Projet :** Ruo, pas HTML / CSS embedded.
**Renderer par défaut showcase :** `examples/showcase/main.py` appelle `ruo_skia.gsk.run`.
**Protocole :** `ruo://`. Ne pas remplacer ni documenter `ruoview://`.
**Compatibilité API :** `RuoViewUrl`, `parseRuoview`, `resolveRuoview` existent sous ces noms, mais leur scheme est `ruo`. Ne pas renommer sans audit.

## 2. Ce qui est déjà livré

### Fondations Ruo

- Core UI Ruo, pas HTML.
- `View`, `Text`, `Button`, `TextInput`, `Image`, `Video`, `Audio`, `Embed`, `Media`, `Form`, `Dialog`, `Sheet`, `FocusScope`, etc.
- Composants async.
- `Text`, `Button`, `TextInput` variantes sous-ensemble.
- `Style` typed + `StyleSheet`.
- `stylesheetFromCss` + `resolveStyleSheet`.
- inline styles + external CSS `Root(styles=...)`.
- Simple selectors + `:root`, classes, tags, ids, multiple classes ; pas combinateurs complets.
- CSS aliases + shorthands sous-ensemble.
- Variables CSS + `var(..., fallback)` sous-ensemble.
- Inheritance pour propriétés marquées.
- `@media`, `@supports`, `@keyframes`, `@container`, `@layer` sous-ensemble.
- `@media` viewport, orientation, `hover`, `pointer`, `any-hover`, `any-pointer`, `prefers-color-scheme`, `prefers-reduced-motion`, etc. environnement passé.
- `Environment`, viewport, responsive `Root.setSize`.
- Container queries : taille + name + inline / block sous-ensemble, premier layout connu.
- Flex row / column / reverse / wrap, `order`, `gap`, `align*`, `justify*`, `flex`, `flexGrow`, `flexShrink`, `flexBasis`, `min/max`, `fit-content`, `min-content`, `max-content`, `calc`, `min`, `max`, `clamp`, viewport / container units, `aspectRatio`, `boxSizing`.
- Grid : `gridTemplateColumns`, `gridTemplateRows`, `gridAutoFlow`, gap etc. sous-ensemble.
- Block, `position`, `inset`, `top`, `right`, `bottom`, `left`, `zIndex`, `overflow`, scroll, scrollbars, `scrollSnap`, `sticky`, `fixed`, `absolute`.
- Box model vérifié : `margin`, `padding`, `gap`, `border`, per-side, `boxSizing`, flex parent / children.
- Per-side border widths + colors ajoutés : `borderTopWidth`, `borderRightWidth`, `borderBottomWidth`, `borderLeftWidth`, `borderTopColor`, `borderRightColor`, `borderBottomColor`, `borderLeftColor`, `border-width`, `border-color`, shorthands multi-valeurs. Rendu Skia + Cairo + GSk ; Toga non.
- Uniform `borderWidth`, `borderColor`, `borderRadius`, `borderStyle` reconnus sous-ensemble ; `borderStyle` pas rendu. Voir `CSS-GAPS`.
- Backgrounds : `backgroundColor`, `backgroundImage`, gradients `linear`, `radial`, `conic`, `repeating`, gradient stops sous-ensemble.
- `color`, `opacity`, shadows, `boxShadow`, inset shadows, `clipPath`, `outline`, transforms, `transformOrigin`, `translate`, `scale`, `rotate`, `skew`, filters, `drop-shadow`, color matrix sous-ensemble.
- `transform` GSk affine complet 2D ; pas 3D.
- `objectFit`, `objectPosition`, `Image`, media placeholders.
- `cursor`, `pointerEvents`, `visibility`, `userSelect`, `wordBreak`, `overflowWrap`, `hyphens`, `whiteSpace`, `textTransform`, `textOverflow`, `lineClamp`, `textDecorationLine`, `letterSpacing`, `textIndent`, `lineHeight`, `fontFamily`, `fontSize`, `fontWeight`, `textAlign`, `textShadow`, etc. sous-ensemble.
- `userSelect` **sélection rendu `Text` par défaut dans GSk**, sauf `user-select="none"`. Clic + `Shift` + clic + double-clic mot + flèches + `Shift` + flèches + `Home` / `End` + `Ctrl/Cmd+A`, `Ctrl/Cmd+C`, `Escape`. Rendu `_selectionRects` Pango + conversion UTF-8. `auto` / `text` / `all` / `contain`, `none`. `userSelect="all"` sur clic select all. **Pas** mouse-drag, cut / paste, `Ctrl+X`, `Ctrl+V`, IME, contexte menu, accessibility complet. Toga `Label.set_selectable`. Skia rendered `Text` pas encore sélection.
- `user-select` Toga mapping vers `Gtk.Label.set_selectable` ; autres backends incomplets.
- Text wrapping GSk `Pango.WrapMode.WORD` + `_pangoWrapMode`.
- Motion : transitions + `@keyframes` + animation shorthand, durations, properties, timing, direction, fill, iteration, `playState` sous-ensemble ; verifier détails avant promettre.
- Atomic Root `batch`, hooks `useState`, `useSignal`, `createSignal`, frame scheduling, incremental layout, damage repaint, caches.
- **Root HTML-body-like `_applyLayout`.** Un seul top-level element sans `height` + sans `minHeight` reçoit `minHeight="100dvh"`. `minHeight`, `height`, `overflow`, `overflowX`, `overflowY` explicites sont préservés. Si rien n’est explicite, `overflowX`, `overflowY` `"auto"`. Contenu > viewport `scrollX` / `scrollY`, contenu > parent `scrollX`, `overflowX`. `dvh`, `100dvh`, responsive window enlarge / shrink `Root.setSize`. Pas `setFrame` renderer séparé. `renderSvg` n’injecte pas ces styles lui-même.

### Rendering

- **GSk** : `ruo_skia.gsk.run`, GTK4 `GtkSnapshot`, vector render nodes + raster images mixed, HiDPI `scale`, scroll, transforms, shadows, filters, gradients, scrollbars, object fit, text Pango, per-side border, responsive. Pas SVG export GSk. Pas backdrop blur GSk.
- **Skia** : `SkiaBackend`, `renderPng`, `renderSvg`, `renderPixels`, `renderPixelsIncremental`, `SkiaBackend.run`. Full pixel / PNG outputs + vector SVG sous-ensemble.
- **`renderSvg`** : output SVG. Reutilise `_drawNode`, scrollbars. Inline SVG restauration en nested SVG. `id`, attrs, `viewBox`, `fill`, `stroke`, `stroke-width`, placement, dimensions preservés pour inline SVG testé. No PNG. Ne pas confondre output SVG avec CSS complet.
- **`_SvgCanvas`.** Adapter renderSvg `saveLayer`→`save`, car raw Skia `SVGCanvas` droppe contenu dans `saveLayer`. Skia `SVGCanvas` **culls output outside `width`,`height` output bounds**. `renderSvg(width,height)` n’exporte pas automatiquement `root.contentSize`. Pour document complet : `renderSvg(width, int(root.contentSize.height))`, ajuste `width`,`height`, `viewBox`, scroll reset si besoin. Largeur contenu ajuster `width`. `renderSvg` ne render que contenu dans output viewport / bounds. Ce n’est pas `renderPng`, `renderPixels`. Opacity groups, blur, shadows, filters, backdrop peuvent rester incomplets / bitmap. Source PNG / JPEG / WebP restent `<image>` raster.
- **`renderSvg` output root** `<svg width height>`, pas `viewBox` automatique. Pas `renderSvg` GSk / Cairo / Toga.
- **Cairo** : `_renderPngCairo`, `_drawNodeCairo`, PNG, `_paintGradientCairo`, `_roundedRect`, `_clipPathCairo`, shadows, per-side border etc. Pas output SVG / PDF. Parité incomplète.
- **Toga** : widgets natifs, `View`, `Text`, `TextInput`, `Button`, `Image`, `display`, `position`, layout basic, `userSelect`. Layout Ruo frames pas exact. CSS rendering incomplet. Toga 0.6 padding non supporté, shadows / borderRadius / backdropBlur / boxShadow etc. non mappés. Toga GTK3 par défaut, `TOGA_GTK=4` si installé.
- **PNG** : `renderPng`, `renderPng(scale=2/4)`. Raster output, pas vector. `renderPng` ne satisfait pas demande no-PNG.
- **Pixels** : `renderPixels`, `renderPixelsIncremental`. Premultiplied BGRA, `Gdk.MemoryTexture`. Pas output vectoriel.
- **SVG** : `renderSvg`, sources SVG sous-ensemble, pas `renderSvg` GSk / Cairo / Toga. Pas conversion automatique images raster en SVG.
- **PDF** : pas implémenté.
- **Web** : pas rendering web. Pas `ruo-web`. Un output SVG / PNG peut être affiché web mais pas rendu par un renderer web Ruo.

### Showcase `examples/showcase`

- `Dashboard` user-modified **non touché**.
- `examples/showcase/component/ui/` : `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter`, `CardAction`, `Button`, `buttonVariants`, `Badge`, `badgeVariants`, `Input`, `Label`.
- `examples/showcase/component/example.py` : `ComponentGallery`.
- `examples/showcase/utils/` : `cn`, `clsx`, `twMerge`, `mergeClasses`, `ClassValue`, `renderChildren`, `tailwindCss`.
- `@layer`, `@media`, `@supports`-compatible syntax non ajouté inutilement, utility classes Tailwind CSS sous-ensemble généré (`flex`, `grid`, `p-*`, `m-*`, `gap`, `w/h`, `min/max`, `rounded`, `border`, `bg`, `text`, `font`, `shadow`, `overflow`, `transition`, `duration`, etc.), pas Tailwind complet ni shadcn complet. Pseudo-classes `hover`, `focus`, `active`, `disabled`, `dark`, responsive `md`, `sm`, `@container`, `asChild`, `Slot`, `cva`, Radix non ajoutés.
- Scrollbars Skia + Cairo + GSk **visibles + thin 4 px par défaut**, `#71717B`, track `.12`, thumb `.55`, horizontale + verticale, document + scrollable containers, clair + sombre.
- Scrollbar customization rendue : `scrollbarWidth` (`thin`, `auto`, `none`, px, numérique), `scrollbarColor` (`thumb track`), `scrollbarThumbColor`, `scrollbarTrackColor`, `scrollbarRadius`. `scrollbarGutter` est parsé mais non appliqué au layout. `scrollbarStyle` n'existe pas.
- `ruo add` / `ruo remove` : registry shadcn-style (`button`, `card`, `badge`, `input`, `label`, `form`, `link`, `canvas`, `scene`, `utils`, `cva`, `tailwind`, `styles`), dépendances internes récursives, `--force`, `--no-deps`, `--dry-run`, `--cwd`; fichiers existants préservés sauf `--force`; `remove` refuse un fichier modifié sans `--force`.
- Primitives : `Link`, `Input` (alias `TextInput`), `Label`, `Form`, `Canvas` (commandes vectorielles → SVG inline), `Scene` (projection 3D minimale : cube, sphere, mesh, triangle, line, point).
- `Media` : `sources`, `srcset`, `type`, `poster`, `tracks`, `captions`, `subtitles`, `sandbox`, `allow`, `loading`, `srcDoc`, `renderer`; `registerMediaRenderer`, `registerMediaPlugin`, `unregisterMediaRenderer`, `listMediaRenderers`, `MediaRendererPlugin`. Plugins custom possibles pour `docx`, `xlsx`, `pptx`, `m3u`, `m3u8`, `iptv` etc. Pas de lecture native DOCX/XLSX/PPTX/IPTV ni streaming intégrés, pas de `WebView` GTK4.
- `Text` peut contenir d'autres `Text` (paragraphe + span-like) et peindre `backgroundColor`, `borderRadius`, `padding` comme un `View`; les enfants texte bruts doivent être dans `Text`.
- `@apply` simple (utilities du même stylesheet) implémenté. `@tailwind`, `@theme`, `@plugin`, `@utility`, `@variant`, `@custom-variant` ne sont pas implémentés.
- `minWidth` racine comme `minHeight` : `100dvw` par défaut, `dvw` supporté, valeurs explicites `minWidth`, `minHeight`, `overflowX`, `overflowY` préservées.
- GSk : caret `Input` clignotant (`_caret`, `_caretIndex`, timer GLib), wrap `Acme Inc` corrigé en largeur naturelle.
- `cornerShape` (`round`, `squircle`, `square`, `bevel`, `scoop`, `notch`, `superellipse()`) existe dans `Style` / CSS alias `corner-shape` et est rendu Skia + Cairo ; shorthand 1-4 valeurs ; pas GSk / Toga.
- `examples/showcase/style.css` : vars `:root`, `@layer`, `@media`, `@supports`-compatible syntax non ajouté inutilement, card / header / title / description / content / footer / button + variants / badge / input / label, responsive shrink, `min-height`, `overflow`, `user-select`. Seulement propriétés supportées ; pas claim shadcn complet.
- `main.py` rend `Dashboard` + `ComponentGallery` dans `.showcase-root`; `app`, `styles`.
- `styles=stylesheetFromCss(ROOT / "style.css".read_text(...))` conceptuel ; implémentation `styles() -> StyleSheet`.
- `GSk run(styles=styles | callable)`. `currentStyles`, `mount`, `StyleSheet`.
- `watch` scan `.py` + `.css`, remount avec `currentStyles`, `@keyframes`, `@layer`, `@media`, `@container`, `@supports`. `mount` preserve current size, styles.
- `@layer`, `@media`, `@container`, `@supports`, `@keyframes`, `@property`, `@font-face` ne pas promettre au-delà du parser.
- **Rendered text** `Text`, `TextInput`, buttons inside `Text`, `userSelect`, `@media`, CSS external + inline. Raw string children require `<Text>`.

### PR / commits récents

```text
5a960d6 docs: update rendering continuity and gap inventory   #86
3c7c6de feat(render): responsive vector rendering and text selection #86
c654946 docs: add continuity and gap inventory         #85
f31b880 fix(css): parse gap shorthand                  #84                  #84
8c0d272 feat(render): vector SVG output                #83
1b3fa19 feat(toga): map user-select to native labels   #82
963bc9a feat(css): per-side border widths and colors   #81
        + @layer pending verified inclus dans ce commit
61fd7a3 fix(gsk): use HTML-like word wrapping          #80
9e0c1c8 fix(render): type Cairo gradient pattern       #79
657f41b fix(toga): map display none to Pack.display    #79
67f76a2 fix(media): rename protocol to ruo://          #78
45b26dd feat(css): container queries                   #77
66536e6 feat(gsk): full affine transforms via Gsk.Transform
2a0a98d feat(css): environment media features
```

Les PRs `#44`–`#84` récentes sont mergées quand leur `gh pr view` / merge output le confirme ; ne pas inventer état de PR antérieures. La doc `memoires/` + `task/` est un incrément documentaire séparé à committer.

## 3. Changements non commités à protéger

Au dernier check :

```text
M examples/showcase/dashboard.py
M packages/ruo/src/ruo/__init__.py
```

**Ne pas assumer qu’ils sont à nous. Ne pas les committer sans demander. Ne pas les reformater avec `ruff format .`.**
Le `F401` / `E722` signalé dans `packages/ruo/src/ruo/__init__.py` provient des ajouts locaux `ruo_skia.gsk.run`, `__all__.append("run")`, `except` nu. Sur checkout propre, CI `lint` passe.
`examples/showcase/dashboard.py` est modifié localement ; rendre `Dashboard`, ne pas écraser.

**Checkout propre Ruff :**

```bash
uv run ruff check .
uv run ruff format --check .
```

**Checkout local contaminé, vérification sans toucher les fichiers utilisateur :**

```bash
.venv/bin/python -m ruff format --check
.venv/bin/python -m ruff check --extend-exclude packages/ruo/src/ruo/__init__.py
.venv/bin/python -m mypy packages tests
xvfb-run -a .venv/bin/python -m pytest -q
git diff --check
```

**Ne pas confondre** `ruff check --extend-exclude ...` avec checkout propre complet. CI distante sur PR propre est la référence full-repo.

## 4. Vérification obligatoire

### Suite locale complète

```bash
.venv/bin/python -m ruff format packages/...   # seulement fichiers touchés, pas repo
.venv/bin/python -m ruff check packages/...    # seulement fichiers touchés, ou exclusion documentée
.venv/bin/python -m ruff format --check
.venv/bin/python -m mypy packages tests
xvfb-run -a .venv/bin/python -m pytest -q
git diff --check
git status --short
```

**Windows / macOS :** pas `xvfb-run` natif. Utiliser une session graphique ou sauter les tests `toga` qui requièrent `DISPLAY` / `WAYLAND_DISPLAY`. Les tests `renderSvg` utilisent `pytest.importorskip("skia")`. Certains tests GSk nécessitent GTK4.

### Dernier résultat avant cette documentation

```text
325 passed
Success: no issues found in 49 source files
72 files already formatted
All checks passed!       # Ruff check excluant les erreurs __init__.py préexistantes F401/E722
```

Skips absents quand Toga + Cairo + Xvfb + Skia sont installés. Sans dépendances optionnelles, attendus : `toga`, `cairo`, `test_render`, etc.; ne pas compter skip comme test effectif.

### Dépendances optionnelles

```bash
uv pip install --python .venv/bin/python 'toga>=0.5' pycairo
uv pip install --python .venv/bin/python pycairo
uv pip install --python .venv/bin/python skia-python
```

`renderSvg` requiert `skia-python`. La restauration SVG inline peut aussi faire appel à Rsvg + Cairo pour une étape intermédiaire mais le output SVG est restauré pour sources vectorielles testées. `Xvfb` système requis pour tests graphiques Linux sans affichage.

**Toga packages système Ubuntu 24.04+ :**

```text
build-essential pkg-config python3-dev
libgirepository-2.0-dev libcairo2-dev
gir1.2-gtk-3.0 libcanberra-gtk3-module
```

**GSk / GTK4 :**

```text
GTK4 + PyGObject + Gdk + Pango + Cairo + introspection typelibs
libgtk-4-dev / gir1.2-gtk-4.0 sur Ubuntu selon build
```

## 5. Git workflow

```bash
git pull --ff-only
# changements atomiques
git diff --check
git diff -- packages/...   # relire uniquement ses hunks
git add packages/...       # jamais git add -A
git commit -m "feat(css): ..."
git push
gh pr create -R ruolab/ruo --base develop --head "$(git branch --show-current)" ...
gh pr checks <num> -R ruolab/ruo --watch
gh pr merge <num> -R ruolab/ruo --merge
git pull --ff-only
git push
git status --short
```

- Pas force push.
- Pas `git reset`, `git checkout --`, `git restore` sur travail utilisateur.
- Pas `git stash` sans confirmation.
- Pas commit rouge.
- Pas commit scratch.
- Pas AI co-author (`Co-Authored-By`, `Generated-with`, Claude, OpenCode, ChatGPT, Copilot, Codex, Gemini, Aider, etc.).
- Ne pas committer `tmp/`, screenshots, `tmp/showcase-render`, research scratch.
- Commit `memoires/` + `task/`, pas output PNG / SVG test.

## 6. Scratch / ressources

- Scratch uniquement `tmp/<task>/`, `.gitignore` `tmp/`.
- Ne pas `/tmp`, `/tmp/opencode`, `/var/tmp`, `mktemp` système.
- Cleanup ce que l’on a créé ; vérifier `realpath` sous `<project>/tmp` avant `rm` ; pas `rm -rf` large.
- Fermer processus / servers / browser / MCP / agents créés.
- Borner output, mémoire, temps, concurrence, caches.
- `tmp/showcase-render/showcase-vector.svg`, `tmp/showcase-render/showcase.png`, `tmp/showcase-render/showcase.svg` sont tests locaux non commités ; nettoyer ce qui est créé si non nécessaire.

## 7. Source de vérité

Avant d’ajouter une propriété :

1. chercher `Style`, `STYLE_FIELDS`, `STYLE_ALIASES`, `_SHORTHAND_FIELDS`, `_expandShorthands`.
2. ajouter alias + shorthand + normalisation + inheritance + `_PAINT_ONLY_STYLE_FIELDS` / layout key selon effet.
3. implémenter layout si nécessaire.
4. implémenter rendu dans backend(s), pas seulement parser.
5. tester CSS parsing + matching + non-matching + inheritance + override + `!important` + rendering + resize.
6. documenter limitations exactes ici et `CSS-GAPS`.
7. lancer verification complète.

Les champs `Style` reconnus ne sont pas automatiquement consommés. `_isSupportedProperty` ne prouve pas rendu. `@supports` peut dire property reconnue sans renderer complet. Unknown / unsupported = ignoré ou clairement non rendu, jamais deviné.
