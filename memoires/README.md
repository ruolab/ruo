# Mémoires Ruo

Ce dossier contient la passation du travail Ruo pour permettre à une autre personne ou un autre agent de reprendre sans relire toute la conversation.

## Lire dans cet ordre

1. [`CONTINUITY.md`](CONTINUITY.md) — état réellement vérifié, architecture, commandes, restrictions, changements non commités.
2. [`CSS-GAPS.md`](CSS-GAPS.md) — CSS déjà implémentée et toutes les lacunes connues, classées par priorité / famille.
3. [`RENDERING-GAPS.md`](RENDERING-GAPS.md) — rendu vectoriel, SVG, PNG, images, couleurs, polices, parité des backends, qualité.
4. [`../task/BACKLOG.md`](../task/BACKLOG.md) — tâches concrètes, prérequis, acceptation, fichiers concernés.
5. [`../task/NEXT-STEPS.md`](../task/NEXT-STEPS.md) — ordre conseillé et première vérification.

## Règles permanentes

- **Objectif global non terminé.** Ruo n’a pas CSS complet ni parité HTML / rendering complète. Ne pas déclarer le rendu « ultra XK », « pixel-perfect », « vectoriel complet » ou « CSS 128k » sans test et benchmark.
- **Preserve les changements non commités.** Ne pas `git add -A`, ne pas reset, ne pas reformater tout le repo. Ne pas écraser `examples/showcase/dashboard.py`, `packages/ruo/src/ruo/__init__.py`, ni les travaux d’autres agents.
- **Protocole Ruo : `ruo://`, jamais `ruoview://`.** Les anciens noms API `RuoViewUrl`, `parseRuoview`, `resolveRuoview` peuvent rester pour compatibilité, mais le scheme est `ruo`.
- **Ce qui n’est pas implémenté reste listé.** Ne pas silencieusement ignorer une propriété ni inventer un fallback. Une propriété reconnue par le parser ne prouve pas qu’un renderer la rend.
- **Vérifier avant de déclarer.** Format, lint, typecheck, tests. Toute modification code exige les checks correspondants. Toute modification renderer exige au moins un test effectif + une vérification visuelle ou pixel / vectorielle.
- **Pas de rendu PNG/PNG-pixel imposé.** Sorties possibles : GSk, `renderSvg`, `renderPng`, `renderPixels`, `renderPixelsIncremental`. `renderSvg` est la sortie vectorielle SVG ajoutée. PNG / pixels restent pour les cas explicitement raster.
- **Pas rendering web.** Le checkout n’a pas de `ruo-web`, DOM web, HTML renderer, WebGPU ou Canvas web. HTML en navigateur n’utilise pas `renderPng`.
- **Langue.** Réponses et documentation en French ; identifiants code, noms fichiers, commits et messages d’erreur en English.
- **Git.** Conventional Commits atomiques, `git diff --check`, pull `--ff-only`, push, PR checks, pas force-push, pas historique partagé réécrit, pas AI co-author. Un commit vérifié / mergé n’est pas laissé uniquement local. Ne pas committer scratch.
- **Scratch.** `tmp/`, sous-dossier `tmp/<task>/`, jamais `/tmp`. Ne pas laisser scratch ; ne supprimer que ce que l’on a créé. `tmp/` doit rester ignoré / non commité.
- **Resources.** Borner mémoire, temps, output, concurrence, caches, processus. Fermer renderer / pages / workers / processus créés. Pas `pkill`, `killall`, pas `git add -A`.

## Fichiers source principaux

