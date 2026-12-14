# Typographie, texte et polices CSS — inventaire au 12 décembre 2026

> Notes de recherche destinées à la rédaction du rapport d'écarts du framework Ruo.
> Aucune hypothèse sur ce que Ruo supporte : ce document inventorie uniquement la plateforme CSS.
> **Méthode** : les statuts marqués ✅ ont été vérifiés par recherche web le 12/12/2026 ; les autres
> proviennent de connaissances antérieures et sont explicitement marqués « à re-vérifier ».
> Convention de statut : **[Baseline]** = standardisé et disponible dans les navigateurs récents ;
> **[Partiel]** = standardisé mais support incomplet ; **[Expérimental]** = flag / origin trial / un seul moteur ;
> **[Proposition]** = brouillon CSSWG, pas d'implémentation ; **[Obsolète]** = déprécié/legacy.
> Les noms CSS restent en anglais exact.

---

## Q1. Propriétés de police : `font-*`, polices variables, palettes

### Takeaway
Le socle `font-*` est Baseline, mais une longue traîne de propriétés Fonts 4/5 reste partielle :
`font-variant-emoji` manque à Safari, `font-palette`/`@font-palette-values` et `font-variant-alternates`
sont inégalement implémentés, et les valeurs multi-mots de `font-size-adjust` relèvent de Fonts 5.

### Cited Findings
- **`font` (shorthand)** [Baseline] : remet à zéro les longhands `font-style`, `font-variant`, `font-weight`, `font-stretch`, `font-size`, `line-height`, `font-family`. Source : MDN, https://developer.mozilla.org/en-US/docs/Web/CSS/font
- **`font-family`** [Baseline] : listes de familles, noms entre guillemets, familles génériques `serif`, `sans-serif`, `monospace`, `cursive`, `fantasy` ; génériques Fonts 4 : `system-ui`, `ui-serif`, `ui-sans-serif`, `ui-monospace`, `ui-rounded`, `math`, `emoji`, `fangsong`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-family
- **`font-style`** [Baseline] : `normal | italic | oblique <angle>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-style
- **`font-weight`** [Baseline] : mots-clés + `<number>` 1–1000 ; des plages numériques sont admises dans `@font-face` et pour les polices variables. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight
- **`font-width` / `font-stretch`** [Partiel] : Fonts 4 renomme `font-stretch` en `font-width` ; l'ancien nom reste un alias. `font-width` est très récent, à re-vérifier dans les moteurs. Source : https://drafts.csswg.org/css-fonts-4/#font-width-prop
- **`font-size`** [Baseline] : mots-clés `xx-small`…`xxx-large`, `larger`/`smaller`, `<length-percentage>` ; le mot-clé `math` (échelle mathématique) existe en Fonts 4 et dépend du support du moteur. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-size
- **`font-size-adjust`** [Partiel] : `none | <number>` largement supporté ; les valeurs `ex-height | cap-height | ch-width | ic-width | ic-height` (syntaxe à deux valeurs) sont Fonts 5 et plus récentes. Source : https://drafts.csswg.org/css-fonts-5/#font-size-adjust-prop
- **`font-optical-sizing`** [Baseline] : `auto | none`, active l'axe `opsz`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-optical-sizing
- **`font-kerning`** [Baseline] : `auto | normal | none`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-kerning
- **`font-feature-settings`** [Baseline] : `normal | <feature-tag-value>#` (OpenType). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings
- **`font-variation-settings`** [Baseline] : `normal | [ <string> <number> ]#` pour les polices variables. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings
- **`font-variant` (shorthand)** [Baseline] et longhands :
  - `font-variant-ligatures` [Baseline/Partiel] : `common-ligatures`, `no-common-ligatures`, `discretionary-ligatures`, `historical-ligatures`, `contextual`, `no-contextual`.
  - `font-variant-caps` [Baseline/Partiel] : `small-caps`, `all-small-caps`, `petite-caps`, `all-petite-caps`, `unicase`, `titling-caps`.
  - `font-variant-numeric` [Baseline] : `lining-nums`, `oldstyle-nums`, `proportional-nums`, `tabular-nums`, `diagonal-fractions`, `stacked-fractions`, `ordinal`, `slashed-zero`.
  - `font-variant-east-asian` [Partiel] : `jis78`, `jis83`, `jis90`, `jis04`, `simplified`, `traditional`, `full-width`, `proportional-width`, `ruby`.
  - `font-variant-alternates` [Partiel] : `historical-forms`, `stylistic()`, `styleset()`, `character-variant()`, `swash()`, `ornaments()`, `annotation()` ; dépend de `@font-feature-values`.
  - `font-variant-position` [Partiel] : `normal | sub | super`.
  - Sources : https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-ligatures ; https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-caps ; https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric ; https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-east-asian ; https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-alternates ; https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-position
