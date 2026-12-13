# Ruo tient le socle CSS, pas la frontière 2026

Au 12 décembre 2026, Ruo reconnaît **185 champs `Style` et 241 alias CSS**, mais cet inventaire mesure une surface d'acceptation, pas une couverture de rendu : le framework couvre le socle (flexbox, grid de base, sélecteurs, cascade, texte courant) et laisse hors moteur une longue traîne de propriétés dont beaucoup sont aujourd'hui Baseline dans les navigateurs. Les absences les plus structurantes ne sont pas exotiques : modes d'écriture et propriétés logiques complètes, modèle de table, multicol, masques, couleurs modernes (`oklch()`, `color-mix()`), view transitions et longhands d'animation. S'y ajoute la frontière expérimentale et les propositions CSSWG/WICG, recensées ici explicitement parce qu'un framework qui vise 2026 doit savoir lesquelles sont des paris et lesquelles sont devenues du socle. Le tableau n'est pas uniforme entre backends : Skia porte `border-image`, `offset-*` et les timelines, Cairo le vrai `backdrop-filter`, GSk la sélection de texte, et Toga presque rien du CSS avancé. Ce rapport établit la liste catégorisée des manques — **169 entrées d'écart recensées** dans six familles, du standard au simple brouillon CSSWG/WICG — avec le statut CSS de chaque fonctionnalité au 12 décembre 2026 et son statut dans Ruo ; il ne prétend à aucun moment que Ruo supporte tout CSS.

## Légende et méthode

**Statut CSS** : *Baseline* = standardisé et disponible dans les trois moteurs majeurs (Newly ou Widely available selon les sources) ; *Standardisé (partiel)* = spec publiée, implémentation incomplète ou inégale ; *Expérimental* = flag, origin trial ou un seul moteur ; *Proposition* = draft CSSWG/WICG ou issue, sans implémentation stable ; *Obsolète* = retiré, déprécié ou de facto mort.

**Statut Ruo** : *Absent* = pas de champ, de parser ni de renderer ; *Reconnu non rendu* = la propriété est acceptée (champ `Style` et/ou alias) mais aucun renderer ne l'applique ; *Partiel* = sous-ensemble implémenté, valeurs, backends ou interactions manquants ; *Backend spécifique* = rendu seulement sur Skia, Cairo, GSk ou Toga.

Les statuts Ruo proviennent de l'inventaire vérifié `research_notes/Écarts CSS de Ruo en 2026/ruo_css_inventory.md` et du code de `packages/ruo/src/ruo` ; les statuts CSS proviennent des notes de recherche du même dossier, elles-mêmes appuyées sur MDN/BCD, caniuse, web-features, les drafts CSSWG et les billets Chrome/WebKit/Mozilla. Pour tout chiffre Ruo j'ai revérifié la source : `memoires/CSS-GAPS.md` annonce encore **123 champs et 87 alias**, chiffres périmés que j'ai écartés après avoir importé `ruo.style.Style` et `ruo.css.STYLE_ALIASES` (185 et 241).

## Ce que Ruo supporte déjà, et ce que « reconnu » ne veut pas dire

Un champ dans `Style` ne prouve pas un rendu. L'inventaire liste explicitement des champs **jamais lus hors tests** : `backdropBlur`, `perspective`, `perspectiveOrigin`, `transformStyle`, `textDecorationColor`, `textDecorationStyle`, `scrollbarGutter`, `positionTryOrder`, `positionAnchor`, `anchorName`, `contentVisibility`, `contain`, `writingMode`, `verticalAlign`, `columnRule`, `columnSpan`, `tableLayout`, `borderCollapse`, `borderSpacing`, `captionSide`, `listStylePosition`, `listStyleImage`. Mes propres vérifications en ajoutent une couche : les longhands d'animation (`animationName`, `animationDuration`, etc.) n'ont aucun consommateur identifié hors de `style.py`, seuls `animationTimeline` et `animationRange*` étant lus dans `runtime.py` ; et les alias de bordure logique (`border-inline-start-width`, etc.) pointent vers des noms qui **ne sont pas des champs `Style`**, tandis que les alias logiques de marge, padding, inset et taille sont, eux, réellement réexpansés vers les propriétés physiques.

