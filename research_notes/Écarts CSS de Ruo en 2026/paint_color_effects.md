# Écarts CSS de Ruo en 2026 : peinture, couleur, fonds, bordures, effets, images

Recherche menée le 12 décembre 2026. Les statuts proviennent de MDN/BCD, caniuse, web-features/Baseline, css.dev, des specs CSSWG/W3C et de Chrome/WebKit/Mozilla quand ils ont pu être consultés. Ma connaissance d'entraînement s'arrête avant cette date : tout ce qui a changé en 2025-2026 est marqué comme vérifié en ligne, et les faits non revérifiés cette session sont explicitement signalés.

Légende des statuts : **Baseline** = standardisé et implémenté dans les trois moteurs ; **Expérimental** = flag, origin trial ou implémentation partielle ; **Proposition** = spec/draft sans implémentation interopérable ; **Obsolète** = déprécié.

Résumé des nouveautés 2026 vérifiées : `contrast-color()` (Baseline avril 2026), `shape()` (Baseline février 2026), `scrollbar-color` (Baseline décembre 2025), `object-view-box` (Safari 27.3, 2026), `accent-color` (Safari 26.2, 2026), `caret-shape` (Chrome 144, 2026), `border-shape` (Chrome 147, expérimental), `corner-shape` (Chrome 139, 2025 ; Safari 27.3 bêta).

## Couleur

### Takeaway
La couleur CSS est largement standardisée : toute la palette CSS Color 4 (rgb, hsl, hwb, lab, lch, oklab, oklch, color(), color-mix(), interpolation de gradients) est Baseline. Les nouveautés 2026 sont `contrast-color()` (Baseline avril 2026) et l'arrivée de `light-dark()`/couleurs relatives dans les usages courants. Restent non implémentés : `@color-profile`, `device-cmyk()` et les espaces HDR Rec.2100 (derrière flag).