- **`font-variant-emoji`** ✅ [Partiel] : `normal | text | emoji | unicode`. Vérifié : Chrome 131+, Firefox 141+, Safari uniquement en Technology Preview (pas de stable), pas d'iOS. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-emoji
- **`font-synthesis` (shorthand)** [Partiel] : longhands `font-synthesis-weight`, `font-synthesis-style`, `font-synthesis-small-caps`, `font-synthesis-position` ; le support de `position` est le plus rare. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-synthesis
- **`font-language-override`** [Partiel] : `normal | <string>`, surtout utile pour les fonctions OpenType dépendantes de la langue. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-language-override
- **`font-palette`** [Partiel] : `normal | light | dark | <palette-identifier>` ; `<palette-identifier>` renvoie à `@font-palette-values`. `light`/`dark` dépendent du support de `base-palette`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-palette

### Inferences
- Le cœur typographique (famille, taille, graisse, style, interlettrage, features OpenType) est sûr pour Ruo ; les fonctions « avancées » (emoji, palettes, alternates, langue) doivent être traitées comme optionnelles avec détection de support.

### Gaps
- Versions exactes de `font-size-adjust` (syntaxe 2 valeurs), `font-width`, `font-synthesis-position`, `font-variant-position`, `@font-feature-values` : non vérifiées le 12/12/2026 ; à consulter sur caniuse/MDN avant de conclure à un manque.
- Aucune donnée récupérée sur l'état 2026 de « State of CSS » pour ces propriétés.

---

## Q2. Descripteurs `@font-face`, at-rules de polices, polices variables et couleur, chargement

### Takeaway
`@font-face` et `font-display` sont Baseline ; `src: … tech()` et `@supports font-tech()` sont disponibles dans les moteurs modernes (Chrome 108+, Firefox 105+ pour `format()` ✅), mais `@font-feature-values`
et `@font-palette-values` restent inégalement supportés selon les moteurs.

### Cited Findings
- **`@font-face`** [Baseline] : descripteurs `font-family`, `src`, `font-style`, `font-weight`, `font-stretch`/`font-width`, `font-display`, `unicode-range`, `font-feature-settings`, `font-variation-settings`, `font-language-override`, `font-named-instance`, `ascent-override`, `descent-override`, `line-gap-override`, `size-adjust`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face
- **`src`** ✅ [Baseline] : `local(<font-face-name>)`, `url()`, `format()`, `tech()`. `format(keyword)` : Chrome/Edge 108+, Firefox 105+, Opera 94+, Safari depuis longtemps ✅. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/src
- **`tech()`** [Partiel] : mots-clés `features-opentype`, `features-aat`, `features-graphite`, `color-colrv0`, `color-colrv1`, `color-svg`, `color-sbix`, `color-cbdt`, `variations`, `palettes`, `incremental`. Testable via `@supports font-tech(...)`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/src
- **`format()`** : mots-clés `woff`, `woff2`, `truetype`, `opentype`, `collection`, `embedded-opentype`, `svg` (SVG fonts sont obsolètes et retirés des moteurs modernes). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/src
- **`font-display`** [Baseline] : `auto | block | swap | fallback | optional` ; contrôle du comportement de chargement (block period, swap period). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-display
- **`unicode-range`** [Baseline] : plages `U+0-7F`, `U+4??` ; permet le découpage de polices et le fallback par caractère. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/unicode-range
- **`size-adjust`** [Partiel] : pourcentage appliqué aux glyphes et métriques ; sert à aligner les polices de fallback (anti-CLS). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/size-adjust
- **`ascent-override`, `descent-override`, `line-gap-override`** [Partiel] : pourcentages ou `normal` ; surchargent les métriques verticales. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override
- **`@font-feature-values`** [Partiel] : at-rule + règles `@swash`, `@ornaments`, `@annotation`, `@stylistic`, `@styleset`, `@character-variant`, descripteur `font-display` ; active les fonctions `font-variant-alternates`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/@font-feature-values
- **`@font-palette-values`** [Partiel] : descripteurs `font-family`, `base-palette`, `override-colors` ; cible les polices couleur COLR. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/@font-palette-values
- **`@supports font-tech()` / `font-format()`** [Partiel] : conditions de support dans `@supports` (CSS Conditional 4 / Fonts 4). Source : https://drafts.csswg.org/css-conditional-4/#at-supports
- **Polices variables** [Baseline] : axes standard `wght`, `wdth`, `ital`, `slnt`, `opsz` ; `font-variation-settings` pour axes custom. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings
- **Polices couleur** [Partiel] : COLRv0/COLRv1, CBDT/CBLC, sbix, SVG-in-OpenType ; sélection via `tech(color-*)`, `font-palette`, `@font-palette-values`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/font-palette
- **Font Loading API** (hors CSS mais liée) : `document.fonts`, `FontFace`, `document.fonts.ready`, `FontFaceSet.load()` ; CSS Font Loading 3 est une REC. Source : https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet
- **`@font-face` et polices système** : `local()` est souvent restreint/privacy-limited par les navigateurs (à re-vérifier moteur par moteur). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/src