| Famille | Déjà supporté par Ruo (sous-ensemble) | Limite qui compte |
|---|---|---|
| Sélecteurs | `*`, type, `#id`, `.classe`, combinateurs descendant/`>`/`+`/`~`, attributs `[a]`, `=`, `~=`, `\|=`, `^=`, `$=`, `*=`, drapeau `i`, `:root`, `:scope`, `:hover`, `:focus-visible`, `:checked`, `:nth-child()`, `:not()`, `:is()`, `:where()`, `:has()` (frères), `:dir()`, `:lang()`, `:state()`, `::before`, `::after`, `::marker` | `:has()` descendant/enfant non câblé, `:lang()`/`:dir()` sans remontée d'ancêtres, pas de `:modal`, `:popover-open`, `::backdrop`, `::part` ni `::slotted` |
| Cascade et at-rules | `@media`, `@supports`, `@container` (taille), `@layer`, `@scope`, `@keyframes`, `@starting-style` (au montage, Skia), `@property` (`inherits`, `initial-value`), `@import` (si `base`), `@counter-style`, `@position-try`, `@apply` non standard | `revert-layer` absent, proximité `@scope` absente, `syntax` de `@property` non validée, `@view-transition` inerte, les at-rules métadonnées imbriquées perdent leur condition |
| Layout | `display: flex/block/grid/none`, `position`, `inset` physique, tailles, `margin`/`padding`, `gap`, flexbox, templates grid, `box-sizing`, `overflow` de base, `scroll-snap-type`/`scroll-snap-align` (Skia), `@container` de taille, `aspect-ratio` numérique | pas `display: inline*`, table ni ruby, `float`/`clear` non documentés, pas `subgrid` ni `grid-template-areas`, `writing-mode` et `vertical-align` jamais lus, unités `cq*` non résolues par le layout |
| Peinture | hex/rgb/hsl/hwb, gradients linear/radial/conic (Skia/Cairo), `border-width`/`border-color`, `border-radius` uniforme, `outline`, `box-shadow`, `clip-path` (inset/circle/ellipse/polygon), filtres sous-ensemble, `corner-shape` (Skia/Cairo), `z-index` | pas `oklch()`/`color-mix()`/`currentColor`, pas `mask`, `border-style` non rendu, `border-image` Skia seulement |
| Texte | `font-family`, `font-size`, `font-weight`, `line-height`, `text-align`, `letter-spacing`, `white-space`, `word-break`, `overflow-wrap`, `text-overflow`, `text-transform`, `hyphens`, `line-clamp` (alias propriétaire), `text-decoration-line` | pas `font-style`, `font-variant`, `word-spacing`, `text-wrap`, `text-box-trim` ni `ruby` |
| Motion | `transform` 2D, transitions et animations sous-ensemble, `@keyframes`, timelines scroll/view et `offset-*` dans le chemin Skia | `@keyframes` sans effet GSk/Toga, pas de view transitions, 3D partiel, longhands d'animation non documentés |

## Layout et box model : les modèles de boîtes alternatifs manquent

Le cœur du layout est présent, mais Ruo ne connaît que quatre valeurs de `display` (`flex`, `block`, `grid`, `none`) : tout le monde inline, table, ruby et list-item est absent, ainsi que multicol et les propriétés logiques dépendantes de `writing-mode`. Les lignes ci-dessous listent les manques, y compris les propositions sans implémentation navigateur.