### Cited Findings
- `rgb()`, `rgba()`, hex, named colors, `hsl()`, `hsla()`, `currentColor`, `transparent` : **Baseline**, CSS Color 3/4. Le type `<color>` est défini par [CSS Color 4](https://www.w3.org/TR/css-color-4/).
- `hwb()`, `lab()`, `lch()`, `oklab()`, `oklch()` : **Baseline** (CSS Color 4) ; Chrome/Safari 111/15.x, Firefox 113 pour l'ensemble (non revérifié cette session, statut stable depuis 2023).
- `color()` : **Baseline widely available depuis mai 2023** ; Chrome/Edge 111, Firefox 113, Safari 15 ([css.dev](https://css.dev/functions/color) ; [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)). Espaces prédéfinis : `srgb`, `srgb-linear`, `display-p3`, `a98-rgb`, `prophoto-rgb`, `rec2020`, `xyz`, `xyz-d50`, `xyz-d65` ([MDN color()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color)).
- `color-mix()` : **Baseline** (CSS Color 5), Chrome 111, Safari 16.2, Firefox 113 (non revérifié cette session ; spec [css-color-5](https://drafts.csswg.org/css-color-5/)).
- Couleurs relatives (`from <color>`) : **Baseline 2024** (Chrome 119, Safari 16.4, Firefox 128 ; non revérifié cette session). Le WD CSS Color 5 du 29 octobre 2026 liste encore « Relative Alpha Colors » comme at-risk ([CSS Color 5](https://www.w3.org/TR/2026/WD-css-color-5-20261029)).
- `light-dark()` : **Baseline 2024** (Chrome 123, Firefox 120, Safari 17.5 ; non revérifié cette session), défini dans CSS Color 5 et conditionné à `color-scheme`.
- `contrast-color()` : **Baseline newly available depuis le 10 avril 2026** ; Chrome/Edge 147 (avril 2026), Firefox 146 (9 décembre 2025), Safari 26 (15 septembre 2025) ; ~82-84 % d'usage global ; large disponibilité attendue le 10 octobre 2028 ; zone Interop 2026 ([web-platform-dx](https://web-platform-dx.github.io/web-features-explorer/features/contrast-color) ; [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/contrast-color)). La spec est citée tantôt en [CSS Color 5 #contrast-color](https://drafts.csswg.org/css-color-5/#contrast-color), tantôt en [CSS Color 6](https://drafts.csswg.org/css-color-6/#funcdef-contrast-color) par web-platform-dx.
- `device-cmyk()` : **Proposition/expérimental**. Aucune mention de support navigateur ; la spec le classe at-risk ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/device-cmyk) ; [CSS Color 5](https://www.w3.org/TR/2026/WD-css-color-5-20261204)).
- `@color-profile` (profils ICC, y compris `device-cmyk`) : **Proposition**. « Currently, no browsers support this feature » ([MDN @color-profile](https://developer.mozilla.org/en-US/docs/Web/CSS/@color-profile), page modifiée en avril 2026). At-risk dans CSS Color 5.
- Espaces HDR `rec2100-pq`, `rec2100-hlg`, `rec2100-linear` (et `jzazbz`, `jzczhz`, `ictcp` selon [CSS Color HDR 1](https://drafts.csswg.org/css-color-hdr-1/)) : **Expérimental/Proposition**. CSS Color HDR Level 1 est un WD du 16-17 novembre 2026 ; un commit WPT du 7 décembre 2026 ajoute ces espaces « behind a new CSSRec2100ColorSpacesEnabled preference » ([WPT commit](https://github.com/web-platform-tests/wpt/commit/3dc322166cbf46130dd87b88ab5fd32cf99f0877)).
- `color-scheme`, `forced-colors` (@media), `forced-color-adjust`, `print-color-adjust`, `color-gamut` : **Baseline** (CSS Color Adjust 1 / Media Queries 5), non revérifiés cette session ; la liste des media features est dans [Media Queries 5](https://www.w3.org/TR/mediaqueries-5).
- `color-adjust` : **Obsolète**, remplacé par `print-color-adjust` et `forced-color-adjust`.
- Couleurs système (`Canvas`, `CanvasText`, `ButtonFace`, etc.) : **Baseline** ; l'ancien jeu (`ActiveBorder`, `Background`, …) est **obsolète**.
- Interpolation de couleur (`in srgb`, `in oklab`, `in oklch longer hue`, etc.) : **Baseline le 11 juin 2024** ; Chrome 111 (mars 2023), Firefox 127 (juin 2024), Safari 16.2 (décembre 2022) ; large disponibilité attendue le 11 décembre 2026, soit la veille de cette recherche ([web-features](https://web-platform-dx.github.io/web-features-explorer/features/gradient-interpolation)).
- `color-mix()` et gradients acceptent aussi une méthode d'interpolation et un espace de couleur personnalisé (`in --myColorSpace`) si `@color-profile` existe : **Proposition** ([MDN `<color-interpolation-method>`](https://developer.mozilla.org/en-US/docs/Web/CSS/color-interpolation-method)).

### Inferences
- Une implémentation Ruo qui couvre rgb/hsl/hex + color() + color-mix() est déjà « standard » ; l'écart 2026 se situe sur `contrast-color()`, `light-dark()` et les couleurs relatives, désormais Baseline.
- Les profils ICC et l'impression CMYK restent hors de portée des navigateurs : un framework ne peut pas les « supporter » utilement au-delà du parsing.

### Gaps
- Support exact 2026 de `hwb()` et des couleurs relatives par version : non revérifié cette session (statuts 2023-2024 de mémoire).
- Support de `dynamic-range` (média) par moteur : non vérifié ; seul `video-dynamic-range` a été confirmé (voir Images/média).
- La répartition Color 5 vs Color 6 pour `contrast-color()` est ambiguë entre sources.

## Fonds (backgrounds)

### Takeaway
Tout le socle CSS Backgrounds 3 est Baseline. Les images CSS modernes sont inégalement supportées : `image-set()` est Baseline, `cross-fade()`, `element()`, `paint()` et `image()` restent expérimentaux ou mono-moteur. Les gradients sont Baseline, avec interpolation colorée désormais largement disponible.

### Cited Findings
- `background` (shorthand) et `background-color`, `background-image`, `background-position`, `background-size`, `background-repeat`, `background-attachment`, `background-origin`, `background-clip` : **Baseline** (CSS Backgrounds 3, [spec](https://drafts.csswg.org/css-backgrounds-3/)).
- `background-clip: text` : **Expérimental** en pratique ; préfixé `-webkit-background-clip: text` dans Chromium/Safari, souvent complété par `-webkit-text-fill-color`. `background-clip: border-area` (Backgrounds 4) : support incertain → gap.
- `background-blend-mode` : **Baseline** (Compositing 1), mêmes modes que `mix-blend-mode`.
- Gradients `linear-gradient()`, `radial-gradient()`, `repeating-*` : **Baseline** ; `conic-gradient()` et `repeating-conic-gradient()` : **Baseline** (Chrome 69, Firefox 83, Safari 12.1) ([MDN <image>](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/image) / BCD).
- Interpolation de gradients (`in oklab`, `in hsl longer hue`) : **Baseline** depuis juin 2024 (voir Couleur).
- `image-set()` : **Baseline widely available depuis septembre 2023** ; Chrome 113, Firefox 89, Safari 17 ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/image/image-set)).
- `cross-fade()` : **Expérimental**. La syntaxe de la spec (`cross-fade(img 70%, img2 30%)`) n'est implémentée nulle part ; seule l'ancienne forme à deux images avec `-webkit-` tourne dans Chromium et Safari, pas dans Firefox ([css.dev](https://css.dev/functions/cross-fade) ; [BCD image](https://github.com/mdn/browser-compat-data/blob/main/css/types/image.json)).
- `element()` : **Expérimental**, Firefox uniquement (`-moz-element()`), pas de support Chromium/Safari (BCD image).
- `paint()` (CSS Paint API / Houdini) : **Expérimental**, Chromium 65+ seulement, aucun support Firefox/Safari ([css.dev](https://css.dev/functions/paint)).
- `image()` (avec direction et fallback) : **Proposition**, pas d'implémentation interopérable identifiée ; syntaxe dans [CSS Images 4](https://drafts.csswg.org/css-images-4/).
- `url()` : **Baseline** ; SVG, AVIF, WebP, JPEG, PNG selon les formats supportés par le moteur.
- `image-rendering` (`auto`, `crisp-edges`, `pixelated`, `smooth`, `high-quality`) : **Baseline** pour l'essentiel (CSS Images 3/4).

### Inferences
- Un framework peut se limiter à `url()` + gradients + `image-set()` sans perdre de fonctionnalité « standard ». `cross-fade()` et `paint()` ne sont utilisables qu'en progressive enhancement.
- L'interpolation de gradients étant désormais largement disponible, elle peut être considérée comme une attente normale.

### Gaps
- Support exact de `background-clip: border-area` et de `image-rendering: smooth|high-quality` en 2026 : non vérifié.
- Aucune source 2026 trouvée sur `image()` : statut à confirmer.

## Bordures

### Takeaway
Les bordures classiques (`border`, `border-image`, `border-radius` y compris l'ellipse, logiques) sont entièrement Baseline. 2025-2026 apporte le « corner shaping » : `corner-shape`, `superellipse()`, et bientôt le shorthand `corner` et `border-shape` — tous expérimentaux et Chromium-first.

### Cited Findings
- `border`, `border-width/style/color`, `border-top/right/bottom/left`, propriétés logiques `border-block-*`, `border-inline-*` : **Baseline** (CSS Backgrounds 3 / Logical Properties 1).
- `border-image`, `border-image-source/slice/width/outset/repeat` : **Baseline** (Chrome 16, Firefox 15, Safari 6).
- `border-radius` par coin et syntaxe elliptique (`border-radius: 10px / 20px`) : **Baseline**.
- `corner-shape` (`round`, `squircle`, `bevel`, `scoop`, `notch`, `square`) et `superellipse(<number>)` : **Expérimental/Limited**. Chrome et Edge 139 (stable le 5 août 2025), Opera 123, Samsung Internet 30 ; Safari 27.3 bêta ; Firefox Nightly derrière `layout.css.corner-shape.enabled` ; MDN « Limited availability », caniuse ~72,8 % ; positions WebKit « support » et Mozilla « positive » ([css.dev](https://css.dev/properties/corner-shape) ; [Lunchbox Hands, 3 déc. 2026](https://lunchboxhands.com/blog/css-squircle-corner-shape-browser-support-fallbacks/) ; [MDN superellipse()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/superellipse)). Spec : [CSS Borders 4](https://drafts.csswg.org/css-borders-4/).
- `corner` (shorthand radius + shape) : **Expérimental**, derrière flag dans Chrome 155/156 ; stable 155 ne parse pas `corner` sans flag expérimental ([artofstyleframe, 18 oct. 2026](https://artofstyleframe.com/blog/css-corner-shorthand-chrome-155-squircle-corners)).
- Longhands `corner-top-left-shape`, `corner-start-end-shape`, etc. : **Expérimental**, Chrome 139+.
- `border-shape` (dessiner la bordure selon une forme arbitraire) : **Expérimental**, Chrome 147 seulement, aucun Firefox/Safari ([Harshal V. Ladhe, nov. 2026](https://harshal-ladhe.in/post/css/whats-new-in-css-2026)).

### Inferences
- Pour un framework, `border-radius` est obligatoire ; `corner-shape` peut être une amélioration progressive protégée par `@supports`, sans dépendance fonctionnelle.
- `border-shape` est trop récent et mono-moteur pour être une cible en 2026.

### Gaps
- Date de sortie stable de Safari 27.3 (bêta au 3 décembre 2026) : inconnue.
- Aucune annonce de version Firefox stable pour `corner-shape`.

## Ombres et contours (shadows/outlines)

### Takeaway
`box-shadow` (dont `inset`), `text-shadow`, `drop-shadow()` et les `outline-*` sont Baseline depuis longtemps. Rien de nouveau majeur en 2026 ; le seul point incertain est `outline-style: auto`.

### Cited Findings
- `box-shadow` avec `inset`, multiples ombres : **Baseline** (CSS Backgrounds 3).
- `text-shadow` : **Baseline** (CSS Text Decoration 3).
- `filter: drop-shadow()` : **Baseline** (Filter Effects 1).
- `outline`, `outline-color`, `outline-style`, `outline-width`, `outline-offset` : **Baseline** (CSS UI 4, [spec](https://www.w3.org/TR/css-ui-4/)).
- `outline-style: auto` (anneau de focus natif) : support variable selon moteurs, non vérifié → gap.

### Inferences
- Aucun écart 2026 attendu ici : une implémentation complète de ces propriétés est un prérequis minimal, pas un différenciateur.

### Gaps
- Support interopérable de `outline-style: auto` et rendu de `outline` sur coins arrondis en 2026 : non vérifié.

## Filtres et composition

### Takeaway
`filter` (10 fonctions + `url()` SVG), `mix-blend-mode`, `background-blend-mode`, `isolation` et `opacity` sont Baseline. `backdrop-filter` est Baseline depuis septembre 2024. Le concept de « backdrop root » est en cours de spécification (Filter Effects 2, premier WD le 24 novembre 2026) et n'est pas une propriété CSS réglable.

### Cited Findings
- `filter` : `blur()`, `brightness()`, `contrast()`, `drop-shadow()`, `grayscale()`, `hue-rotate()`, `invert()`, `opacity()`, `saturate()`, `sepia()`, plus `url()` vers un filtre SVG : **Baseline** ([MDN backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter) pour la liste ; [Filter Effects 1](https://drafts.fxtf.org/filter-effects-1/)).
- `backdrop-filter` : **Baseline 2024 newly available** (septembre 2024) ; préfixe `-webkit-` nécessaire pour Safari ≤ 17 ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter) ; [css.dev](https://css.dev/properties/backdrop-filter)).
- « backdrop root » : **pas une propriété** ; c'est une notion de [Filter Effects 2](https://w3.org/TR/filter-effects-2/). Sont backdrop roots : la racine du document, un élément avec `filter`/`backdrop-filter` ≠ none, `opacity` < 1, `mask`/`mask-image`/`mask-border`/`clip-path` ≠ none, `mix-blend-mode` ≠ normal, ou `will-change` correspondant. Le WD du 24 novembre 2026 indique que le groupe n'a **pas encore de consensus** sur cette définition ([issue 53](https://github.com/w3c/fxtf-drafts/issues/53)).
- `mix-blend-mode` (16 modes de `normal` à `luminosity`) : **Baseline** (Compositing 1).
- `background-blend-mode` : **Baseline**.
- `isolation: isolate` : **Baseline**.
- `opacity` : **Baseline** depuis CSS 1.

### Inferences
- Le « backdrop root » est un piège d'implémentation plus qu'une feature à supporter : un framework doit au minimum reproduire la limite de blur au plus proche ancêtre créant un backdrop root.
- `backdrop-filter` étant Baseline 2024, ce n'est plus un différenciateur 2026.

### Gaps
- Performances et rendu exact de `backdrop-filter` imbriqué par moteur : non mesurés.
- Consensus CSSWG futur sur la définition du backdrop root : ouvert.

## Masques et clipping

### Takeaway
`mask`, `clip-path`, `shape-outside`, `clip-rule` et `paint-order` sont Baseline. `mask-border` reste non Baseline (Firefox absent, Chromium seulement via `-webkit-mask-box-image`). La fonction `shape()` est devenue Baseline en février 2026, ce qui est la nouveauté majeure de la zone.

### Cited Findings
- `mask`, `mask-image`, `mask-mode`, `mask-position`, `mask-size`, `mask-repeat`, `mask-origin`, `mask-clip`, `mask-composite` : **Baseline widely available depuis décembre 2023** ; Chrome 120, Firefox 53, Safari 15.4 ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image) ; [css.dev](https://css.dev/properties/mask)).
- `mask-border`, `mask-border-source/slice/width/outset/repeat/mode` : **Expérimental/Limited**. Safari 17.2+ (non préfixé, et `-webkit-mask-box-image` depuis 3.1) ; Chrome/Edge uniquement via `-webkit-mask-box-image` ; Firefox aucun support ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border) ; [BCD](https://github.com/mdn/browser-compat-data/blob/main/css/properties/mask-border.json)).
- `clip-path` (`inset()`, `circle()`, `ellipse()`, `polygon()`, `path()`, `rect()`, `xywh()`, `shape()`, `<geometry-box>`, `url()`) : **Baseline** pour le socle ; `rect()`/`xywh()` plus récents, support partiel ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/clip-path)).
- `shape()` : **Baseline newly available depuis février 2026** ; Chrome/Edge 135 (avril 2025), Safari 18.4 (mars 2025), Firefox 148 (février 2026) ; large disponibilité attendue en août 2028 ([web.dev Baseline février 2026](https://web.dev/blog/baseline-digest-feb-2026) ; [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/shape)). Utilisable dans `clip-path` et `offset-path` ; `border-shape` en est un consommateur expérimental.
- `clip-rule` (SVG) : **Baseline** (CSS Masking 1).
- `shape-outside`, `shape-margin`, `shape-image-threshold` : **Baseline** (CSS Shapes 1).
- `paint-order` : **Baseline widely available depuis mars 2024** ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/paint-order)).

### Inferences
- `shape()` est le seul ajout 2026 réellement interopérable ; il remplace `path()` pour tout clip responsive.
- `mask-border` ne doit pas être une dépendance : son fallback naturel est `mask-image` + `border-radius`.

### Gaps
- Support de `rect()`/`xywh()` par moteur en 2026 : non vérifié.
- Comportement de `shape()` dans `offset-path` (fill-rule interdit) : documenté mais peu testé.

## Transformations et 3D

### Takeaway
Tout le module Transforms (2D, 3D, `transform-origin/box/style`, `perspective`, `backface-visibility`) est Baseline, et les propriétés individuelles `translate`/`rotate`/`scale` sont Baseline depuis août 2022. Aucun changement 2026 notable.

### Cited Findings
- `transform` et fonctions `matrix()`, `matrix3d()`, `translate()/translateX/Y/Z/3d()`, `scale()/scaleX/Y/Z/3d()`, `rotate()/rotateX/Y/Z/3d()`, `skew()/skewX/Y()`, `perspective()` : **Baseline widely available depuis septembre 2015** ([MDN transform](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform)).
- Propriétés individuelles `translate`, `rotate`, `scale` : **Baseline widely available depuis août 2022** ; Chrome 104, Firefox 72, Safari 14.1 ; ordre fixe translate → rotate → scale → transform ([css.dev](https://css.dev/properties/translate) ; [css.dev transforms](https://css.dev/learn/transforms)).
- `transform-origin` (avec z), `transform-box`, `transform-style: flat|preserve-3d`, `perspective`, `perspective-origin`, `backface-visibility` : **Baseline** (CSS Transforms 1/2).

### Inferences
- Zone entièrement standardisée : un framework peut s'y conformer sans arbitrage de support.
- L'ordre fixe des propriétés individuelles est un détail d'implémentation à respecter strictement.

### Gaps
- Support de `transform-box` par valeur (fill-box, stroke-box, view-box) en 2026 : non revérifié.

## Images et média

### Takeaway
`object-fit`/`object-position` et `image-orientation` sont Baseline. `object-view-box` est passé de Chromium-only à Chrome + Safari 27.3 en 2026, mais Firefox manque. `image-resolution` n'a aucune implémentation et `video-dynamic-range` reste quasi mono-moteur (Firefox).

### Cited Findings
- `object-fit` (`fill`, `contain`, `cover`, `none`, `scale-down`) et `object-position` : **Baseline** (CSS Images 3).
- `image-orientation` (`from-image`, `none`, angle) : **Baseline** (CSS Images 3).
- `image-rendering` : **Baseline** pour `auto`/`crisp-edges`/`pixelated`.
- `object-view-box` : **Expérimental/Limited**. Chrome/Edge 104+ ; Safari 27.3 (2026) ; Firefox aucun ([BCD](https://github.com/mdn/browser-compat-data/blob/main/css/properties/object-view-box.json) ; [caniuse](https://caniuse.com/mdn-css_properties_object-view-box)). WebKit a corrigé en août 2026 le rendu des frames vidéo ([bug 317766](https://bugs.webkit.org/show_bug.cgi?id=317766)).
- `image-resolution` : **Proposition**, « Currently, no browsers support this feature » ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/image-resolution), 2026).
- `video-dynamic-range` (@media) : **Expérimental/Limited**. Firefox 100+ seulement ; Chromium présent mais désactivé par défaut ; Safari aucun ; usage global ~2,4 % ([caniuse](https://caniuse.com/wf-video-dynamic-range) ; [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/video-dynamic-range)). Spec : [Media Queries 5](https://www.w3.org/TR/mediaqueries-5).

### Inferences
- `object-view-box` devient utilisable en progressive enhancement (Chrome + Safari), mais pas comme fondation.
- `image-resolution` et `video-dynamic-range` sont des trous d'écosystème, pas des choix de framework.

### Gaps
- Version exacte de Safari 27.3 en stable au 12 décembre 2026 : caniuse indique encore 27.3-TP, BCD indique 27.3.
- Aucune implémentation connue de `image-resolution` : à réévaluer en 2027.

## Barres de défilement, accent-color, appearance, caret, cursor

### Takeaway
`scrollbar-width` est Baseline depuis décembre 2024 et `scrollbar-color` depuis décembre 2025. `accent-color` est désormais implémenté par Safari (26.2, 2026) mais reste discuté comme non-Baseline à cause du contraste sur Chrome Android. `appearance` est Baseline, `appearance: base-select` non. `caret-shape` est arrivé dans Chrome 144 (2026) mais reste expérimental.

### Cited Findings
- `scrollbar-width` (`auto`, `thin`, `none`) : **Baseline 2024 newly available** (décembre 2024) ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-width)).
- `scrollbar-color` (`auto` ou deux couleurs) : **Baseline newly available depuis décembre 2025** ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-color) ; [web.dev digest décembre 2025](https://web.dev/blog/baseline-digest-dec-2025)). Hérité, appliqué au viewport s'il est sur la racine.
- `scrollbar-gutter` : **Baseline** (2024/2025 selon les sources ; [web.dev](https://web.dev/blog/baseline-scrollbar-props)).
- `::-webkit-scrollbar` et ses pseudo-éléments : **non standard** (Chromium/WebKit). Les pseudo-éléments standard `::scrollbar`, `::scrollbar-thumb`, `::scrollbar-track` (CSS Scrollbars 2) : **Proposition**, non implémentés ([css-scrollbars-1](https://drafts.csswg.org/css-scrollbars/)).
- `accent-color` : Chrome 93, Firefox 92, Safari 26.2 (2026) ; un relevé le classe « Limited availability » à cause du contraste insuffisant du checkmark sur Chrome Android, un autre note que tous les navigateurs desktop actuels l'appliquent ([stylesheet.org](https://stylesheet.org/reference/properties/interactivity-scrolling) ; [Mert Özen, nov. 2026](https://www.mertozen.com/en/blog/form-kontrolleri-accent-color-appearance-field-sizing-cursor-pointer-events)).
- `appearance` (`none`, `auto`, `base`, `base-select`, `<compat-auto>`) : **Baseline widely available depuis mars 2022** ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/appearance)). `appearance: base-select` : **Expérimental**, Chrome/Edge 135, Safari 27, Firefox derrière flag ([Harshal V. Ladhe](https://harshal-ladhe.in/post/css/whats-new-in-css-2026)).
- `caret-color` : **Baseline** (Chrome 57, Firefox 53, Safari 11.1). `caret-shape`, `caret-animation` et le shorthand `caret` : **Expérimental**, Chrome 144 seulement (2026), aucun Firefox/Safari ([MDN caret-shape](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-shape)).
- `cursor` (mots-clés + `url()` avec hotspot) : **Baseline** ; `cursor` reste non-Baseline sur iOS selon un relevé ([css-ui-4](https://www.w3.org/TR/css-ui-4)).

### Inferences
- Pour un framework, `scrollbar-color`/`scrollbar-width` sont désormais des cibles raisonnables ; les `::-webkit-scrollbar` restent un fallback nécessaire pour les versions antérieures.
- `accent-color` est utile mais ne dispense pas de gérer le contraste du checkmark.
- `caret-shape` ne peut être qu'une amélioration Chrome.

### Gaps
- Statut Baseline réel d'`accent-color` : divergence entre MDN/caniuse et un relevé de blog ; à trancher avec web-features.
- Support mobile de `cursor` et `user-select` : non revérifié.
- Dates exactes de `scrollbar-gutter` : sources contradictoires (2024 vs février 2025).

## Expérimental, proposition et obsolète (synthèse transversale)

### Takeaway
Au 12 décembre 2026, les features de peinture non interopérables se répartissent en trois familles : (1) expérimentales avec une implémentation réelle (`corner-shape`, `border-shape`, `caret-shape`, `object-view-box`, `mask-border`, `paint()`, `element()`, `cross-fade()`), (2) sans aucune implémentation (`@color-profile`, `device-cmyk()`, `image-resolution`, `image()`, les pseudo-éléments standard `::scrollbar`), (3) en cours de spécification ou derrière flag (`rec2100-*` HDR, `corner` shorthand, backdrop root). Les obsolètes sont `color-adjust` et les anciennes couleurs système.

### Cited Findings
- **Expérimental (implémentation partielle)** : `corner-shape`/`superellipse()` (Chromium 139+, Safari 27.3 bêta, Firefox Nightly) ; `corner` shorthand (flag Chrome 155/156) ; `border-shape` (Chrome 147) ; `caret-shape`/`caret-animation`/`caret` (Chrome 144) ; `object-view-box` (Chrome 104, Safari 27.3, pas Firefox) ; `mask-border` (Safari 17.2, Chromium via `-webkit-mask-box-image`, pas Firefox) ; `paint()` (Chromium) ; `element()` (Firefox) ; `cross-fade()` (ancienne syntaxe préfixée) ; `appearance: base-select` (Chrome 135, Safari 27, Firefox flag) ; `video-dynamic-range` (Firefox).
- **Proposition (spec seulement)** : `@color-profile` et `device-cmyk()` ([CSS Color 5](https://drafts.csswg.org/css-color-5/)) ; `image-resolution` ([CSS Images 4](https://drafts.csswg.org/css-images-4/)) ; `image()` ; pseudo-éléments `::scrollbar` ([CSS Scrollbars](https://drafts.csswg.org/css-scrollbars/)) ; `rec2100-pq/hlg/linear` et `ictcp`/`jzazbz` ([CSS Color HDR 1](https://drafts.csswg.org/css-color-hdr-1/), flag `CSSRec2100ColorSpacesEnabled`).
- **Spécification en cours** : Backdrop Root, premier WD [Filter Effects 2](https://w3.org/TR/filter-effects-2/) le 24 novembre 2026, sans consensus ([fxtf-drafts#53](https://github.com/w3c/fxtf-drafts/issues/53)) ; CSS Color 4 en CRD au 7 décembre 2026 ; CSS Color 5 en WD au 4 décembre 2026 (at-risk : Custom Color Spaces, `@color-profile`, `device-cmyk()`, Relative Alpha Colors).
- **Obsolète** : `color-adjust` (remplacé par `print-color-adjust`/`forced-color-adjust`) ; couleurs système héritées (`ActiveBorder`, `Background`, `ButtonShadow`, …) au profit du jeu Canvas/ButtonFace/etc.

### Inferences
- Une analyse d'écart Ruo peut classer les features en trois cibles : « obligatoire Baseline », « progressive enhancement protégé par @supports », « hors périmètre 2026 ».
- Les features mono-moteur (Chromium surtout) ne doivent jamais porter de sémantique : fallback obligatoire.

### Gaps
- Positions standards 2026 de WebKit et Mozilla pour chaque feature expérimentale : seules `corner-shape` (support/positive) ont été vérifiées.
- Aucune donnée sur d'éventuels origin trials 2026 dans cette zone (Chrome Platform Status non consulté en détail).
- État du State of CSS 2026 : non consulté.