### Inferences
- Pour Ruo, `font-display: swap` + `size-adjust`/overrides de métriques sur une police de fallback constituent le socle moderne anti-CLS ; `tech()`/`@supports font-tech()` permettent une dégradation propre des polices couleur et variables.
- `@font-feature-values` et `@font-palette-values` ne doivent pas être supposés disponibles partout ; prévoir un fallback `font-feature-settings` / palette par défaut.

### Gaps
- Support exact 2026 de `@font-feature-values` et `@font-palette-values` par moteur non vérifié ; versions de `size-adjust`/overrides non vérifiées.
- Comportement de `local()` (liste blanche de polices système) non vérifié.

---

## Q3. Mise en page du texte : interlignage, alignement, retour à la ligne, césure, écriture verticale, ruby

### Takeaway
Le socle (`line-height`, `letter-spacing`, `word-spacing`, `text-align`, `white-space`, `word-break`, `overflow-wrap`, `direction`, `writing-mode`, `vertical-align`) est Baseline. Les nouveautés les plus significatives sont `text-wrap: balance` (Baseline 2024), `white-space-collapse`/`text-wrap-mode` (Baseline ✅), `ruby-position` (Baseline déc. 2024 ✅) et `ruby-align` (Baseline newly available ✅) ; `text-wrap: pretty` manque à Firefox ✅ et `line-clamp` standard reste expérimental ✅.