| Fonctionnalité CSS | Description | Statut CSS au 12/12/2026 | Statut Ruo |
|---|---|---|---|
| `display: inline`, `inline-block`, `inline-flex`, `inline-grid`, `inline-table`, `table`, `table-row`, `table-cell`, `table-caption`, `list-item`, `contents`, `flow-root`, `ruby`, `ruby-text`, `math` | Types de boîtes autres que block/flex/grid | Baseline (ruby et math : standardisé, support variable) | Absent |
| `display: grid-lanes`, `display: inline-grid-lanes` | Masonry natif en lanes | Expérimental (Safari 26.4 stable, Chrome/Firefox derrière flag) | Absent |
| `display: run-in`, `display: box`, `display: -webkit-box`, `display: masonry`, `grid-template-rows: masonry` | Anciennes boîtes, run-in et masonry abandonné | Obsolète | Absent |
| `float`, `clear` | Flottants et dégagement | Baseline | Partiel (champs présents, couverture backend non documentée) |
| `vertical-align` | Alignement des boîtes inline et cellules | Baseline | Reconnu non rendu (champ jamais lu) |
| `writing-mode` | `horizontal-tb`, `vertical-rl`, `vertical-lr`, `sideways-*` | Baseline (trois premiers), support variable (`sideways-*`) | Reconnu non rendu (champ jamais lu) |
| `direction` | `ltr` / `rtl` | Baseline | Partiel (champ présent, usage backend non documenté) |
| `margin-inline`, `margin-block`, `padding-inline`, `padding-block`, `inset-inline`, `inset-block`, `inline-size`, `block-size`, `min-inline-size`, `max-inline-size` | Mapping logique vers les dimensions physiques | Baseline | Partiel (réexpansé statiquement en physique, `horizontal-tb`/`ltr` supposés) |
| `border-inline-*`, `border-block-*`, `border-start-start-radius`, `border-end-end-radius` | Bordures et coins logiques | Baseline | Absent (alias vers des champs inexistants, donc sans effet) |
| `subgrid` | L'item grid adopte les pistes du parent | Baseline | Absent |
| `grid-template-areas`, `grid-area`, `grid-row`, `grid-column`, `grid-row-start`, `grid-row-end`, `grid-column-start`, `grid-column-end` | Placement explicite dans la grille | Baseline | Absent |
| `grid-auto-rows`, `grid-auto-columns`, `grid-auto-flow: dense` | Pistes implicites et placement dense | Baseline | Absent (le champ `gridAutoFlow` est partiel) |
| `repeat(auto-fill, …)`, `repeat(auto-fit, …)`, `minmax()` | Pistes répétées et flexibles | Baseline | Absent (`auto-fill`/`auto-fit`) ; `minmax()` simplifié |
| `align-tracks`, `justify-tracks`, `item-pack` | Alignement et packing des lanes | Proposition (CSS Grid 3) | Absent |
| `row-rule`, `column-rule` (dans les gaps flex/grid), `rule`, `rule-break`, `rule-inset` | Gap decorations | Expérimental (Chromium 149) | Absent (`columnRule` jamais lu) |
| `safe` / `unsafe`, `first baseline` / `last baseline`, `align-content` sur conteneur bloc | Alignement avancé | Baseline (support variable) / expérimental | Absent |
| `table-layout`, `border-collapse`, `border-spacing`, `caption-side`, `empty-cells` | Modèle de table | Baseline | Absent (champs jamais lus) |
| `columns`, `column-count`, `column-width`, `column-fill`, `column-span`, `column-rule` | Multicol | Baseline | Absent (champs jamais lus) |
| `break-before`, `break-after`, `break-inside`, `orphans`, `widows` | Fragmentation | Baseline (support variable) | Absent |
| `box-decoration-break` | Décorations par fragment | Standardisé (partiel, non Baseline) | Absent |
| `@page` margin boxes (`@top-center`, `@bottom-right`…), `::column`, `page` | Boîtes de marge de page et pseudo-colonne | Proposition (non implémentées par les navigateurs) | Absent (`@page` métadonnée seulement, sur appel explicite) |
| `margin-trim`, `margin-break` | Marges aux bords du conteneur et au début d'un fragment | Proposition / support très partiel | Absent |
| `shape-outside`, `shape-margin`, `shape-image-threshold`, `shape()` | Contournement de forme | Baseline (`shape()` depuis février 2026) | Absent |
| `shape-inside`, `shape-padding` | Formes internes | Proposition (CSS Shapes 2) | Absent |
| `wrap-flow`, `wrap-through` | CSS Exclusions | Proposition abandonnée | Absent |
| `float: top` / `float: bottom`, `float-reference`, `float-defer` | Page floats | Proposition | Absent |
| `anchor()`, `anchor-size()`, `position-area`, `position-visibility`, `anchor-scope` | Anchor positioning | Baseline 2026 / expérimental | Absent |
| `anchor-name`, `position-anchor`, `position-try-order` | Nommage et ordre des ancres | Baseline 2026 | Reconnu non rendu (champs jamais lus) |
| `@position-try` | Positions de repli nommées | Baseline 2026 | Partiel (boîtes absolues/fixes) |
| `contain`, `content-visibility` | Containment de rendu | Baseline | Reconnu non rendu |
| `container-type: scroll-state`, `@container scroll-state(stuck/snapped/scrollable/scrolled)` | Requêtes d'état de scroll | Expérimental (Chromium) | Absent |
| `cqw`, `cqh`, `cqi`, `cqb`, `cqmin`, `cqmax` | Unités de conteneur | Baseline | Absent (non résolues par le layout) |
| `env()`, `env(safe-area-inset-*)` | Variables d'environnement | Baseline | Absent |
| `overflow-clip-margin` | Marge de peinture au-delà du clip | Standardisé (support variable) | Absent |
| `overscroll-behavior` | Chaînage du scroll | Baseline | Absent |
| `scroll-behavior`, `scroll-margin-*`, `scroll-padding-*`, `scroll-snap-stop` | Détails du défilement et du snap | Baseline | Absent |
| `scrollbar-gutter` | Gouttière de scrollbar réservée | Baseline | Reconnu non rendu (champ jamais lu) |
| `scroll-marker-group`, `::scroll-marker`, `::scroll-button()`, `:target-current` | Carrousels natifs | Expérimental (Chromium) | Absent |
| `::scrollbar`, `::scrollbar-thumb`, `::scrollbar-track` | Scrollbar stylable standard | Proposition | Absent |
| `reading-flow`, `reading-order` | Ordre de lecture et de focus | Expérimental (Chrome 137+, Safari 26.4, Firefox flag) | Absent |
| `field-sizing` | Taille des champs selon le contenu | Baseline (juin 2026) | Absent |
| `calc-size()`, `interpolate-size` | Calcul et interpolation vers les tailles intrinsèques | Expérimental (Chromium 129+) | Absent |
| `display-visibility` | Contrôle de la génération de boîte | Proposition (WD du 3 décembre 2026) | Absent |
| `layout()`, Houdini Layout API | Layout custom en worklet | Expérimental (Chromium) | Absent |
| `aspect-ratio: auto <ratio>`, `<ratio> x / y` | Ratios complets | Baseline | Partiel (numérique seulement) |