- `packages/ruo/src/ruo/style.py` — `Style`, `StyleSheet`, `Theme`, propriétés acceptées.
- `packages/ruo/src/ruo/css.py` — parser CSS, aliases, shorthands, variables, `@media`, `@supports`, `@keyframes`, `@container`, `@layer`, cascade, `stylesheetFromCss`, `resolveStyleSheet`.
- `packages/ruo/src/ruo/layout.py` — flex / grid / block, intrinsic sizing, per-side padding / margin / border, `fit-content`, `calc` / `min` / `max` / `clamp`, viewport / container units, sticky / scroll, min / max, `boxSizing`, `gap`.
- `packages/ruo/src/ruo/runtime.py` — reconciler, rendered hooks `useState`, `useSignal`, `createSignal`, `useMemo`, `useCallback`, `useRef`, stores Zustand-like `createStore` / `useStore` / `shallowEqual`, context `createContext` / `useContext` + `context.provider`, `Root`, `Root.batch`, `Root.setSize`, inheritance, styles, async components, `@keyframes`, paint-only invalidation.
- `packages/ruo-skia/src/ruo_skia/__init__.py` — `SkiaBackend`, Skia + Cairo, `renderPng`, `renderSvg`, `renderPixels`, `renderPixelsIncremental`, `_drawNode`, `_drawNodeCairo`, `_textLines`, transforms, filters, shadows, gradients, scrollbars, hit testing, selection input partiel, animation.
- `packages/ruo-skia/src/ruo_skia/gsk.py` — `Painter`, GSk / GTK4 `GtkSnapshot`, `run`, text Pango, `_pangoWrapMode`, per-side border, transforms, shadows, filters, scroll, hit testing.
- `packages/ruo-toga/src/ruo_toga/__init__.py` — Toga native backend, `userSelect`, `display`, basic layout mapping, native `TextInput`.
- `packages/ruo/src/ruo/forms.py`, `dialog.py`, `focus.py`, `media.py` — forms, dialog / sheet, focus, media, `ruo://`.
- `packages/ruo-lang`, `packages/ruo-ui`, `packages/ruo-router`, `packages/ruo-test`, `packages/ruo-toga`, `packages/ruo-skia`.
- `examples/showcase/main.py`, `examples/showcase/dashboard.py`, `examples/showcase/icons/`.
- `examples/css_gallery/main.py`.

## Statut vérifié du checkout

- Branch actuelle : `feat/showcase-example`.
- Remote repo : `ruolab/ruo`, base `develop`.
- État local avant cette documentation : `303 passed`, `mypy packages tests`, Ruff format, Ruff check sauf `F401` / `E722` préexistants dans `packages/ruo/src/ruo/__init__.py`. Incréments suivants vérifiés localement : **338 passed**.
- CI verte pour les PR récentes, notamment `#78`, `#79`, `#80`, `#81`, `#82`, `#83`, `#84`, `#85`, `#86`.
- `Style` actuellement 123 champs ; `STYLE_FIELDS` 123 ; `STYLE_ALIASES` 87.
- Package inventory : `ruo`, `ruo-skia`, `ruo-toga`, `ruo-ui`, `ruo-lang`, `ruo-router`, `ruo-test`, `runo-cli`; pas `ruo-web`.
- GSk `examples/showcase` rend une scène vectorielle GTK4 + images mixtes ; `renderSvg` utilise Skia `SVGCanvas`.
- `renderSvg` test Dashboard : XML valide, 29 `rect`, 57 `path`, 82 `text`, 13 icônes SVG inline restaurées, 0 `<image>`, 0 `data:image/*`, 0 PNG embarqué pour les icônes SVG ; relecture `Rsvg` ; ce test ne prouve pas tout le CSS.
- Responsive test vérifié : shrink `1000 → 400`, `@media(max-width)`, `flex-direction row → column`, `gap`, `width:100%`, reflow positions, `Root.setSize`.
- Bug `gap` corrigé : `gap:X`, `gap:X Y`.
- Bug per-side border corrigé : `border-*-width`, `border-*-color`, shorthands `border-width`, `border-color`, layout + Skia + Cairo + GSk.
- Bug GSk wrapping corrigé : `Pango.WrapMode.WORD`, opt-in `break-all`, `break-word`, `anywhere`, `keep-all`; pas de `-` ajouté. `hyphens=auto/manual` pas complet.
- Bug Toga `display:none` corrigé : `Pack.display=none`, pas seulement `visibility=hidden`.
- Bug Toga `userSelect` ajouté : `none` désactive, autres valeurs activent la sélection native simple, pas `all` / `contain` exclusif.
- `userSelect` rendu `Text` dans GSk : sélection par défaut, `none`, clic + `Shift`, `Ctrl/Cmd+A`, `Ctrl/Cmd+C`, flèches + `Shift`, `Home`, `End`, `Escape`, double-clic mot. Pas mouse-drag / cut / paste / IME complet. Skia rendered `Text` incomplet.
- `renderSvg` output fixed `width`, `height`; output **culls content outside `width`,`height`, renders only inside output bounds**. Document complet : `renderSvg(width, int(root.contentSize.height))`. Root `viewBox` pas encore émis ; responsive output = render per breakpoint ou post-traitement SVG. `_SvgCanvas` remplace `saveLayer`→`save`, pas opacity / filters / shadows groups complets.
- `renderSvg` n’exporte pas tout : images raster, certains effets, gradients / shadows / blur / filters selon Skia SVGCanvas ; `@font-face`, `@media` interne SVG, animations SVG, vectorisation PNG/JPEG/WebP source non ajoutés.
- `renderPdf`, `renderWebp`, `renderJpeg`, `renderSvg` GSk, SVG root `viewBox` pas ajoutés. `renderSvg` a été ajouté seulement à `SkiaBackend`.
- Protocole `ruo://` corrigé dans `Media`, `parseRuoview`, `resolveRuoview`, tests ; pas renommage forcé `RuoViewUrl` / `parseRuoview` / `resolveRuoview`.