### Cited Findings
- **`line-height`** [Baseline] : `normal | <number> | <length> | <percentage>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/line-height
- **`letter-spacing`** [Baseline] : `normal | <length>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing
- **`word-spacing`** [Baseline/Partiel] : `normal | <length>` ; `<percentage>` (Text 4) plus récent. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/word-spacing
- **`tab-size`** [Baseline] : `<number> | <length>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/tab-size
- **`text-indent`** [Baseline] : `<length-percentage>`, `each-line`, `hanging` ; `each-line`/`hanging` sont Text 3 et inégalement supportés. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-indent
- **`text-align`** [Baseline] : `start | end | left | right | center | justify | match-parent` ; `match-parent` partiel. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-align
- **`text-align-last`** [Baseline/Partiel] : `auto | start | end | left | right | center | justify | match-parent`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-align-last
- **`text-justify`** [Partiel] : `auto | inter-word | inter-character | none` ; support moteur inégal. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-justify
- **`text-wrap` (shorthand)** [Baseline] : `wrap | nowrap | balance | pretty | stable` ; `balance` Baseline newly available 2024. `pretty` ✅ : Chrome 117+, Safari 26+, Firefox aucun ; `stable` à re-vérifier. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap ; https://caniuse.com/css-text-wrap-balance
- **`text-wrap-mode`** [Baseline] : `wrap | nowrap`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap-mode
- **`text-wrap-style`** [Partiel] : `auto | balance | pretty | stable`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap-style
- **`white-space`** [Baseline] ✅ : shorthand `white-space-collapse` + `text-wrap-mode` ; Chrome 114+, Firefox 124+, Safari 18+ pour les formes modernes. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/white-space
- **`white-space-collapse`** ✅ [Baseline] : `collapse | preserve | preserve-breaks | preserve-spaces | break-spaces` ; Chrome 114+, Firefox 124+, Safari 17.4+. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/white-space-collapse
- **`word-break`** [Baseline] : `normal | break-all | keep-all | break-word` ; `break-word` est déprécié au profit de `overflow-wrap: anywhere`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/word-break
- **`overflow-wrap`** [Baseline] : `normal | break-word | anywhere` ; alias historique `word-wrap`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-wrap
- **`line-break`** [Partiel] : `auto | loose | normal | strict | anywhere`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/line-break
- **`hyphens`** [Partiel] : `none | manual | auto` ; `auto` dépend du dictionnaire de langue et de la plateforme. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/hyphens
- **`hyphenate-character`** [Partiel] : `auto | <string>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/hyphenate-character
- **`hyphenate-limit-chars`** [Partiel] : `auto | <integer>{1,3}`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/hyphenate-limit-chars
- **`hyphenate-limit-zone`, `hyphenate-limit-lines`, `hyphenate-limit-last`** [Proposition] : Text 4, pas de support navigateur connu. Source : https://drafts.csswg.org/css-text-4/#hyphenation
- **`line-clamp`** ✅ [Expérimental] : `none | <integer>` ; le `-webkit-line-clamp` préfixé est universel, mais le `line-clamp` standard n'est encore que dans Safari Technology Preview ✅ ; `block-ellipsis` : `auto | no-ellipsis | <string>` et `max-lines` en dérivent (CSS Overflow 3/4). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/line-clamp ; https://chromestatus.com/feature/4885575595458560
- **`block-ellipsis`** ✅ [Expérimental] : Safari TP seulement (via MDN `line-clamp`). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/line-clamp
- **`text-overflow`** [Baseline] : `clip | ellipsis | <string>` ; `<string>` plus rare. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-overflow
- **`direction`** [Baseline] : `ltr | rtl`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/direction
- **`unicode-bidi`** [Baseline] : `normal | embed | isolate | bidi-override | isolate-override | plaintext`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/unicode-bidi
- **`writing-mode`** [Baseline] : `horizontal-tb | vertical-rl | vertical-lr | sideways-rl | sideways-lr` ; `sideways-*` surtout Firefox. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode
- **`text-orientation`** [Baseline/Partiel] : `mixed | upright | sideways`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-orientation
- **`vertical-align`** [Baseline] : mots-clés `baseline`, `sub`, `super`, `text-top`, `text-bottom`, `middle`, `top`, `bottom`, `<length>`, `<percentage>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/vertical-align
- **`text-combine-upright`** [Partiel] : `none | all | digits <integer>` ; tate-chū-yoko en écriture verticale. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-combine-upright
- **`ruby-position`** ✅ [Baseline] : `over | under | alternate | inter-character` ; Baseline newly available depuis décembre 2024 (Safari 18.2, Chrome 84+, Firefox 38+). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/ruby-position
- **`ruby-align`** ✅ [Baseline] : `start | center | space-between | space-around` ; Baseline newly available (Chrome 128+). Source : https://web.dev/blog/baseline-ruby-align ; https://developer.chrome.com/blog/line-breakable-ruby
- **`ruby-merge`** [Proposition/Partiel] : `separate | merge | auto` ; CSS Ruby 1/2, support quasi nul. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/ruby-merge
- **`ruby-overhang`** [Proposition] : `auto | none | spaces` ; CSS Ruby, pas de support navigateur connu. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/ruby-overhang
- **`ruby-span`** (CSS Ruby 2) [Proposition] : `attr(...)` / `none` / `<integer>` ; non implémenté. Source : https://drafts.csswg.org/css-ruby-2/#ruby-span-property
- **`text-size-adjust`** [Partiel] : ajustement de taille sur mobile ; longtemps préfixé `-webkit-text-size-adjust`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-size-adjust

### Inferences
- `text-wrap: balance` est le seul « nouveau » comportement de wrap vraiment Baseline ; `pretty` doit rester une amélioration progressive.
- Le truncation multi-ligne standard (`line-clamp` non préfixé, `block-ellipsis`) reste un trou d'interopérabilité en décembre 2026 : les implémentations doivent continuer à comprendre `-webkit-line-clamp`.
- Le ruby est désormais correctement stylable (`ruby-position`, `ruby-align`) mais `ruby-merge`/`ruby-overhang`/`ruby-span` sont des propositions.

### Gaps
- Support exact de `text-wrap: stable`, `text-indent: hanging`, `text-justify: inter-character`, `hyphenate-*`, `text-overflow: <string>`, `line-break: anywhere` non vérifié le 12/12/2026.
- `max-lines` : statut d'implémentation non isolé dans les sources consultées.

---

## Q4. Décorations et emphase : `text-decoration-*`, `text-emphasis-*`, `text-shadow`, `text-transform`

### Takeaway
`text-decoration` et ses longhands principaux sont Baseline ; la nouveauté 2026 est `text-decoration-inset`
(ex-`text-decoration-trim`) livrée dans Chrome 157 et Firefox 146 ✅. `text-emphasis-*` n'est complet que
dans Firefox (préfixé ailleurs), et `text-transform: math-auto` relève des extensions MathML.

### Cited Findings
- **`text-decoration` (shorthand)** [Baseline] : `text-decoration-line`, `text-decoration-style`, `text-decoration-color`, `text-decoration-thickness`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration
- **`text-decoration-line`** [Baseline] : `none | underline | overline | line-through | blink` ; les valeurs `spelling-error`/`grammar-error` (Text Decoration 4) ne sont pas implémentées. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-line
- **`text-decoration-color`** [Baseline]. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-color
- **`text-decoration-style`** [Baseline] : `solid | double | dotted | dashed | wavy`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-style
- **`text-decoration-thickness`** [Partiel] : `auto | from-font | <length-percentage>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-thickness
- **`text-underline-offset`** [Partiel] : `auto | <length-percentage>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-underline-offset
- **`text-underline-position`** [Partiel] : `auto | under | from-font | left | right`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-underline-position
- **`text-decoration-skip-ink`** [Baseline] : `auto | none | all`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-skip-ink
- **`text-decoration-inset`** ✅ [Baseline newly available 2026] : ex-`text-decoration-trim` ; raccourcit/étend les décorations aux extrémités. Vérifié : Chrome 157+, Edge 157+, Firefox 146+, Safari 27.3 en preview, Opera Android et Samsung non supportés. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-inset ; https://chromestatus.com/feature/5178263526834176
- **`text-emphasis` (shorthand)** [Partiel] : longhands `text-emphasis-style`, `text-emphasis-color`, `text-emphasis-position`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis
- **`text-emphasis-style`** [Partiel] : `none | filled | open` + `dot | circle | double-circle | triangle | sesame | <string>`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-style
- **`text-emphasis-color`** [Partiel]. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color
- **`text-emphasis-position`** [Partiel] : `over | under` + `left | right`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-position
- **`text-emphasis-skip`** [Proposition] : `spaces | punctuation | symbols | narrow` ; Text Decoration 4, pas de support navigateur. Source : https://drafts.csswg.org/css-text-decor-4/#text-emphasis-skip
- **`text-shadow`** [Baseline] : liste d'ombres `offset-x offset-y blur color`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-shadow
- **`text-transform`** [Baseline/Partiel] : `none | capitalize | uppercase | lowercase | full-width | full-size-kana | math-auto` ; `full-size-kana` et `math-auto` sont les plus récents. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-transform
- **`text-combine-upright`** (voir Q3) [Partiel].
- **`-webkit-text-fill-color`, `-webkit-text-stroke`** [Obsolète/Non standard] : utilisés pour le texte décoré, non standardisés.

### Inferences
- `text-decoration-inset` est une nouveauté 2026 à intégrer comme feature progressive dans Ruo (utile pour les animations d'underline sans padding artificiel).
- `text-emphasis` doit être exposé avec les préfixes `-webkit-` en plus de la forme standard.

### Gaps
- Versions exactes de `text-decoration-thickness: from-font`, `text-underline-position: from-font`, `text-emphasis` par moteur : non vérifiées.
- `text-decoration-skip` (ancien nom, retiré) : statut exact de compatibilité non vérifié.

---

## Q5. Première lettre/ligne, lettrine, ponctuation suspendue, espacement CJK, `text-box`, guillemets, compteurs et contenu généré

### Takeaway
`::first-line`/`::first-letter` sont Baseline ; `initial-letter` reste partiel ✅ ; `hanging-punctuation` n'existe que dans Safari ✅ ; `text-spacing-trim` n'existe que dans Chrome ✅ ; en revanche `text-autospace` ✅ et `text-box-trim`/`text-box-edge` ✅ sont désormais implémentés dans les trois moteurs (2025-2026). Les fonctions avancées de contenu (`string-set`, `target-counter()`, `leader()`) restent des propositions.

### Cited Findings
- **`::first-line`, `::first-letter`** [Baseline] : pseudo-éléments de ligne/lettre ; propriétés autorisées limitées. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/::first-line ; https://developer.mozilla.org/en-US/docs/Web/CSS/::first-letter
- **`initial-letter`** ✅ [Partiel] : `normal | <number> [<integer>]` ; Chrome 110+ (support partiel selon caniuse), Safari 9+ préfixé `-webkit-`, Firefox aucun support. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/initial-letter ; https://caniuse.com/css-initial-letter
- **`initial-letter-align`, `initial-letter-wrap`** [Proposition] : CSS Inline Layout 3, pas de support. Source : https://drafts.csswg.org/css-inline-3/#initial-letter
- **`hanging-punctuation`** ✅ [Expérimental] : `none | first | last | force-end | allow-end` ; Safari 26.5+ seulement (desktop/iOS), aucun Chrome/Firefox. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/hanging-punctuation
- **`text-spacing-trim`** ✅ [Expérimental] : `space-all | normal | space-first | trim-start` ; Chrome 123+ uniquement, marqué expérimental sur MDN, aucun Firefox/Safari. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-spacing-trim
- **`text-autospace`** ✅ [Baseline newly available] : `normal | none | <autospace>` avec `ideograph-alpha`, `ideograph-numeric`, `ideograph-parenthesis`, `ideograph-space`, `punctuation` ; Chrome 140+, Firefox 145+, Safari 18.4+. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-autospace ; https://developer.chrome.com/blog/css-i18n-features
- **`text-box` (shorthand), `text-box-trim`, `text-box-edge`** ✅ [Baseline newly available] : `text-box-trim: none | trim-start | trim-end | trim-both` ; `text-box-edge: auto | <text-edge>` (`cap`, `ex`, `alphabetic`, `leading`) ; Chrome 133+, Safari 18.2+, Firefox 154+. Remplace l'ancienne proposition `leading-trim`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim ; https://developer.chrome.com/blog/css-text-box-trim
- **`leading-trim`** [Obsolète/Proposition] : ancien nom de `text-box-trim`, jamais implémenté sous ce nom. Source : https://drafts.csswg.org/css-inline-3/#text-box-trim
- **`text-edge`** [Proposition] : descripteur/valeur de bord de texte, lié à `text-box-edge`. Source : https://drafts.csswg.org/css-inline-3/
- **`quotes`** [Baseline/Partiel] : `auto | none | <string> <string>` (paires open/close) ; `auto` est plus récent. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/quotes
- **`counter-reset`, `counter-increment`, `counter-set`** [Baseline/Partiel] : `counter-set` moins universel. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/counter-set
- **`@counter-style`** [Partiel] : descripteurs `system`, `symbols`, `additive-symbols`, `negative`, `prefix`, `suffix`, `range`, `pad`, `speak-as`, `fallback`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style
- **`list-style-type`, `list-style-image`, `list-style-position`, `list-style`** [Baseline]. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/list-style
- **`content`** [Baseline/Partiel] : `normal | none | <content-list>` avec `counter()`, `counters()`, `attr()`, `open-quote`, `close-quote`, `no-open-quote`, `no-close-quote` ; les fonctions `content()`, `leader()`, `target-counter()`, `target-counters()`, `target-text()`, `string()` sont GCPM et non implémentées dans les navigateurs. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/content
- **`string-set`** [Proposition] : GCPM 3, aucun support navigateur. Source : https://drafts.csswg.org/css-gcpm-3/#running-elements
- **`leader()`** [Proposition] : GCPM 3, aucun support navigateur. Source : https://drafts.csswg.org/css-gcpm-3/#leaders
- **`target-counter()`, `target-counters()`, `target-text()`** [Proposition] : GCPM 3, support uniquement dans des moteurs d'impression tiers (Prince, WeasyPrint), pas les navigateurs. Source : https://drafts.csswg.org/css-gcpm-3/#cross-references
- **`line-padding`, `word-space-transform`** [Proposition] : CSS Text 4, pas de support. Source : https://drafts.csswg.org/css-text-4/
- **`line-height-step`** [Proposition] : CSS Rhythmic Sizing, pas de support. Source : https://drafts.csswg.org/css-rhythm-1/#line-height-step

### Inferences
- `text-box-trim`/`text-autospace` sont les deux nouveautés majeures réellement interopérables en 2026 : Ruo peut les considérer comme modernes avec fallback.
- `hanging-punctuation`, `text-spacing-trim`, `initial-letter` et les fonctions GCPM doivent rester des options « progressive enhancement » jamais supposées.

### Gaps
- Support exact de `quotes: auto`, `counter-set`, `@counter-style` par moteur non vérifié le 12/12/2026.
- `text-box-edge` : jeu exact de valeurs supportées par chaque moteur non vérifié.

---

## Q6. Pseudo-éléments liés au texte

### Takeaway
`::selection`, `::placeholder`, `::marker`, `::cue` sont largement disponibles ; `::target-text` et `::highlight()`
sont partiels ; `::search-text` est émergent ; `::spelling-error`/`::grammar-error` n'ont aucun support ✅.

### Cited Findings
- **`::selection`** [Baseline] : seules quelques propriétés s'appliquent (`color`, `background-color`, `text-decoration`, `text-shadow`, `-webkit-text-fill-color` selon moteur). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/::selection
- **`::target-text`** [Partiel] : cible le fragment de texte visé par `#:~:text=`. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text
- **`::spelling-error`, `::grammar-error`** ✅ [Proposition/Expérimental] : aucun support navigateur en décembre 2026 (MDN et caniuse vides). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::grammar-error ; https://caniuse.com/wf-spelling-grammar-error
- **`::highlight(<custom-ident>)`** [Partiel] : associé à l'API `CSS.highlights` / `Highlight` ; support inégal. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight
- **`::search-text`** ✅ [Expérimental/Partiel] : style des résultats de « recherche dans la page » ; présent dans MDN, pas encore universel. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text
- **`::placeholder`** [Baseline] : propriétés limitées (color, font, background, opacity…). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/::placeholder
- **`::cue`, `::cue(<selector>)`, `::cue-region`** [Partiel] : WebVTT ; `::cue-region` presque sans support. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/::cue
- **`::marker`** [Baseline] : puces de liste ; propriétés limitées (font, color, content, animation…). Source : https://developer.mozilla.org/en-US/docs/Web/CSS/::marker