Sources principales de cette section : [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display), [MDN grid-template-columns](https://developer.mozilla.org/en-US/docs/Web/CSS/grid-template-columns), [CSS Grid 3](https://drafts.csswg.org/css-grid-3/), [CSS Gap Decorations 1](https://drafts.csswg.org/css-gaps-1/), [CSS Tables 3](https://drafts.csswg.org/css-tables-3/), [CSS Multicol 2](https://drafts.csswg.org/css-multicol-2/), [CSS Shapes 2](https://drafts.csswg.org/css-shapes-2), [CSS Anchor Positioning 1](https://drafts.csswg.org/css-anchor-position-1/), [CSS Overflow 5](https://drafts.csswg.org/css-overflow-5/), [MDN reading-flow](https://developer.mozilla.org/en-US/docs/Web/CSS/reading-flow).

## Peinture, couleur, effets et images : la couleur moderne et les masques sont absents

Le rendu de peinture est le point où la profondeur est la plus inégale : Ruo peint des gradients et des bordures, mais ne comprend ni `oklch()`, ni `color-mix()`, ni `currentColor`, et n'a aucun masque. Les styles de bordure et de décoration sont souvent acceptés sans être rendus, ce qui donne une fausse impression de support.

| Fonctionnalité CSS | Description | Statut CSS au 12/12/2026 | Statut Ruo |
|---|---|---|---|
| `oklch()`, `oklab()`, `lab()`, `lch()`, `color()`, `color-mix()`, `light-dark()`, couleurs relatives (`rgb(from …)`), `contrast-color()` | Couleurs modernes et mélange | Baseline (2023-2026, `contrast-color()` avril 2026) | Absent |
| `currentColor` | Couleur courante héritée | Baseline | Absent |
| Couleurs système (`Canvas`, `CanvasText`, `ButtonFace`, `Highlight`…) | Couleurs d'interface | Baseline | Absent |
| `device-cmyk()`, `@color-profile` | Profils ICC et impression CMYK | Proposition (aucun navigateur) | Absent |
| `rec2100-pq`, `rec2100-hlg`, `rec2100-linear`, `jzazbz`, `jzczhz`, `ictcp` | Espaces HDR | Proposition / expérimental (flag) | Absent |
| `color-scheme` | Schéma clair/sombre | Baseline | Backend spécifique (chrome GSk) |
| `color-adjust` | Ancien ajustement couleur | Obsolète | Absent |
| `background-clip`, `background-origin`, `background-position`, `background-size`, `background-repeat`, `background-attachment`, `background-blend-mode` | Longhands de fond | Baseline | Absent |
| `background-image: url()` | Image de fond | Baseline | Absent (jamais rendu) |
| `image-set()`, `cross-fade()`, `element()`, `paint()`, `image()` | Images CSS | Baseline (`image-set()`), expérimental, proposition | Absent |
| `image-rendering` | Qualité de redimensionnement d'image | Baseline | Absent |
| `object-view-box` | Cadre de vue d'une image | Expérimental / Limited (Chrome, Safari 27.3, pas Firefox) | Absent |
| `image-resolution` | Résolution d'image | Proposition (aucun navigateur) | Absent |
| `video-dynamic-range` | Plage dynamique vidéo | Expérimental (Firefox surtout) | Absent |
| `border-image`, `border-image-source`, `border-image-slice`, `border-image-width`, `border-image-outset`, `border-image-repeat` | Bordure image | Baseline | Backend spécifique (Skia) |
| `border-style` complet (`dashed`, `dotted`, `double`, `groove`, `ridge`, `inset`, `outset`) | Styles de bordure | Baseline | Reconnu non rendu (rendu principalement `solid`) |
| `border-top-style`, `border-right-style`, `border-bottom-style`, `border-left-style` | Style par côté | Baseline | Absent |
| `border-top-left-radius`, `border-top-right-radius`, `border-bottom-right-radius`, `border-bottom-left-radius`, syntaxe elliptique `x / y` | Coins individuels et elliptiques | Baseline | Absent / Partiel (`border-radius` uniforme seulement) |
| `corner` shorthand, `corner-top-left-shape`, `corner-start-end-shape` | Longhands de coins façonnés | Expérimental (Chrome 139+, `corner` derrière flag) | Absent |
| `border-shape` | Bordure dessinée selon une forme | Expérimental (Chrome 147) | Absent |
| `mask`, `mask-image`, `mask-mode`, `mask-position`, `mask-size`, `mask-repeat`, `mask-origin`, `mask-clip`, `mask-composite`, `mask-border` | Masques et masque de bordure | Baseline (`mask`), expérimental (`mask-border`) | Absent |
| `clip-path: path()`, `clip-path: url()`, `clip-path: shape()`, `clip-path: rect()`, `clip-path: xywh()`, `<geometry-box>`, `fill-rule` | Découpe complète | Baseline (partiel pour `rect()`/`xywh()`) | Absent (sous-ensemble inset/circle/ellipse/polygon) |
| `paint-order` | Ordre de peinture | Baseline (mars 2024) | Absent |
| `mix-blend-mode`, `isolation` | Composition et isolation | Baseline | Absent |
| `backdrop-filter` | Filtre de l'arrière-plan | Baseline (septembre 2024) | Backend spécifique (Cairo vrai ; Skia partiel ; GSk impossible) |
| `filter: url()` (filtres SVG) | Filtres SVG | Baseline | Absent (fonctions sous-ensemble seulement) |
| `text-shadow` | Ombre de texte | Baseline | Backend spécifique (Cairo) |
| `text-decoration-style` (`wavy`, `double`, `dotted`, `dashed`) | Styles de décoration | Baseline | Reconnu non rendu |
| `outline-style`, `outline-style: auto` | Style de contour | Baseline | Absent / Partiel |
| `box-shadow` complet (multiples, `spread`, `currentColor`) | Ombres de boîte | Baseline | Partiel |
| `opacity` | Opacité | Baseline | Partiel |
| `accent-color`, `caret-color`, `caret-shape`, `caret-animation`, `appearance`, `appearance: base-select` | Contrôles natifs | Baseline / expérimental | Absent |
| `forced-color-adjust`, `print-color-adjust` | Ajustements d'impression et de contraste forcé | Baseline | Absent |
| `scrollbar-color`, `scrollbar-width` | Scrollbars | Baseline (décembre 2024-2025) | Partiel (champs présents) |

Sources principales de cette section : [MDN backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter), [CSS Color 4](https://www.w3.org/TR/css-color-4/), [CSS Color 5](https://www.w3.org/TR/2026/WD-css-color-5-20261029), [MDN mask-image](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image), [CSS Borders 4](https://drafts.csswg.org/css-borders-4/), [MDN corner-shape](https://css.dev/properties/corner-shape), [MDN @color-profile](https://developer.mozilla.org/en-US/docs/Web/CSS/@color-profile).

## Typographie, texte et polices : le socle oui, les fonctions avancées non

Ruo expose les propriétés typographiques de base mais ignore presque tout Fonts 4/5, les fonctions modernes de wrapping et de rognage, le ruby et les pseudo-éléments de texte. La troncature multi-ligne n'existe que sous la forme propriétaire `-webkit-line-clamp`.

| Fonctionnalité CSS | Description | Statut CSS au 12/12/2026 | Statut Ruo |
|---|---|---|---|
| `font` (shorthand) | Raccourci complet | Baseline | Absent |
| `font-style` | `normal`, `italic`, `oblique <angle>` | Baseline | Absent |
| `font-variant`, `font-variant-ligatures`, `font-variant-caps`, `font-variant-numeric`, `font-variant-east-asian`, `font-variant-alternates`, `font-variant-position`, `font-variant-emoji` | Variantes OpenType | Baseline / partiel | Absent |
| `font-stretch` / `font-width` | Largeur de police | Baseline / partiel | Absent |
| `font-size-adjust` | Ajustement de taille | Partiel | Absent |
| `font-optical-sizing`, `font-kerning`, `font-feature-settings`, `font-variation-settings`, `font-language-override`, `font-palette`, `font-synthesis` | Réglages fins de police | Baseline / partiel | Absent |
| Descripteurs `@font-face` : `local()`, `font-display`, `font-weight`, `font-style`, `size-adjust`, `ascent-override`, `tech()` | Chargement de polices | Baseline / partiel | Partiel (Skia : `url()` local + `unicode-range` seulement) |
| `@font-feature-values`, `@font-palette-values` | At-rules de polices | Partiel | Absent (at-rules ignorées) |
| `word-spacing`, `tab-size` | Espacement des mots et tabulations | Baseline | Absent |
| `text-align-last`, `text-justify` | Alignement fin | Baseline / partiel | Absent |
| `text-wrap: balance`, `text-wrap: pretty`, `text-wrap: stable`, `text-wrap-mode`, `text-wrap-style`, `white-space-collapse` | Wrapping moderne | Baseline / partiel | Absent |
| `hanging-punctuation` | Ponctuation suspendue | Expérimental (Safari) | Absent |
| `text-spacing-trim` | Compression d'espacement CJK | Expérimental (Chrome) | Absent |
| `text-autospace` | Espacement automatique entre scripts | Baseline newly available | Absent |
| `text-box`, `text-box-trim`, `text-box-edge` | Rognage typographique | Baseline (août 2026) | Absent |
| `initial-letter` | Lettrine | Standardisé (partiel) | Absent |
| `line-break` | Règles de saut de ligne | Baseline | Absent |
| `hyphenate-character`, `hyphenate-limit-chars`, `hyphenate-limit-zone`, `hyphenate-limit-lines` | Césure fine | Partiel / proposition | Absent |
| `line-clamp` standard, `block-ellipsis` | Troncature multi-lignes normalisée | Expérimental | Partiel (`-webkit-line-clamp` propriétaire) |
| `text-decoration-thickness`, `text-underline-offset`, `text-underline-position`, `text-decoration-skip-ink`, `text-decoration-inset` | Décorations de texte | Baseline / partiel | Absent |
| `text-emphasis`, `text-emphasis-style`, `text-emphasis-color`, `text-emphasis-position`, `text-emphasis-skip` | Marques d'emphase | Partiel / proposition | Absent |
| `text-combine-upright`, `text-orientation` | Écriture verticale | Partiel | Absent |
| `ruby-align`, `ruby-position`, `ruby-merge`, `ruby-overhang`, `ruby-span` | Ruby | Baseline / partiel / proposition | Absent |
| `unicode-bidi` | Contrôle bidi | Baseline | Absent |
| `quotes` | Guillemets | Baseline / partiel | Absent |
| `counter-reset`, `counter-increment`, `counter-set` | Compteurs CSS | Baseline / partiel | Partiel (`@counter-style` pour les marqueurs) |
| `content()` (GCPM), `string-set`, `leader()`, `target-counter()`, `target-counters()`, `target-text()` | Contenu généré avancé | Proposition | Absent |
| `list-style-type`, `list-style-position`, `list-style-image` | Listes | Baseline | Partiel (`position`/`image` jamais lus) |
| `::spelling-error`, `::grammar-error` | Erreurs orthographiques/grammaticales | Proposition | Absent |
| `::highlight()`, `::target-text`, `::search-text`, `::cue`, `::details-content` | Pseudo-éléments de texte | Partiel / expérimental | Absent |
| `text-size-adjust` | Ajustement mobile | Partiel | Absent |
| `text-transform: full-width`, `full-size-kana`, `math-auto` | Transformations avancées | Partiel | Partiel |
| `-webkit-text-fill-color`, `-webkit-text-stroke`, `font-smooth` | Propriétés non standard | Non standard | Absent |

Sources principales de cette section : [MDN font-variant-emoji](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-emoji), [MDN text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim), [MDN text-autospace](https://developer.mozilla.org/en-US/docs/Web/CSS/text-autospace), [MDN line-clamp](https://developer.mozilla.org/en-US/docs/Web/CSS/line-clamp), [MDN ruby-align](https://developer.mozilla.org/en-US/docs/Web/CSS/ruby-align), [CSS GCPM 3](https://drafts.csswg.org/css-gcpm-3/), [MDN hanging-punctuation](https://developer.mozilla.org/en-US/docs/Web/CSS/hanging-punctuation).

## Sélecteurs, cascade, variables et at-rules : le socle de sélection est là, les at-rules modernes non

Le moteur de sélection est étonnamment complet pour un framework, mais il plafonne sur les sélecteurs d'état natifs, le shadow DOM, les mots-clés CSS-wide et les at-rules de fonctions (`@function`, `@mixin`, `@when`). Beaucoup d'at-rules sont purement ignorées.

| Fonctionnalité CSS | Description | Statut CSS au 12/12/2026 | Statut Ruo |
|---|---|---|---|
| Combinateur `\|\|` | Colonne de table | Selectors 4, support très limité | Absent |
| `:has()` descendant et enfant | Sélecteur relationnel | Baseline (décembre 2023) | Partiel (`:has(+ …)` et `:has(~ …)` seulement) |
| `:lang()`, `:dir()` avec héritage d'ancêtre | Langue et direction | Baseline | Partiel |
| `:modal`, `:popover-open`, `:open`, `:closed`, `:fullscreen`, `:picture-in-picture`, `:autofill`, `:user-valid`, `:user-invalid`, `:in-range`, `:out-of-range`, `:default`, `:indeterminate`, `:link`, `:visited`, `:target` | Pseudo-classes d'état | Baseline / 2026 | Absent |
| `:host`, `:host()`, `:host-context()`, `::slotted()`, `::part()` | Shadow DOM | Baseline / variable | Absent |
| `:has-slotted()`, `:state()`, `:toggle()`, `:blank`, `:local-link`, `:target-within`, `:current`, `:past`, `:future`, `:navigation-source`, `:playing`, `:paused`, `:seeking`, `:buffering`, `:stalled`, `:muted`, `:volume-locked` | Pseudo-classes expérimentales ou proposition | Expérimental / proposition | Absent (`:state()` est listé comme matché, mais sans `CustomStateSet`) |
| `::backdrop`, `::file-selector-button`, `::cue`, `::target-text`, `::spelling-error`, `::grammar-error`, `::highlight()`, `::search-text`, `::details-content`, `::column` | Pseudo-éléments | Baseline / partiel / proposition | Absent |
| Class prefix selector | Préfixe de classe dans Selectors 5 | Proposition (adopté août 2026) | Absent |
| `inherit`, `initial`, `unset`, `revert`, `revert-layer`, `all` | Mots-clés CSS-wide | Baseline | Absent |
| `revert-rule` | Annulation de la règle courante | Expérimental (Chrome 2026) | Absent |
| Proximité de `@scope` | Critère de cascade | Baseline (mars 2026) | Partiel (pas de proximité) |
| `@property` avec `syntax` validée | Propriétés typées | Baseline (juillet 2024) | Partiel (`syntax` stockée, non validée) |
| `@import layer()`, `@import supports()` | Import avec couche et condition | Baseline | Partiel (non interprétés) |
| `@function` | Fonctions CSS `--name()` | Expérimental (Chrome/Edge 139) | Absent |
| `@mixin` | Mixins CSS | Proposition | Absent (`@apply` non standard est, lui, supporté) |
| `@when` / `@else`, `@custom-media`, `@custom-selector` | Conditions et alias | Proposition / expérimental | Absent |
| `@namespace`, `@charset`, `@document`, `@color-profile`, `@font-feature-values`, `@font-palette-values`, `@margin`, `@viewport` | At-rules diverses | Baseline / obsolète / proposition | Absent (ignorées) |
| `@container style()`, `@container scroll-state()` | Container queries avancées | Support variable / expérimental | Absent |
| `env()` | Variables d'environnement | Baseline | Absent |
| `attr()` typé | Attributs typés dans toute propriété | Expérimental (Chromium) | Absent |
| `round()`, `mod()`, `rem()`, `abs()`, `sign()`, `pow()`, `sqrt()`, `hypot()`, `log()`, `exp()`, `sin()`, `cos()`, `tan()`, `asin()`, `acos()`, `atan()`, `atan2()` | Fonctions mathématiques | Baseline | Absent (`calc/min/max/clamp` seulement) |
| `progress()`, `random()`, `sibling-count()`, `sibling-index()` | Fonctions de valeurs 2026 | Baseline 2026 (`random()` : statut contradictoire) | Absent |
| `if()` | Conditionnel en ligne | Expérimental (Chrome 137) | Absent |
| `toggle()` | Valeurs conditionnées par toggle | Proposition | Absent |
| `media-progress()`, `container-progress()`, `first-valid()`, `random-item()` | Fonctions de valeurs | Proposition | Absent |
| `@supports selector()`, `font-tech()`, `font-format()`, `at-rule()`, `named-feature()` | Conditions de support | Baseline / 2026 | Absent (conditions de propriété seulement) |
| `@media (resolution)`, `(aspect-ratio)`, `(color)`, `(color-index)`, `(monochrome)`, `(color-gamut)`, `(dynamic-range)`, `(prefers-contrast)`, `(forced-colors)`, `(prefers-reduced-transparency)`, `(prefers-reduced-data)`, `(scripting)`, `(update)`, `(overflow-block)`, `(overflow-inline)`, `(grid)`, `(device-posture)`, `(horizontal-viewport-segments)`, `(vertical-viewport-segments)` | Media features | Baseline / variable / proposition | Absent (`Environment` statique par défaut) |
| `@media` syntaxe de plage (`width > 600px`) | Media queries de plage | Baseline | Partiel |

Sources principales de cette section : [MDN :has](https://developer.mozilla.org/en-US/docs/Web/CSS/:has), [MDN @scope](https://developer.mozilla.org/en-US/docs/Web/CSS/@scope), [MDN @property](https://developer.mozilla.org/en-US/docs/Web/CSS/@property), [MDN @function](https://developer.mozilla.org/en-US/docs/Web/CSS/@function), [CSS Conditional 5](https://drafts.csswg.org/css-conditional-5), [CSS Extensions](https://drafts.csswg.org/css-extensions-1/), [MDN random()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/random), [Selectors Level 5](https://w3.org/TR/selectors-5).

## Animations, transitions, timelines et view transitions : les view transitions sont inertes

Ruo sait animer et transitionner un sous-ensemble, et le chemin Skia gère les timelines de scroll et de vue ; mais les view transitions ne sont que stockées, les longhands d'animation ne sont presque pas consommés, et `allow-discrete`/`overlay` manquent.

| Fonctionnalité CSS | Description | Statut CSS au 12/12/2026 | Statut Ruo |
|---|---|---|---|
| `transition-behavior: allow-discrete` | Transition des propriétés discrètes | Baseline (août 2024) | Reconnu non rendu (champ jamais lu) |
| `overlay` (dans `transition-property`) | Maintien dans le top layer pendant l'animation | Expérimental (Chromium) | Absent |
| Longhands `animation-name`, `animation-duration`, `animation-timing-function`, `animation-delay`, `animation-iteration-count`, `animation-direction`, `animation-fill-mode`, `animation-play-state`, `animation-composition`, et `transition-property`/`duration`/`timing-function`/`delay` | Longhands séparés | Baseline | Partiel : seuls `animation-timeline` et `animation-range-*` ont un consommateur identifié (`runtime.py`) |
| `cubic-bezier()`, `steps(jump-start/jump-end/jump-none/jump-both)`, `linear()` | Fonctions d'easing | Baseline | Partiel (easing simplifié) |
| `spring()` | Easing ressort | Proposition (CSSWG #280) | Absent |
| `animation-composition` | `replace`, `add`, `accumulate` | Baseline | Reconnu non rendu (champ jamais lu) |
| `animation-trigger`, `timeline-trigger`, `event-trigger`, `trigger-scope` | Animation Triggers Level 1 | Proposition (FPWD 20 octobre 2026) | Absent |
| `scroll()`, `view()`, `scroll-timeline-name`, `scroll-timeline-axis`, `view-timeline-name`, `view-timeline-axis`, `view-timeline-inset`, `animation-timeline`, `animation-range-start`, `animation-range-end` | Scroll-driven animations | Baseline newly available (Firefox 159, octobre 2026) | Partiel (chemin Skia seulement) |
| `timeline-scope` (dont `all`) | Portée des timelines nommées | Baseline / partiel pour `all` | Absent |
| `@scroll-timeline` | Ancienne at-rule de timeline | Obsolète | Supporté (Skia, réécrit en `animationTimeline`) : divergence |
| `view-transition-name`, `view-transition-class`, `::view-transition`, `::view-transition-group()`, `::view-transition-image-pair()`, `::view-transition-old()`, `::view-transition-new()`, `@view-transition`, `:active-view-transition`, `:active-view-transition-type()` | View Transitions Level 1/2 | Baseline same-document (octobre 2025) ; cross-document partiel | Absent (`@view-transition` stocké, aucun effet) |
| `view-transition-group`, `view-transition-scope` | Groupes imbriqués et portée | Expérimental (Chrome 140/147) | Absent |
| `@starting-style` | Styles initiaux d'entrée | Baseline (août 2024) | Partiel (au montage, Skia) |
| `@keyframes` et animations sur GSk/Toga | Animations CSS | Baseline | Backend spécifique (Skia/Cairo seulement) |

Sources principales de cette section : [MDN transition-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-behavior), [MDN @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style), [MDN animation-range](https://developer.mozilla.org/en-US/docs/Web/CSS/animation-range), [W3C Animation Triggers](https://w3.org/news/2026/first-public-working-draft-animation-triggers), [MDN view-transition-scope](https://developer.mozilla.org/en-US/docs/Web/CSS/view-transition-scope), [web.dev Baseline entry animations](https://web.dev/blog/baseline-entry-animations).

## Motion et offset : un suivi de chemin limité à Skia

Le motion path est exposé mais rendu uniquement par Skia ; les transformations 3D et les propriétés individuelles `translate`/`rotate`/`scale` sont partielles ou absentes.

| Fonctionnalité CSS | Description | Statut CSS au 12/12/2026 | Statut Ruo |
|---|---|---|---|
| `offset`, `offset-path`, `offset-distance`, `offset-rotate`, `offset-anchor`, `offset-position` | Motion Path Level 1 | Baseline widely available | Backend spécifique (Skia) |
| `offset-path: shape()`, `<coord-box>` (`content-box`, `fill-box`, `view-box`…) | Valeurs récentes de chemin | Baseline / support partiel | Absent (aucune valeur récente documentée) |
| `motion-path`, `motion` | Anciens noms de `offset-path`/`offset` | Obsolète | Absent (Ruo utilise `offset-*`) |
| `transform-box` | Boîte de référence des transformations | Baseline | Absent |
| `translate`, `rotate`, `scale` (propriétés individuelles) | Transformations séparées | Baseline (août 2022) | Absent (fonctions dans `transform` seulement) |
| `perspective`, `perspective-origin`, `transform-style` | 3D et préservation de perspective | Baseline | Reconnu non rendu (champs jamais lus) |
| `backface-visibility` | Face arrière | Baseline | Backend spécifique (Skia) |
| `matrix3d()`, `rotate3d()`, `rotateX()`, `rotateY()`, `translateZ()`, `translate3d()`, `scale3d()` | Transformations 3D | Baseline | Partiel (projection 3D Skia ; GSk affine 2D) |
| `will-change` | Indice d'optimisation | Baseline | Absent |

Sources principales de cette section : [MDN offset](https://developer.mozilla.org/en-US/docs/Web/CSS/offset), [MDN offset-path](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-path), [MDN transform](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform).

## Les incertitudes de sources, signalées plutôt que tranchées

Plusieurs statuts divergent selon les sources consultées, et certains champs Ruo ne sont pas documentés backend par backend. Ce rapport les signale au lieu de choisir arbitrairement.

| Sujet | Divergence | Ce que le rapport retient |
|---|---|---|
| `random()` | MDN annonce un Baseline en novembre 2026 ; d'autres sources disent Firefox non livré | Statut « Baseline 2026 » avec la contradiction signalée |
| `:state()` et `:closed` | Sources secondaires Baseline ; MDN/caniuse variables | « Expérimental / proposition, à revérifier » |
| `content-visibility` | Date Baseline 2024 (Safari 18.1) ou 2025 selon les sources | « Baseline » sans date affirmée |
| `::scroll-marker` / `::scroll-button()` | Safari 19 pour une source, non supporté pour une autre | « Expérimental Chromium » |
| `accent-color` | MDN/caniuse favorable ; un relevé le classe Limited à cause du contraste Chrome Android | « Baseline / expérimental » |
| `scrollbar-gutter` | Dates 2024 ou février 2025 | « Baseline » sans date affirmée |
| `object-view-box` | caniuse : Safari 27.3-TP ; BCD : 27.3 | « Safari 27.3, à confirmer » |
| `corner-shape` | Safari 27.3 en bêta au 3 décembre 2026 ; pas de version Firefox stable | « Expérimental » |
| `timeline-scope: all` | MDN/BCD : Chrome derrière flag ; css-tricks : support marginal | « Support partiel » |
| `offset-path: shape()` / `<coord-box>` | MDN documente sans statut Baseline par valeur | « Support partiel » |
| `float`, `clear`, `direction`, `scrollbar-*` dans Ruo | Champs présents dans `Style`, couverture backend non documentée par l'inventaire | « Partiel, à instrumenter » |
| `memoires/CSS-GAPS.md` | Annonce 123 champs / 87 alias / 303 tests ; l'inventaire et l'import vérifient 185 / 241 | Chiffres du mémo écartés |
| Statuts CSS 2025-2026 | Les notes s'appuient souvent sur des blogs secondaires (Botmonster, css.dev, web-platform-dx) | Fiables pour l'ordre de grandeur, à revérifier sur MDN BCD/caniuse avant décision |

## Conclusion

Le vrai constat n'est pas « Ruo ne fait pas de CSS » : c'est que Ruo fait du CSS 2015 très proprement et du CSS 2026 très partiellement. La surface d'acceptation (185 champs, 241 alias) masque des champs inertes : la priorité d'ingénierie n'est donc pas d'ajouter de nouvelles propriétés, mais de **fermer la boucle entre champ, parser et renderer** pour chaque ligne de l'inventaire, puis de traiter les familles structurantes manquantes (modes d'écriture et logique, tables, multicol, masques, couleur moderne, view transitions). Les fonctionnalités expérimentales et les propositions CSSWG/WICG recensées ici ne devraient entrer que comme améliorations progressives protégées par `@supports` : elles changent de nom et de statut trop vite (`masonry` → `grid-lanes`, `contain: view-transition` → `view-transition-scope`) pour devenir des dépendances. Enfin, aucun rapport de ce type ne prouve la parité : chaque ligne « Partiel » ou « Backend spécifique » demanderait un test de rendu par backend, ce que l'inventaire actuel ne fournit pas encore.