## Ne pas confondre

| Concept | État |
|---|---|
| Rendu vectoriel à l’écran | GSk vector render nodes, Skia / canvas selon backend. Le final écran est rasterisé en pixels à la résolution actuelle. |
| Output SVG vectoriel | `SkiaBackend.renderSvg`. Pas GSk. Pas tout vectoriel si source / effets raster. |
| Output PNG vectorisé | `renderPng(..., scale=2/4)` produit un PNG plus résolu, pas SVG. `renderPng` est raster. |
| Output pixels | `renderPixels`, `renderPixelsIncremental`, BGRA + `Gdk.MemoryTexture`. |
| `renderPng` | Ne pas choisir si output vectoriel non pixelisé requis ; utiliser GSk ou `renderSvg`. |
| SVG source | Peut être rendu vectoriel si pas pré-rasterisé ; GSk `_image`, Skia `_rasterSvgMarkup`, `renderSvg` restoration, source quality + viewer. |
| CSS complet | Non. CSS accepté = sous-ensemble ; reconnu parser ≠ rendu renderer. |
| Responsive | Partiel. Root resize + `@media` + `@container`, `clamp`, `fit-content`, etc.; pas responsive complet HTML. |
| Web rendering | Non. Pas HTML navigateur dans Ruo ; output PNG / SVG peut être affiché web mais rendering n’est pas dans web. |
| Images vectorielles | SVG vectoriel seulement si pas converti en bitmap ; PNG / JPEG / WebP source restent raster. |
| Couleur | sRGB 8-bit principalement ; pas HDR / P3 / Rec.2020 / ICC / 16-bit prouvés. |
| Sélection texte | Partielle. `TextInput` ; Toga native rendered `Text` + `userSelect` ; GSk / Skia rendered `Text` pas sélection complète ; `Ctrl+C/V/X/A`, clipboard, IME incomplets. |
| Media playback | Pas lecture média réelle complète ; `Video`, `Audio`, `Embed`, `Media`, `Image`, `Media` dispatch ; placeholders / native incomplet. |
| Backdrop blur | Pas vrai backdrop blur GSk ; Skia backdrop filtering incomplet / souvent contenu. |
| GSk parity | Partiel ; pas toutes propriétés CSS / Skia. |
| Toga parity | Partiel et layout natif incompatible complet ; décision architecture Toga encore en attente. |
| `@font-face` | Non. |
| `renderSvg` quality | Net vectoriel pour contenu vectoriel ; pas image quality upscaling, color profile, HDR, full CSS. |