### Inferences
- Pour Ruo, seuls `::selection`, `::placeholder`, `::marker` et `::cue` méritent un traitement complet ; les autres sont à exposer mais pas à garantir.

### Gaps
- Versions exactes de `::target-text`, `::highlight()`, `::search-text` par moteur : non vérifiées.

---

## Q7. Expérimental, propositions CSSWG/WICG et obsolètes (vue transversale)

### Takeaway
En décembre 2026, les trous d'interopérabilité typographiques se concentrent sur la ponctuation CJK
(`text-spacing-trim`), la ponctuation suspendue (`hanging-punctuation`), les lettrines (`initial-letter`),
le truncation standard (`line-clamp`/`block-ellipsis`), les erreurs orthographiques (`::spelling-error`),
`font-variant-emoji` (Safari) et `text-wrap: pretty` (Firefox) ✅.

### Cited Findings
- **Modules CSSWG de référence** : CSS Fonts 3/4/5 (https://drafts.csswg.org/css-fonts-4/, https://drafts.csswg.org/css-fonts-5/), CSS Text 3/4 (https://drafts.csswg.org/css-text-4/), CSS Text Decoration 3/4 (https://drafts.csswg.org/css-text-decor-4/), CSS Inline Layout 3 (https://drafts.csswg.org/css-inline-3/), CSS Writing Modes 3/4 (https://drafts.csswg.org/css-writing-modes-4/), CSS Ruby 1/2 (https://drafts.csswg.org/css-ruby-2/), CSS Pseudo-Elements 4 (https://drafts.csswg.org/css-pseudo-4/), CSS Overflow 3/4 (https://drafts.csswg.org/css-overflow-4/), CSS Lists 3 (https://drafts.csswg.org/css-lists-3/), CSS GCPM 3 (https://drafts.csswg.org/css-gcpm-3/), CSS Counter Styles 3 (https://drafts.csswg.org/css-counter-styles-3/), CSS Conditional 4 (https://drafts.csswg.org/css-conditional-4/), CSS Font Loading 3 (https://www.w3.org/TR/css-font-loading/), CSS Mobile Text Size Adjustment 1 (https://drafts.csswg.org/css-size-adjust/), CSS Rhythmic Sizing 1 (https://drafts.csswg.org/css-rhythm-1/).
- **Suivi des positions** : les positions WebKit sont suivies sur https://github.com/WebKit/standards-positions et celles de Mozilla sur https://github.com/mozilla/standards-positions ; les propositions WICG sur https://github.com/wicg ; les issues CSSWG sur https://github.com/w3c/csswg-drafts (labels `css-fonts-4`, `css-text-4`, `css-text-decor-4`, `css-ruby-2`, etc.).
- **Chrome Platform Status** : `line-clamp` https://chromestatus.com/feature/4885575595458560 ; `text-decoration-inset` https://chromestatus.com/feature/5178263526834176.
- **Expérimental (moteur unique ou flag)** : `text-spacing-trim` (Chrome 123+) ✅ ; `hanging-punctuation` (Safari 26.5+) ✅ ; `font-variant-emoji` (Safari TP uniquement) ✅ ; `text-wrap: pretty` (pas Firefox) ✅ ; `initial-letter` (Chrome partiel, Safari préfixé, Firefox aucun) ✅ ; `::search-text` (partiel) ✅ ; `text-decoration-inset` (Safari 27.3 preview) ✅.
- **Proposition sans implémentation navigateur** : `ruby-overhang`, `ruby-span`, `text-emphasis-skip`, `hyphenate-limit-zone`, `hyphenate-limit-lines`, `hyphenate-limit-last`, `string-set`, `leader()`, `target-counter()`, `target-counters()`, `target-text()`, `line-padding`, `word-space-transform`, `line-height-step`, `initial-letter-align`, `initial-letter-wrap`, `text-edge` (parties), `::spelling-error`/`::grammar-error` (règles de style).
- **Obsolètes/legacy** : `-webkit-line-clamp` (toujours nécessaire en pratique) ; `word-wrap` (alias de `overflow-wrap`) ; `word-break: break-word` (déprécié) ; `text-decoration-skip` (remplacé par `text-decoration-skip-ink`) ; `text-combine-horizontal` (remplacé par `text-combine-upright`) ; `-webkit-text-size-adjust` (remplacé par `text-size-adjust`) ; polices SVG dans `@font-face` (`format("svg")`) retirées ; `text-justify: distribute` retiré ; `font-smooth` et `-webkit-text-fill-color`/`-webkit-text-stroke` non standard.
- **Livraisons postérieures à ma connaissance (vérifiées le 12/12/2026)** : `text-box-trim`/`text-box-edge` (Firefox 154 ✅), `text-autospace` (Chrome 140, Firefox 145, Safari 18.4 ✅), `text-decoration-inset` (Chrome 157, Firefox 146 ✅), `hanging-punctuation` (Safari 26.5 ✅), `text-wrap: pretty` (Safari 26 ✅).

### Inferences
- La frontière « Baseline vs expérimental » en typographie ne suit pas l'âge de la spec : `text-autospace` (très récent) est déjà interopérable, alors que `initial-letter` (spec ancienne) reste partiel. Ruo doit donc détecter les fonctionnalités une à une (`@supports`) plutôt que par module.

### Gaps
- Contenu exact d'Interop 2026 et du State of CSS 2026 : non consultés, non vérifiés.
- Positions officielles WebKit/Mozilla par feature : non consultées individuellement le 12/12/2026 (les URLs de suivi sont fournies).
- Un certain nombre de statuts par moteur (Q1, Q3, Q4, Q5, Q6) proviennent de connaissances antérieures et sont marqués « à re-vérifier » : ils doivent être revalidés sur MDN/caniuse avant d'être publiés comme écarts définitifs.
