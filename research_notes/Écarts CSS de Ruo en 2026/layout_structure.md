# Paysage CSS layout, box model, positionnement et containment au 12 décembre 2026

*Notes de recherche pour l'analyse d'écarts de Ruo. Aucune hypothèse n'est faite sur ce que Ruo supporte : chaque entrée est un élément du paysage CSS à confronter séparément. Mon corpus d'entraînement s'arrête avant 2026 : les faits datés 2026 proviennent uniquement des sources web citées, et les statuts non datés viennent de ma connaissance du standard, à revérifier sur MDN/caniuse avant publication.*

**Légende des statuts** : `Baseline` = standardisé et disponible dans les trois moteurs majeurs (Newly ou Widely available) ; `Standardisé (support partiel)` = spec publiée mais implémentation incomplète ; `Expérimental` = flag, origin trial ou un seul moteur ; `Proposition` = draft CSSWG/WICG ou issue, sans implémentation produit ; `Obsolète` = retiré, déprécié ou de facto mort.

---

## 1. `display` et génération de boîtes

### Takeaway
La génération de boîtes est dominée par les valeurs historiques (`block`, `inline`, `table-*`, `flex`, `grid`) toutes Baseline, plus `contents`, `flow-root` et `list-item`. Les nouveautés 2026 sont `display: grid-lanes` (masonry renommé, Safari 26.4 stable seulement) et le `display` multi-mots-clés devenu Widely available en janvier 2026. `display: run-in` est en voie de suppression et `display: masonry` / `grid-template-rows: masonry` sont les anciens noms obsolètes.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `display: block`, `inline`, `inline-block`, `none` | Boîtes de bloc, inline et inline-block ; `none` supprime la boîte | Baseline | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: flow-root` | Bloc qui établit un contexte de formatage de bloc (BFC) sans flottant artificiel | Baseline | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: contents` | Supprime la boîte de l'élément, promeut les enfants dans le parent | Baseline (caveats d'accessibilité historiques) | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: list-item` | Boîte de liste avec `::marker` | Baseline | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: table`, `inline-table`, `table-row-group`, `table-header-group`, `table-footer-group`, `table-row`, `table-cell`, `table-column-group`, `table-column`, `table-caption` | Types de boîtes du modèle de table CSS | Baseline | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: flex`, `inline-flex` | Conteneur flexbox | Baseline | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: grid`, `inline-grid` | Conteneur grid | Baseline | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: ruby`, `ruby-base`, `ruby-text`, `ruby-base-container`, `ruby-text-container` | Modèle ruby | Standardisé (support variable selon moteur) | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) ; [CSS Ruby 1](https://drafts.csswg.org/css-ruby-1/) |
| `display: math` | Boîte MathML | Standardisé (support variable) | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: grid-lanes` | Layout en lanes de type masonry : les colonnes sont des lanes définies par `grid-template-columns`, les items sont empilés par hauteur | Expérimental : Safari 26.4 stable (24 mars 2026) ; Chrome/Edge 140+ derrière flag ; Firefox derrière flag/préférence ; ~11 % de support global | [CSS DNA](https://cssdna.com/blog/css-masonry-grid-lanes) ; [e-xiste](https://www.e-xiste.com/actualites/css-grid-lanes-masonry-safari-26-4-chrome-firefox-derriere-un-drapeau) ; [CSS Grid 3](https://drafts.csswg.org/css-grid-3/) |
| `display: inline-grid-lanes` | Variante inline de grid-lanes | Proposition / à vérifier | [CSS Grid 3](https://drafts.csswg.org/css-grid-3/) |
| `display: masonry` | Ancien nom du masonry natif, remplacé par `grid-lanes` | Obsolète | [CSS DNA](https://cssdna.com/blog/css-masonry-grid-lanes) |
| `display: block flow`, `inline flow-root`, `block flex`, `inline grid`, etc. | Syntaxe `display` multi-mots-clés (type extérieur + type intérieur) | Baseline Widely available (janvier 2026 selon la source) | [CSS Display 3](https://www.w3.org/TR/css-display-3) ; [blog printemps](https://blog.printemps.tokyo/blog/css-2026-browser-native-features) |
| `display: run-in` | En-tête qui s'exécute dans le bloc suivant | Obsolète de facto : at-risk, aucun moteur moderne ne l'implémente ; issue CSSWG de suppression ouverte | [CSSWG #9784](https://github.com/w3c/csswg-drafts/issues/9784) ; [WPT #66183](https://github.com/web-platform-tests/wpt/issues/66183) ; [CSS Display 3](https://drafts.csswg.org/css-display) |
| `display: box`, `inline-box` | Ancienne flexbox 2009 | Obsolète | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display: -webkit-box`, `-webkit-inline-box` | Ancienne flexbox WebKit, toujours supportée pour compatibilité | Obsolète mais supportée | [MDN display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) |
| `display-visibility` | Nouvelle propriété de CSS Display 4 pour basculer la génération de boîte | Proposition (WD du 3 décembre 2026) | [CSS Display 4](https://www.w3.org/TR/2026/WD-css-display-4-20261203) |
| `order` | Réordonne les items flex/grid | Baseline | [MDN order](https://developer.mozilla.org/en-US/docs/Web/CSS/order) |
| `visibility: visible`, `hidden`, `collapse` | Visibilité ; `collapse` a un sens spécial pour les lignes/colonnes de table | Baseline (sémantique `collapse` variable) | [MDN visibility](https://developer.mozilla.org/en-US/docs/Web/CSS/visibility) |

### Inferences
- `display: contents` et `run-in` sont les deux cas où la génération de boîtes est la plus subtile : `contents` a des effets d'accessibilité documentés, `run-in` est un vestige sans implémentation.
- `display: grid-lanes` est le seul nouveau moteur de layout de la liste qui ne soit pas Baseline : il doit être traité comme amélioration progressive.

### Gaps
- Versions exactes du support de `display: ruby` et `display: math` par moteur (à vérifier sur MDN BCD).
- Existence et statut exact de `display: inline-grid-lanes` (non vérifié).

---

## 2. Contexte de formatage inline : line boxes, baseline, bidi, writing modes, ruby

### Takeaway
Le cœur du contexte inline (line boxes, `line-height`, `vertical-align`, `text-align`, bidi, `writing-mode`) est Baseline et stable. Les zones les plus mouvantes sont le wrapping moderne (`text-wrap: balance/pretty/stable`, `white-space-collapse`), `text-box-trim`/`text-box-edge` devenus Baseline en août 2026, et les propriétés ruby/CJK (`ruby-align`, `ruby-position`, `text-spacing-trim`, `text-autospace`) au support inégal. `initial-letter` et `hanging-punctuation` restent non-Baseline.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| Line boxes / inline formatting context | Les inline-level boxes sont regroupées en line boxes ; les lignes sont empilées dans le bloc conteneur | Standardisé (CSS 2.1 / CSS Inline 3) | [CSS Inline 3](https://drafts.csswg.org/css-inline-3/) |
| `line-height` | Hauteur de ligne ; `normal`, nombre, longueur, pourcentage | Baseline | [MDN line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height) |
| `vertical-align` | Alignement vertical des boîtes inline et des cellules de table : `baseline`, `sub`, `super`, `text-top`, `text-bottom`, `middle`, `top`, `bottom`, longueur, pourcentage | Baseline | [MDN vertical-align](https://developer.mozilla.org/en-US/docs/Web/CSS/vertical-align) |
| `alignment-baseline`, `baseline-shift`, `dominant-baseline` | Alignement sur les lignes de base (héritage SVG/CSS Inline) | Standardisé (support variable) | [CSS Inline 3](https://drafts.csswg.org/css-inline-3/) ; [MDN dominant-baseline](https://developer.mozilla.org/en-US/docs/Web/CSS/dominant-baseline) |
| `baseline-source` | Choisit la baseline `first` ou `last` d'un inline-block | Expérimental (support variable) | [CSS Inline 3](https://drafts.csswg.org/css-inline-3/) |
| `text-align` | `start`, `end`, `left`, `right`, `center`, `justify`, `match-parent` | Baseline | [MDN text-align](https://developer.mozilla.org/en-US/docs/Web/CSS/text-align) |
| `text-align-last` | Alignement de la dernière ligne | Baseline | [MDN text-align-last](https://developer.mozilla.org/en-US/docs/Web/CSS/text-align-last) |
| `text-justify` | `auto`, `inter-word`, `inter-character`, `none` | Standardisé (support partiel) | [MDN text-justify](https://developer.mozilla.org/en-US/docs/Web/CSS/text-justify) |
| `text-indent` | Indentation de première ligne ; `hanging`, `each-line` | Baseline | [MDN text-indent](https://developer.mozilla.org/en-US/docs/Web/CSS/text-indent) |
| `hanging-punctuation` | Ponctuation en débord : `none`, `first`, `last`, `allow-end`, `force-end` | Expérimental (Safari principalement) | [MDN hanging-punctuation](https://developer.mozilla.org/en-US/docs/Web/CSS/hanging-punctuation) |
| `direction` | `ltr` / `rtl` | Baseline | [MDN direction](https://developer.mozilla.org/en-US/docs/Web/CSS/direction) |
| `unicode-bidi` | `normal`, `embed`, `isolate`, `bidi-override`, `isolate-override`, `plaintext` | Baseline | [MDN unicode-bidi](https://developer.mozilla.org/en-US/docs/Web/CSS/unicode-bidi) |
| `writing-mode` | `horizontal-tb`, `vertical-rl`, `vertical-lr`, `sideways-rl`, `sideways-lr` | Baseline pour les trois premiers ; `sideways-*` support variable | [MDN writing-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode) ; [CSS Writing Modes 4](https://drafts.csswg.org/css-writing-modes-4/) |
| `text-orientation` | `mixed`, `upright`, `sideways` | Standardisé (support variable) | [MDN text-orientation](https://developer.mozilla.org/en-US/docs/Web/CSS/text-orientation) |
| `text-combine-upright` | Combinaison de caractères en orientation verticale : `none`, `all`, `digits <integer>` | Standardisé (support variable) | [MDN text-combine-upright](https://developer.mozilla.org/en-US/docs/Web/CSS/text-combine-upright) |
| `ruby-align` | Alignement des annotations ruby | Standardisé (support variable) | [CSS Ruby 1](https://drafts.csswg.org/css-ruby-1/) |
| `ruby-position` | `over`, `under`, `alternate`, `inter-character` | Standardisé (support variable) | [CSS Ruby 1](https://drafts.csswg.org/css-ruby-1/) |
| `ruby-overhang`, `ruby-merge` | Débordement et fusion des annotations ruby | Standardisé (support variable) | [CSS Ruby 1](https://drafts.csswg.org/css-ruby-1/) |
| `white-space` | Raccourci historique : `normal`, `nowrap`, `pre`, `pre-wrap`, `pre-line`, `break-spaces` | Baseline | [MDN white-space](https://developer.mozilla.org/en-US/docs/Web/CSS/white-space) |
| `white-space-collapse`, `text-wrap-mode`, `text-wrap-style` | Longhands modernes du wrapping | Standardisé (support variable) | [CSS Text 4](https://drafts.csswg.org/css-text-4/) |
| `text-wrap: wrap`, `nowrap`, `balance`, `pretty`, `stable` | Contrôle du wrapping ; `balance` et `pretty` améliorent les lignes | Standardisé (support variable ; `balance` largement disponible) | [MDN text-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap) |
| `word-break` | `normal`, `break-all`, `keep-all`, `auto-phrase` | Baseline (`auto-phrase` expérimental) | [MDN word-break](https://developer.mozilla.org/en-US/docs/Web/CSS/word-break) |
| `line-break` | `auto`, `loose`, `normal`, `strict`, `anywhere` | Baseline | [MDN line-break](https://developer.mozilla.org/en-US/docs/Web/CSS/line-break) |
| `overflow-wrap` | `normal`, `break-word`, `anywhere` | Baseline | [MDN overflow-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-wrap) |
| `hyphens` | `none`, `manual`, `auto` (dépend du dictionnaire de langue) | Baseline (dictionnaires variables) | [MDN hyphens](https://developer.mozilla.org/en-US/docs/Web/CSS/hyphens) |
| `letter-spacing`, `word-spacing` | Espacement des lettres et des mots | Baseline | [MDN letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing) |
| `text-box-trim`, `text-box-edge`, `text-box` | Rogne l'espace au-dessus/en dessous du texte sur les bords `cap`, `alphabetic`, `text`, `ex`, `ideographic` | Baseline Newly available (août 2026, Firefox 154) | [MDN text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim) ; [MDN text-box-edge](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-edge) ; [ICS Media](https://ics.media/en/entry/250319) |
| `initial-letter` | Lettrine initiale : `normal`, `<number>`, `<number> <integer>` | Standardisé (support partiel : Safari, Chromium récent ; Firefox flag) | [MDN initial-letter](https://developer.mozilla.org/en-US/docs/Web/CSS/initial-letter) |
| `text-spacing-trim` | Compression de l'espacement CJK | Expérimental | [CSS Text 4](https://drafts.csswg.org/css-text-4/) |
| `text-autospace` | Espacement automatique entre scripts | Expérimental | [CSS Text 4](https://drafts.csswg.org/css-text-4/) |
| `line-height-step` | Arrondit la hauteur de ligne à un pas | Proposition / expérimental | [CSS Inline 4](https://drafts.csswg.org/css-inline-4/) |
| `line-clamp` / `block-ellipsis` | Troncature multi-lignes normalisée | Expérimental (support variable) | [CSS Overflow 4](https://drafts.csswg.org/css-overflow-4/) |
| `text-emphasis`, `text-emphasis-style`, `-color`, `-position` | Marques d'emphase | Baseline | [MDN text-emphasis](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis) |
| `float` / `clear` dans le flux inline | Les flottants réduisent l'espace disponible pour les line boxes | Baseline | [MDN float](https://developer.mozilla.org/en-US/docs/Web/CSS/float) |

### Inferences
- Le bidi et les writing modes verticaux sont les zones où la géométrie d'une line box cesse d'être « horizontale gauche-droite » : toute implémentation de layout doit passer par les propriétés logiques.
- `text-box-trim` est désormais Baseline : le rognage typographique n'est plus un hack de marges négatives.

### Gaps
- Versions exactes du support de `initial-letter`, `hanging-punctuation`, `text-spacing-trim`, `text-autospace`, `line-height-step` et `baseline-source` par moteur.
- Sémantique précise de `line-clamp` standard vs `-webkit-line-clamp` legacy.

---

## 3. Tableaux et modèle de table

### Takeaway
Le modèle de table CSS (algorithme auto/fixed, `border-collapse`, `border-spacing`, `caption-side`, `empty-cells`, rowspan/colspan, boîtes anonymes) est Baseline et stable, mais la spec CSS Tables 3 n'est pas finalisée et certains détails (bordures repliées, `border-radius`, `caption-side` logique) restent inégaux. `visibility: collapse` sur lignes/colonnes est le point le plus fragile.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `table-layout: auto` | Largeur des colonnes calculée à partir du contenu | Baseline | [MDN table-layout](https://developer.mozilla.org/en-US/docs/Web/CSS/table-layout) |
| `table-layout: fixed` | Largeurs déterminées par la première ligne / largeurs explicites | Baseline | [MDN table-layout](https://developer.mozilla.org/en-US/docs/Web/CSS/table-layout) |
| `border-collapse: separate` / `collapse` | Bordures séparées ou fusionnées | Baseline | [MDN border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) |
| `border-spacing` | Espace entre cellules en mode `separate` | Baseline | [MDN border-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/border-spacing) |
| `caption-side: top` / `bottom` | Position de la légende ; valeurs logiques `block-start` / `block-end` en Tables 3 | Baseline pour `top`/`bottom` ; logiques partielles | [MDN caption-side](https://developer.mozilla.org/en-US/docs/Web/CSS/caption-side) ; [CSS Tables 3](https://drafts.csswg.org/css-tables-3/) |
| `empty-cells: show` / `hide` | Affiche ou masque les bordures/fonds des cellules vides | Baseline | [MDN empty-cells](https://developer.mozilla.org/en-US/docs/Web/CSS/empty-cells) |
| `vertical-align` dans les cellules | `top`, `middle`, `bottom`, `baseline` dans le contexte table-cell | Baseline | [MDN vertical-align](https://developer.mozilla.org/en-US/docs/Web/CSS/vertical-align) |
| `rowspan`, `colspan` | Attributs HTML de fusion de cellules | Standard HTML (CSS ne les définit pas) | [MDN rowspan](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/td#rowspan) |
| Boîtes anonymes de table | Le moteur insère des wrappers `table-row` / `table-cell` manquants | Standardisé | [CSS Tables 3](https://drafts.csswg.org/css-tables-3/) |
| `visibility: collapse` sur `table-row` / `table-column` | Retire la ligne/colonne sans casser l'alignement | Baseline (support variable) | [MDN visibility](https://developer.mozilla.org/en-US/docs/Web/CSS/visibility) |
| `border-radius` sur une table `border-collapse: collapse` | N'a pas d'effet avec les bordures fusionnées | Standardisé | [CSS Tables 3](https://drafts.csswg.org/css-tables-3/) ; [MDN border-radius](https://developer.mozilla.org/en-US/docs/Web/CSS/border-radius) |
| `tabular-nums` / `font-variant-numeric` | Chiffres tabulaires pour l'alignement des colonnes | Baseline | [MDN font-variant-numeric](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric) |

### Inferences
- Le modèle de table reste le seul layout CSS capable de répartir automatiquement des largeurs sur des colonnes partagées entre lignes : grid ne le remplace pas complètement.
- Les détails de peinture des bordures fusionnées sont une source classique d'incompatibilités entre moteurs.

### Gaps
- Statut exact de `caption-side` logique et de `visibility: collapse` par moteur.
- Niveau de maturité de CSS Tables 3 (WD/CR) au 12 décembre 2026.

---

## 4. Grid : subgrid, lanes, repeat, areas, auto-flow, alignement, sizing intrinsèque

### Takeaway
Grid Level 1 et 2 (subgrid inclus) sont Baseline. La grande nouveauté 2026 est Grid Lanes (`display: grid-lanes`), qui remplace le débat masonry : Safari 26.4 l'a livré en stable le 24 mars 2026, Chrome/Edge et Firefox restent derrière flag. `grid-template-rows: masonry` et `display: masonry` sont les syntaxes obsolètes du débat.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `display: grid` / `inline-grid` | Conteneur grid | Baseline | [MDN grid](https://developer.mozilla.org/en-US/docs/Web/CSS/grid) |
| `grid-template-columns`, `grid-template-rows`, `grid-template-areas`, `grid-template` | Définition des pistes et zones nommées | Baseline | [MDN grid-template-columns](https://developer.mozilla.org/en-US/docs/Web/CSS/grid-template-columns) |
| `grid-auto-columns`, `grid-auto-rows`, `grid-auto-flow` | Pistes implicites et placement automatique (`row`, `column`, `dense`) | Baseline | [MDN grid-auto-flow](https://developer.mozilla.org/en-US/docs/Web/CSS/grid-auto-flow) |
| `grid-column`, `grid-row`, `grid-column-start/end`, `grid-row-start/end`, `grid-area` | Placement par lignes nommées ou numéros, `span` | Baseline | [MDN grid-column](https://developer.mozilla.org/en-US/docs/Web/CSS/grid-column) |
| `gap`, `row-gap`, `column-gap` | Gutters | Baseline | [MDN gap](https://developer.mozilla.org/en-US/docs/Web/CSS/gap) |
| `repeat()`, `minmax()`, `fit-content()`, `auto-fill`, `auto-fit` | Répétition et pistes flexibles | Baseline | [MDN repeat()](https://developer.mozilla.org/en-US/docs/Web/CSS/repeat) |
| Lignes nommées `[name]`, zones `"a a"` | Nommage des pistes et zones | Baseline | [MDN grid-template-areas](https://developer.mozilla.org/en-US/docs/Web/CSS/grid-template-areas) |
| `justify-content`, `align-content`, `justify-items`, `align-items`, `justify-self`, `align-self`, `place-content`, `place-items`, `place-self` | Alignement grid | Baseline | [MDN justify-content](https://developer.mozilla.org/en-US/docs/Web/CSS/justify-content) |
| `order` | Réordonnancement des items | Baseline | [MDN order](https://developer.mozilla.org/en-US/docs/Web/CSS/order) |
| `subgrid` (`grid-template-rows: subgrid`, `grid-template-columns: subgrid`) | L'item grid adopte les pistes du parent | Baseline depuis 2023 (Firefox 71, Safari 16, Chrome 117) | [MDN subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout/Subgrid) ; [MDN grid-template-columns](https://developer.mozilla.org/en-US/docs/Web/CSS/grid-template-columns) |
| `display: grid-lanes` | Masonry natif : lanes définies par `grid-template-columns` | Expérimental : Safari 26.4 stable, Chrome/Edge flag, Firefox flag | [CSS DNA](https://cssdna.com/blog/css-masonry-grid-lanes) ; [CSS Grid 3](https://drafts.csswg.org/css-grid-3/) |
| `grid-template-rows: masonry` | Ancienne syntaxe masonry dans Grid | Obsolète | [CSS DNA](https://cssdna.com/blog/css-masonry-grid-lanes) |
| `display: masonry` | Ancien nom de masonry | Obsolète | [CSS DNA](https://cssdna.com/blog/css-masonry-grid-lanes) |
| `align-tracks`, `justify-tracks` | Alignement par lane (proposition masonry) | Proposition / à vérifier (peut avoir été retiré) | [CSS Grid 3](https://drafts.csswg.org/css-grid-3/) |
| `item-pack` | Contrôle du remplissage des lanes en grid-lanes | Proposition / à vérifier | [CSS Grid 3](https://drafts.csswg.org/css-grid-3/) |
| `grid-template-columns: repeat(auto-fill, ...)` + `minmax()` | Grille responsive sans media query | Baseline | [MDN repeat()](https://developer.mozilla.org/en-US/docs/Web/CSS/repeat) |

### Inferences
- Grid Lanes n'est pas un nouveau modèle de boîtes : c'est un mode de placement de Grid. Une implémentation qui supporte Grid 1/2 n'a « que » le packing des lanes à ajouter.
- La syntaxe finale ayant changé (`grid-lanes` plutôt que `masonry`), les tutoriels antérieurs à 2026 sont trompeurs.

### Gaps
- Ensemble exact des propriétés de Grid 3 (`item-pack`, `align-tracks`, `justify-tracks`, éventuel `grid-lanes-direction`) au 12 décembre 2026.
- Support de `inline-grid-lanes`.

---

## 5. Flexbox et alignement (align-*, justify-*, place-*, safe/unsafe)

### Takeaway
Flexbox Level 1 est Baseline. Les points réellement mouvants sont l'alignement (`safe`/`unsafe`, baseline first/last, `align-content`), les minima automatiques (`min-width: auto`), les marges automatiques, et l'extension de `gap`/`column-rule` aux conteneurs flex. `justify-items`/`justify-self` restent ignorés en flexbox.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `flex-direction`, `flex-wrap`, `flex-flow` | Axe principal et retour à la ligne | Baseline | [MDN flex-direction](https://developer.mozilla.org/en-US/docs/Web/CSS/flex-direction) |
| `flex-grow`, `flex-shrink`, `flex-basis`, `flex` | Facteurs de flexibilité ; `flex-basis: content` | Baseline | [MDN flex](https://developer.mozilla.org/en-US/docs/Web/CSS/flex) |
| `justify-content` | Alignement sur l'axe principal : `start`, `end`, `center`, `space-between`, `space-around`, `space-evenly`, `stretch` | Baseline | [MDN justify-content](https://developer.mozilla.org/en-US/docs/Web/CSS/justify-content) |
| `align-items`, `align-self`, `align-content` | Alignement sur l'axe secondaire ; `align-content` n'agit qu'en multi-ligne | Baseline | [MDN align-items](https://developer.mozilla.org/en-US/docs/Web/CSS/align-items) |
| `place-content`, `place-items`, `place-self` | Raccourcis align/justify | Baseline | [MDN place-content](https://developer.mozilla.org/en-US/docs/Web/CSS/place-content) |
| `safe` / `unsafe` dans les valeurs d'alignement | En cas de débordement, `safe` bascule vers `start`, `unsafe` conserve l'alignement | Baseline (support variable selon propriété) | [CSS Box Alignment 3](https://drafts.csswg.org/css-align-3/) ; [MDN justify-content](https://developer.mozilla.org/en-US/docs/Web/CSS/justify-content) |
| `first baseline` / `last baseline` | Alignement sur la première ou dernière ligne de base | Baseline (support variable) | [CSS Box Alignment 3](https://drafts.csswg.org/css-align-3/) |
| `margin: auto` en flex | Absorbe l'espace libre, centre ou pousse un item | Baseline | [MDN margin](https://developer.mozilla.org/en-US/docs/Web/CSS/margin) |
| Minimum automatique `min-width: auto` / `min-height: auto` | Taille minimale d'un item flex/grid basée sur le contenu | Baseline | [MDN min-width](https://developer.mozilla.org/en-US/docs/Web/CSS/min-width) |
| `gap`, `row-gap`, `column-gap` en flex | Gutters entre items | Baseline | [MDN gap](https://developer.mozilla.org/en-US/docs/Web/CSS/gap) |
| `order` | Réordonnancement visuel (attention à l'ordre de lecture) | Baseline | [MDN order](https://developer.mozilla.org/en-US/docs/Web/CSS/order) |
| `justify-items`, `justify-self` en flex | Ignorés par la spec flexbox | Baseline (no-op) | [MDN justify-items](https://developer.mozilla.org/en-US/docs/Web/CSS/justify-items) |
| `align-content` sur conteneur bloc | Alignement du contenu dans un conteneur block-level | Expérimental / récent (Chromium) | [CSS Box Alignment 3](https://drafts.csswg.org/css-align-3/) |
| `column-rule` / `row-rule` en flex | Décorations dans les gaps flex | Expérimental (Chromium 149) | [Chrome for Developers](https://developer.chrome.com/blog/gap-decorations-stable) |

### Inferences
- Les « edge cases » flexbox sont surtout des règles de minimum automatique et de stretch : une implémentation naïve du flex peut sembler correcte sur des démos et casser sur du texte long ou des images.
- `safe`/`unsafe` est indispensable dès qu'un item peut déborder.

### Gaps
- Support exact de `align-content` en layout bloc par moteur.
- Support de `safe`/`unsafe` pour chaque propriété d'alignement.

---

## 6. Multicol, fragmentation et paged media

### Takeaway
Multicol et les break properties sont Baseline, mais la fragmentation de blocs (colonnes, pages) reste inégale : `box-decoration-break` n'est pas Baseline, `orphans`/`widows` varient, et les margin boxes `@page` ne sont pas implémentées par les navigateurs (seulement par des moteurs d'impression comme Prince/WeasyPrint). Les propriétés `break-*` remplacent les `page-break-*` dépréciées.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `columns`, `column-width`, `column-count` | Définition des colonnes | Baseline | [MDN columns](https://developer.mozilla.org/en-US/docs/Web/CSS/columns) |
| `column-gap`, `column-rule`, `column-rule-color`, `-style`, `-width` | Gouttière et filet de colonne | Baseline | [MDN column-rule](https://developer.mozilla.org/en-US/docs/Web/CSS/column-rule) |
| `column-fill: balance` / `auto` | Répartition du contenu entre colonnes | Baseline | [MDN column-fill](https://developer.mozilla.org/en-US/docs/Web/CSS/column-fill) |
| `column-span: none` / `all` | Élément traversant toutes les colonnes | Baseline | [MDN column-span](https://developer.mozilla.org/en-US/docs/Web/CSS/column-span) |
| `break-before`, `break-after`, `break-inside` | `auto`, `avoid`, `page`, `column`, `region`, `avoid-page`, `avoid-column`, `avoid-region` | Baseline | [MDN break-inside](https://developer.mozilla.org/en-US/docs/Web/CSS/break-inside) |
| `page-break-before`, `page-break-after`, `page-break-inside` | Alias dépréciés de `break-*` | Obsolète (mais supporté) | [MDN page-break-before](https://developer.mozilla.org/en-US/docs/Web/CSS/page-break-before) |
| `orphans`, `widows` | Nombre minimal de lignes en haut/bas de fragment | Standardisé (support variable) | [MDN orphans](https://developer.mozilla.org/en-US/docs/Web/CSS/orphans) ; [MDN widows](https://developer.mozilla.org/en-US/docs/Web/CSS/widows) |
| `box-decoration-break: slice` / `clone` | Décorations coupées ou clonées à chaque fragment | Standardisé (support partiel, non Baseline) | [MDN box-decoration-break](https://developer.mozilla.org/en-US/docs/Web/CSS/box-decoration-break) ; [caniuse](https://caniuse.com/css-boxdecorationbreak) |
| `margin-break: auto` / `keep` / `discard` | Conserve ou jette la marge au début d'un fragment | Proposition | [CSS Fragmentation 4](https://drafts.csswg.org/css-break-4/) |
| `@page` | Page box : `size`, `margin`, `marks`, `bleed`, `page` | Standardisé (support partiel) | [MDN @page](https://developer.mozilla.org/en-US/docs/Web/CSS/@page) ; [CSS Page 3](https://drafts.csswg.org/css-page-3/) |
| `@page :first`, `:left`, `:right`, `:blank`, `:nth()` | Pseudo-classes de page | Standardisé (support partiel) | [CSS Page 3](https://drafts.csswg.org/css-page-3/) |
| Margin boxes `@top-center`, `@bottom-right`, etc. | Contenu des marges de page | Proposition (non implémentée par les navigateurs) | [CSS Page 3](https://drafts.csswg.org/css-page-3/) |
| `page` (propriété) | Page nommée pour un élément | Standardisé (support partiel) | [MDN page](https://developer.mozilla.org/en-US/docs/Web/CSS/page) |
| `size` (descripteur `@page`) | Format de page | Standardisé (support partiel, surtout impression) | [MDN @page/size](https://developer.mozilla.org/en-US/docs/Web/CSS/@page/size) |
| `::column` | Pseudo-élément de colonne pour styler les fragments | Proposition | [CSS Multicol 2](https://drafts.csswg.org/css-multicol-2/) |
| `region-fragment` | Contrôle du débordement dans une région | Obsolète (CSS Regions) | [CSS Regions 1](https://drafts.csswg.org/css-regions-1/) |

### Inferences
- Pour un moteur de rendu de type framework, la fragmentation est le point où « layout » et « peinture » se séparent : il faut un modèle de fragments, pas seulement des boîtes.
- Les margin boxes `@page` sont un besoin typographique réel que les navigateurs n'offrent pas : un framework qui vise l'impression doit soit les supporter, soit documenter leur absence.

### Gaps
- Support exact de `orphans`/`widows` en multicol vs impression par moteur.
- Support de `page` nommée et de `size` en impression navigateur.
- État de CSS Fragmentation 4 et de CSS Page 3 au 12 décembre 2026.

---

## 7. Flottants, `clear` et CSS Shapes

### Takeaway
`float`/`clear` sont Baseline. `shape-outside`, `shape-margin` et `shape-image-threshold` sont Baseline ; la fonction `shape()` est devenue Baseline en février 2026. `shape-inside` et `shape-padding` (Shapes 2) restent des propositions sans implémentation. Les CSS Exclusions (`wrap-flow`, `wrap-through`) sont un chantier abandonné, et les page floats restent des propositions.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `float: left`, `right`, `none`, `inline-start`, `inline-end` | Flottant ; valeurs logiques | Baseline (`inline-start`/`inline-end` support variable) | [MDN float](https://developer.mozilla.org/en-US/docs/Web/CSS/float) |
| `clear: none`, `left`, `right`, `both`, `inline-start`, `inline-end` | Interdit le flottant adjacent | Baseline | [MDN clear](https://developer.mozilla.org/en-US/docs/Web/CSS/clear) |
| `shape-outside` | Forme de contournement pour le contenu inline : `none`, `<basic-shape>`, `<image>`, `margin-box`, `border-box`, `padding-box`, `content-box` | Baseline | [MDN shape-outside](https://developer.mozilla.org/en-US/docs/Web/CSS/shape-outside) |
| `shape-margin` | Marge autour de la forme | Baseline | [MDN shape-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/shape-margin) |
| `shape-image-threshold` | Seuil alpha de l'image de forme | Baseline | [MDN shape-image-threshold](https://developer.mozilla.org/en-US/docs/Web/CSS/shape-image-threshold) |
| `shape()` | Fonction de forme avec commandes de chemin | Baseline Newly available (février 2026) | [MDN shape()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/shape) |
| `shape-inside` | Forme intérieure pour le contenu | Proposition (CSS Shapes 2, non implémentée) | [CSS Shapes 2](https://drafts.csswg.org/css-shapes-2) |
| `shape-padding` | Padding intérieur de la forme | Proposition (CSS Shapes 2) | [CSS Shapes 2](https://drafts.csswg.org/css-shapes-2) |
| `border-shape` | Forme appliquée à la bordure | Expérimental (Chromium, CSS Borders 4) | [CSS Borders 4](https://drafts.csswg.org/css-borders-4/) ; [CSSWG #14168](https://lists.w3.org/Archives/Public/public-css-archive/2026Jul/0277.html) |
| `clip-path` | Découpe visuelle, y compris formes | Baseline | [MDN clip-path](https://developer.mozilla.org/en-US/docs/Web/CSS/clip-path) |
| `wrap-flow`, `wrap-through` | Exclusions : le contenu contourne un élément non flottant | Proposition abandonnée (CSS Exclusions) | [CSS Exclusions 1](https://drafts.csswg.org/css-exclusions-1/) |
| `float: top`, `bottom`, `float-reference`, `float-defer` | Page floats | Proposition | [CSS Page Floats 3](https://drafts.csswg.org/css-page-floats-3/) |
| `shape-inside: display`, `border-boundary` | Formes sur écran rond | Proposition (CSS Round Display) | [CSS Round Display 1](https://drafts.csswg.org/css-round-display-1/) |

### Inferences
- `shape-outside` est le seul mécanisme de contournement non rectangulaire réellement disponible ; tout le reste (shape-inside, exclusions) est théorique.
- `shape()` étant Baseline, les formes complexes peuvent désormais être exprimées sans SVG.

### Gaps
- Support de `border-shape` par moteur.
- Statut réel des CSS Exclusions (abandonnées ou non) au 12 décembre 2026.

---

## 8. Positionnement : sticky, anchor positioning, popover/top-layer, overlay

### Takeaway
`position: sticky`, `inset`, `z-index` et le top layer (popover/dialog) sont Baseline. L'anchor positioning est devenu Baseline Newly available le 13 janvier 2026 avec Firefox 147 ; `position-anchor` a suivi le 14 septembre 2026 avec Safari 27, et l'ensemble reste « Limited availability » car certaines valeurs (`position-visibility: anchor-visible`, `anchor-scope`) ne sont pas partout. `overlay` reste expérimental Chromium.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `position: static`, `relative`, `absolute`, `fixed`, `sticky` | Modes de positionnement | Baseline | [MDN position](https://developer.mozilla.org/en-US/docs/Web/CSS/position) |
| `inset`, `top`, `right`, `bottom`, `left`, `inset-block`, `inset-inline`, `inset-block-start`, `inset-inline-start`, etc. | Décalages physiques et logiques | Baseline | [MDN inset](https://developer.mozilla.org/en-US/docs/Web/CSS/inset) |
| `z-index`, `isolation` | Ordre de peinture et contexte d'empilement | Baseline | [MDN z-index](https://developer.mozilla.org/en-US/docs/Web/CSS/z-index) |
| `position: sticky` | Positionnement collant dans le conteneur de scroll | Baseline | [MDN position](https://developer.mozilla.org/en-US/docs/Web/CSS/position) |
| Top layer : popover, `<dialog>`, fullscreen, `::backdrop` | Couche de rendu au-dessus du document | Baseline (Popover API Baseline 2025) | [MDN popover](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/popover) ; [MDN ::backdrop](https://developer.mozilla.org/en-US/docs/Web/CSS/::backdrop) |
| `overlay: none` / `auto` | Permet de transitionner l'entrée/sortie du top layer (uniquement dans `transition-property` avec `transition-behavior: allow-discrete`) | Expérimental (Chromium) | [MDN overlay](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay) ; [CSS Position 4](https://drafts.csswg.org/css-position-4/) |
| `anchor-name` | Nomme un élément comme ancre : `none` ou `<dashed-ident>#` | Baseline Newly available (13 janvier 2026, Firefox 147) | [MDN anchor-name](https://developer.mozilla.org/en-US/docs/Web/CSS/anchor-name) ; [richi.codes](https://richi.codes/article/2026-11-03-css-anchor-positioning-tooltips-that-flip) |
| `position-anchor` | Associe un élément positionné à une ancre : `auto` ou `<dashed-ident>` | Baseline Newly available (14 septembre 2026, Safari 27) | [MDN position-anchor](https://developer.mozilla.org/en-US/docs/Web/CSS/position-anchor) ; [blog printemps](https://blog.printemps.tokyo/blog/css-2026-browser-native-features) |
| `position-area` | Place l'élément dans une grille 3×3 autour de l'ancre (`top`, `bottom span-right`, etc.) | Baseline 2026 | [MDN position-area](https://developer.mozilla.org/en-US/docs/Web/CSS/position-area) |
| `anchor()` | Fonction d'inset relative à l'ancre : `anchor(<anchor-side>, <length-percentage>?)` | Baseline 2026 | [MDN anchor()](https://developer.mozilla.org/en-US/docs/Web/CSS/anchor) |
| `anchor-size()` | Taille relative à l'ancre : `anchor-size(width)`, `anchor-size(height)` | Baseline 2026 | [MDN anchor-size()](https://developer.mozilla.org/en-US/docs/Web/CSS/anchor-size) |
| `position-try-fallbacks`, `position-try-order`, `position-try` | Positions de repli en cas de débordement (`flip-block`, `flip-inline`, `--custom`) | Baseline 2026 | [MDN position-try-fallbacks](https://developer.mozilla.org/en-US/docs/Web/CSS/position-try-fallbacks) |
| `@position-try` | Déclare une position de repli nommée | Baseline 2026 | [MDN @position-try](https://developer.mozilla.org/en-US/docs/Web/CSS/@position-try) |
| `position-visibility` | Masque conditionnellement l'élément ancré : `always`, `anchors-valid`, `anchors-visible`, `no-overflow` | Baseline 2026 (mais valeurs variables ; `anchor-visible` pas partout) | [MDN position-visibility](https://developer.mozilla.org/en-US/docs/Web/CSS/position-visibility) |
| `anchor-scope` | Limite la portée des noms d'ancre (`none`, `all`, `<dashed-ident>#`) | Expérimental / à vérifier | [MDN anchor-scope](https://developer.mozilla.org/en-US/docs/Web/CSS/anchor-scope) |
| `justify-self: anchor-center`, `align-self: anchor-center` | Centre l'élément sur l'ancre | Baseline 2026 | [MDN justify-self](https://developer.mozilla.org/en-US/docs/Web/CSS/justify-self) |
| `position: running(<custom-ident>)` + `element()` | Positionne un élément dans une marge de page (GCPM) | Proposition | [CSS GCPM 3](https://drafts.csswg.org/css-gcpm-3/) |
| `position: absolute` + `inset: 0` + `margin: auto` | Centrage classique d'un élément positionné | Baseline | [MDN position](https://developer.mozilla.org/en-US/docs/Web/CSS/position) |

### Inferences
- Anchor positioning est désormais utilisable en production avec un fallback : c'est le premier mécanisme CSS natif qui remplace une bibliothèque JS de positionnement.
- L'« umbrella feature » n'est pas uniformément Baseline : il faut feature-detect propriété par propriété (`position-area`, `position-try-fallbacks`, `position-visibility`, `anchor-scope`).

### Gaps
- Support exact d'`anchor-scope` et de `position-visibility: anchor-visible` par moteur.
- Statut de `position-try-order` et de `anchor-center` en dehors de Chromium/Safari.

---

## 9. Sizing : intrinsèque, stretch, fit-content(), calc-size(), interpolate-size, field-sizing, aspect-ratio, box-sizing

### Takeaway
`box-sizing`, `aspect-ratio`, les mots-clés intrinsèques (`min-content`, `max-content`, `fit-content`, `stretch`) et `contain-intrinsic-size` sont Baseline. `field-sizing` est devenu Baseline en juin 2026. `calc-size()` et `interpolate-size` restent Chromium-only (Chrome/Edge 129+), donc non Baseline. `anchor-size()` est Baseline 2026.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `width`, `height`, `min-width`, `max-width`, `min-height`, `max-height` | Dimensions physiques | Baseline | [MDN width](https://developer.mozilla.org/en-US/docs/Web/CSS/width) |
| `inline-size`, `block-size`, `min-inline-size`, `max-inline-size`, `min-block-size`, `max-block-size` | Dimensions logiques | Baseline | [MDN inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) |
| `box-sizing: content-box` / `border-box` | Inclut ou non padding et bordure dans la taille | Baseline | [MDN box-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/box-sizing) |
| `aspect-ratio: auto` / `<ratio>` / `auto <ratio>` | Ratio largeur/hauteur | Baseline | [MDN aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) |
| `min-content`, `max-content`, `fit-content`, `stretch`, `contain` | Mots-clés de sizing intrinsèque | Baseline | [MDN min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) |
| `fit-content()` | Taille plafonnée par l'argument | Baseline | [MDN fit-content()](https://developer.mozilla.org/en-US/docs/Web/CSS/fit-content_function) |
| `calc-size(<basis>, <calculation>)` | Calcul sur une taille intrinsèque (`auto`, `min-content`, `max-content`, `fit-content`, `stretch`, `contain`) en utilisant `size` | Expérimental (Chromium 129+, pas Firefox/Safari) | [MDN calc-size()](https://developer.mozilla.org/en-US/docs/Web/CSS/calc-size) ; [template.tips](https://template.tips/article/animating-to-height-auto-using-css-interpolate-size) |
| `interpolate-size: numeric-only` / `allow-keywords` | Autorise l'interpolation vers `auto` et autres mots-clés | Expérimental (Chromium 129+) | [MDN interpolate-size](https://developer.mozilla.org/en-US/docs/Web/CSS/interpolate-size) ; [danholloran](https://danholloran.me/posts/animate-to-height-auto-with-interpolate-size-and-calc-size) |
| `field-sizing: fixed` / `content` | Taille des contrôles de formulaire selon le contenu | Baseline Newly available (juin 2026) | [MDN field-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/field-sizing) |
| `contain-intrinsic-size`, `contain-intrinsic-width`, `-height`, `-inline-size`, `-block-size` | Taille de substitution pour le contenu contenu ; valeur `auto <length>` | Baseline (avec content-visibility) | [MDN contain-intrinsic-size](https://developer.mozilla.org/en-US/docs/Web/CSS/contain-intrinsic-size) |
| `anchor-size()` | Taille dérivée de l'ancre | Baseline 2026 | [MDN anchor-size()](https://developer.mozilla.org/en-US/docs/Web/CSS/anchor-size) |
| `-webkit-fill-available`, `-moz-available` | Tailles disponibles legacy | Obsolète (préfixes) | [MDN width](https://developer.mozilla.org/en-US/docs/Web/CSS/width) |
| `min-height: auto` / `min-width: auto` en flex/grid | Minimum automatique basé sur le contenu | Baseline | [MDN min-width](https://developer.mozilla.org/en-US/docs/Web/CSS/min-width) |

### Inferences
- L'animation vers `height: auto` reste un problème non résolu hors Chromium : toute implémentation qui veut supporter Firefox/Safari doit fournir une alternative (mesure JS ou `grid-template-rows: 0fr → 1fr`).
- `field-sizing: content` devenu Baseline simplifie les champs auto-dimensionnés.

### Gaps
- Support de `contain` comme mot-clé de sizing par moteur.
- Statut de `box-sizing` avec valeurs non standard (padding-box) : non standard.

---

## 10. Containment, container queries (size/style/scroll-state) et `@scope`

### Takeaway
`contain`, les container queries de taille (`@container (width > ...)`) et les unités `cq*` sont Baseline. `content-visibility` est Baseline depuis Safari 18.1 (septembre 2024 ; une source dit septembre 2025, à trancher). `@scope` est Baseline depuis mars 2026. Les style queries ont un support variable, et les scroll-state queries restent Chromium-only (Chrome 133 pour `stuck`/`snapped`/`scrollable`, Chrome 144 pour `scrolled`).

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `contain: none`, `strict`, `content`, `size`, `inline-size`, `layout`, `style`, `paint` | Isole le rendu d'un sous-arbre | Baseline | [MDN contain](https://developer.mozilla.org/en-US/docs/Web/CSS/contain) |
| `content-visibility: visible` / `auto` / `hidden` | Saute le rendu du contenu hors écran ou masqué | Baseline (Safari 18.1 ; date 2024 vs 2025 contestée) | [MDN content-visibility](https://developer.mozilla.org/en-US/docs/Web/CSS/content-visibility) ; [team explainer](https://moorthy-s-lab.github.io/css-content-vis) ; [Web Perf Clinic](https://webperfclinic.com/article/css-content-visibility-rendering-performance-guide) |
| `container-type: normal` / `size` / `inline-size` / `scroll-state` | Déclare un conteneur interrogeable | Baseline pour `size`/`inline-size` ; `scroll-state` Chromium-only | [MDN container-type](https://developer.mozilla.org/en-US/docs/Web/CSS/container-type) |
| `container-name`, `container` | Nom et raccourci du conteneur | Baseline | [MDN container-name](https://developer.mozilla.org/en-US/docs/Web/CSS/container-name) |
| `@container (min-width: ...)`, `(width > ...)` | Container query de taille | Baseline | [MDN @container](https://developer.mozilla.org/en-US/docs/Web/CSS/@container) |
| `@container style(--x: y)` | Container query de style (valeur de propriété custom) | Standardisé (support variable) | [MDN @container](https://developer.mozilla.org/en-US/docs/Web/CSS/@container) ; [LogRocket](https://blog.logrocket.com/container-queries-2026) |
| `@container scroll-state(stuck: top)`, `snapped`, `scrollable`, `scrolled` | Container query d'état de scroll | Expérimental (Chromium 133/144 ; pas Firefox/Safari) | [MDN @container](https://developer.mozilla.org/en-US/docs/Web/CSS/@container) ; [caniuse](https://caniuse.com/css-container-queries-scroll-state) ; [Alexander Burgos](https://alexanderburgos.netlify.app/blog/css-scroll-state-queries-sticky-snapped-no-javascript) |
| `cqw`, `cqh`, `cqi`, `cqb`, `cqmin`, `cqmax` | Unités relatives au conteneur | Baseline | [MDN cqw](https://developer.mozilla.org/en-US/docs/Web/CSS/length#container_query_length_units) |
| `@scope (.a) to (.b)` | Limite la portée des sélecteurs entre deux bornes | Baseline Newly available (mars 2026) | [MDN @scope](https://developer.mozilla.org/en-US/docs/Web/CSS/@scope) ; [OpenReplay](https://blog.openreplay.com/native-css-scope) |
| `:scope` | Élément racine de la portée | Baseline | [MDN :scope](https://developer.mozilla.org/en-US/docs/Web/CSS/:scope) |
| `contain-intrinsic-size` | Taille de substitution pour le contenu contenu | Baseline | [MDN contain-intrinsic-size](https://developer.mozilla.org/en-US/docs/Web/CSS/contain-intrinsic-size) |

### Inferences
- Les container queries de taille sont le seul mécanisme de layout « contextuel » réellement interopérable ; les scroll-state queries sont une extension puissante mais mono-moteur.
- `@scope` est une fonctionnalité de cascade, pas de layout, mais elle change la façon dont un framework organise ses composants.

### Gaps
- Support exact des style queries par moteur.
- Date Baseline exacte de `content-visibility` (2024 vs 2025 selon les sources).
- Support de `container-type: scroll-state` en dehors de Chromium.

---

## 11. Overflow et scrolling : overflow-*, scroll snap, scrollbar-gutter, overscroll-behavior, scroll markers, unités viewport

### Takeaway
Les fondamentaux (`overflow`, scroll snap, `overscroll-behavior`, `scrollbar-gutter`, unités viewport dynamiques) sont Baseline. Les scroll markers (`::scroll-marker`, `::scroll-button()`, `scroll-marker-group`) sont Chromium 135+ et peut-être Safari 19 (sources contradictoires), pas Firefox. Les scroll-state queries sont traitées en section 10. Les scroll-driven animations sont hors périmètre (chercheur animation).

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `overflow: visible`, `hidden`, `clip`, `scroll`, `auto` | Gestion du débordement ; `clip` interdit tout scroll | Baseline | [MDN overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) |
| `overflow-x`, `overflow-y` | Axes physiques | Baseline | [MDN overflow-x](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-x) |
| `overflow-clip-margin` | Marge de peinture au-delà du clip | Standardisé (support variable) | [MDN overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin) |
| `overflow: overlay` | Ancienne valeur de scrollbar par-dessus le contenu | Obsolète (retirée) | [MDN overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) |
| `scrollbar-gutter: auto` / `stable` / `both-edges` | Réserve la gouttière de scrollbar | Baseline | [MDN scrollbar-gutter](https://developer.mozilla.org/en-US/docs/Web/CSS/scrollbar-gutter) |
| `scrollbar-width: auto` / `thin` / `none` | Épaisseur de scrollbar | Baseline | [MDN scrollbar-width](https://developer.mozilla.org/en-US/docs/Web/CSS/scrollbar-width) |
| `scrollbar-color` | Couleurs de scrollbar | Baseline | [MDN scrollbar-color](https://developer.mozilla.org/en-US/docs/Web/CSS/scrollbar-color) |
| `scroll-behavior: auto` / `smooth` | Défilement animé | Baseline | [MDN scroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-behavior) |
| `scroll-margin-*`, `scroll-padding-*` | Marges/paddings de snap et de scrollIntoView | Baseline | [MDN scroll-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin) |
| `scroll-snap-type`, `scroll-snap-align`, `scroll-snap-stop` | Snap de défilement | Baseline | [MDN scroll-snap-type](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-snap-type) |
| `overscroll-behavior`, `overscroll-behavior-x`, `-y` | `auto`, `contain`, `none` : contrôle du scroll chaining | Baseline | [MDN overscroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/overscroll-behavior) |
| `scroll-marker-group: none` / `before` / `after` | Groupe de marqueurs d'un scroller | Expérimental (Chromium) | [CSS Overflow 5](https://drafts.csswg.org/css-overflow-5/) ; [Chrome for Developers](https://developer.chrome.com/blog/carousels-with-css) |
| `::scroll-marker`, `::scroll-marker-group` | Marqueurs de pagination générés | Expérimental (Chromium 135+ ; Safari 19 selon une source, non selon une autre) | [Chrome for Developers](https://developer.chrome.com/blog/carousels-with-css) ; [Trade Assistance](https://trade-assistance.com/blog/native-css-carousels-scroll-marker-scroll-button) ; [SitePoint](https://www.sitepoint.com/scrolldriven-css-in-2026-building-carousels-without-javascript) |
| `::scroll-button(<direction>)` | Boutons de scroll générés (`prev`, `next`, `up`, `down`, `left`, `right`) | Expérimental (Chromium 135+) | [CSS Overflow 5](https://drafts.csswg.org/css-overflow-5/) ; [Chrome for Developers](https://developer.chrome.com/blog/carousels-with-css) |
| `:target-current` | Cible actuellement visible/snappée d'un marqueur | Expérimental (Chromium) | [CSS Overflow 5](https://drafts.csswg.org/css-overflow-5/) |
| `scroll-target-group` | Déclare un groupe de cibles de scroll | Expérimental / à vérifier | [CSS Overflow 5](https://drafts.csswg.org/css-overflow-5/) |
| `scroll-start` | Position de scroll initiale | Proposition / à vérifier | [CSS Overflow 5](https://drafts.csswg.org/css-overflow-5/) |
| `::scrollbar` | Pseudo-élément de scrollbar stylable | Proposition | [CSS Scrollbars 2](https://drafts.csswg.org/css-scrollbars-2/) |
| `vw`, `vh`, `vmin`, `vmax` | Unités viewport classiques | Baseline | [MDN vw](https://developer.mozilla.org/en-US/docs/Web/CSS/vw) |
| `svw`, `svh`, `lvw`, `lvh`, `dvw`, `dvh`, `svmin`, `dvmax`, etc. | Unités viewport small/large/dynamic | Baseline | [MDN dvh](https://developer.mozilla.org/en-US/docs/Web/CSS/dvh) |
| `vi`, `vb`, `dvi`, `dvb`, `svi`, `svb`, `lvi`, `lvb` | Unités viewport logiques | Baseline | [MDN vi](https://developer.mozilla.org/en-US/docs/Web/CSS/vi) |
| `env(safe-area-inset-*)` | Zones sûres des encoches | Baseline (support variable) | [MDN env()](https://developer.mozilla.org/en-US/docs/Web/CSS/env) |

### Inferences
- Le scrolling CSS est devenu un mini-langage de composants (snap + markers + buttons + state queries) : un framework doit décider s'il fournit ces primitives ou laisse l'auteur les écrire.
- `overflow: clip` change la sémantique de contenant pour les positioned descendants par rapport à `hidden` : ce n'est pas un simple alias.

### Gaps
- Support de `::scroll-marker`/`::scroll-button()` en Safari (sources contradictoires : Safari 19 vs non supporté).
- Statut de `scroll-target-group`, `scroll-start` et `::scrollbar`.

---

## 12. Gap decorations, reading-flow/reading-order, box-decoration-break, margin collapsing

### Takeaway
Trois chantiers distincts : les gap decorations (`row-rule`, `column-rule` étendus, `rule`, `rule-break`, `rule-inset`) sont en Chromium 149 seulement ; `reading-flow`/`reading-order` sont en Chromium 137+, Safari 26.4 et Firefox derrière flag ; `box-decoration-break` reste non-Baseline. Le margin collapsing est un comportement standard mais sans propriété dédiée : `margin-trim` et `margin-break` sont des propositions.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `column-rule` en grid/flex | Étend le filet multicol aux gaps grid/flex | Expérimental (Chromium 149) | [Chrome for Developers](https://developer.chrome.com/blog/gap-decorations-stable) ; [DEV](https://dev.to/richicodes/css-gap-decorations-lines-between-grid-items-3pp1) |
| `row-rule` | Filet horizontal dans les gaps | Expérimental (Chromium 149) | [Chrome for Developers](https://developer.chrome.com/blog/gap-decorations-stable) |
| `rule` | Raccourci des deux axes | Expérimental | [CSS Gap Decorations 1](https://drafts.csswg.org/css-gaps-1/) |
| `rule-break: none` / `intersection` / `adjacent` | Comportement des filets aux intersections | Expérimental | [CSS Gap Decorations 1](https://drafts.csswg.org/css-gaps-1/) |
| `rule-inset`, `rule-visibility-items` | Contrôle des extrémités et des gaps décorés | Expérimental | [CSS Gap Decorations 1](https://drafts.csswg.org/css-gaps-1/) |
| `row-rule-inset-cap`, `-junction`, `-start`, `-end` ; `column-rule-inset-*` | Réglage fin des extrémités et jonctions | Expérimental | [CSS-Tricks](https://css-tricks.com/css-gap-decorations-now-available) |
| `reading-flow: normal` / `flex-visual` / `flex-flow` / `grid-rows` / `grid-columns` / `grid-order` / `source-order` | Ordre de lecture et de focus dans un conteneur | Expérimental (Chrome 137+, Safari 26.4, Firefox flag) | [MDN reading-flow](https://developer.mozilla.org/en-US/docs/Web/CSS/reading-flow) ; [Chrome for Developers](https://developer.chrome.com/blog/reading-flow) ; [DEV](https://dev.to/grimicorn/css-reading-flow-fix-the-tab-order-your-layout-broke-2j2k) |
| `reading-order` | Ajuste l'ordre d'un enfant dans le flux de lecture | Expérimental (même support) | [MDN reading-order](https://developer.mozilla.org/en-US/docs/Web/CSS/reading-order) |
| `box-decoration-break: slice` / `clone` | Décorations par fragment | Standardisé (support partiel ; Chrome 130, Firefox 32, Safari préfixé) | [caniuse](https://caniuse.com/css-boxdecorationbreak) ; [Chrome for Developers](https://developer.chrome.com/blog/box-decoration-break) |
| Margin collapsing | Fusion des marges adjacentes, parent/enfant et blocs vides | Standard (CSS 2.1 §8.3.1) | [MDN margin](https://developer.mozilla.org/en-US/docs/Web/CSS/margin) |
| `margin-trim` | Supprime les marges aux bords du conteneur : `none`, `block`, `inline`, `block-start`, `block-end`, `inline-start`, `inline-end` | Proposition / support très partiel | [CSS Box 4](https://drafts.csswg.org/css-box-4/) ; [MDN margin-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-trim) |
| `margin-break: auto` / `keep` / `discard` | Marge au début d'un fragment | Proposition | [CSS Fragmentation 4](https://drafts.csswg.org/css-break-4/) |

### Inferences
- Gap decorations sont purement picturales : elles ne changent pas le layout, ce qui en fait une extension à faible risque mais à support très limité.
- `reading-flow` ne change ni le layout ni la peinture, seulement l'ordre de focus/lecture : c'est une fonctionnalité d'accessibilité, pas de layout.
- `box-decoration-break` est le parfait exemple d'une propriété « standardisée mais pas Baseline » : Firefox l'a depuis 2014, Safari seulement en préfixe inline.

### Gaps
- Support exact de `margin-trim` par moteur.
- Version Chromium exacte du déploiement des gap decorations (139 avec flag vs 149 stable selon les sources).
- Support Safari de `reading-flow` (26.4 selon une source, non supporté selon une autre).

---

## 13. Propriétés logiques, direction et writing-mode mapping

### Takeaway
Les propriétés logiques (`margin-block`, `padding-inline`, `inset-block`, `inline-size`, `border-start-start-radius`, etc.) sont Baseline et constituent la base d'un layout indépendant de la direction. `direction` et `writing-mode` sont Baseline pour les modes principaux. Les valeurs logiques de `float`/`clear` et de `caption-side` restent inégalement supportées, et `writing-mode: sideways-*` est loin d'être universel.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `direction: ltr` / `rtl` | Direction de base du texte | Baseline | [MDN direction](https://developer.mozilla.org/en-US/docs/Web/CSS/direction) |
| `writing-mode: horizontal-tb` / `vertical-rl` / `vertical-lr` | Orientation du flux | Baseline | [MDN writing-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode) |
| `writing-mode: sideways-rl` / `sideways-lr` | Texte couché | Standardisé (support variable) | [CSS Writing Modes 4](https://drafts.csswg.org/css-writing-modes-4/) |
| `margin-block`, `margin-inline`, `margin-block-start/end`, `margin-inline-start/end` | Marges logiques | Baseline | [MDN margin-block](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block) |
| `padding-block`, `padding-inline`, `padding-block-start/end`, `padding-inline-start/end` | Paddings logiques | Baseline | [MDN padding-block](https://developer.mozilla.org/en-US/docs/Web/CSS/padding-block) |
| `border-block`, `border-inline`, `border-block-start/end`, `border-inline-start/end` | Bordures logiques | Baseline | [MDN border-block](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block) |
| `border-start-start-radius`, `border-start-end-radius`, `border-end-start-radius`, `border-end-end-radius` | Coins logiques | Standardisé (support variable) | [MDN border-start-start-radius](https://developer.mozilla.org/en-US/docs/Web/CSS/border-start-start-radius) |
| `inset-block`, `inset-inline`, `inset-block-start/end`, `inset-inline-start/end` | Décalages logiques | Baseline | [MDN inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block) |
| `inline-size`, `block-size`, `min-inline-size`, `max-inline-size`, `min-block-size`, `max-block-size` | Dimensions logiques | Baseline | [MDN inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) |
| `text-align: start` / `end` | Alignement logique | Baseline | [MDN text-align](https://developer.mozilla.org/en-US/docs/Web/CSS/text-align) |
| `float: inline-start` / `inline-end` | Flottant logique | Standardisé (support variable) | [MDN float](https://developer.mozilla.org/en-US/docs/Web/CSS/float) |
| `clear: inline-start` / `inline-end` | Clear logique | Standardisé (support variable) | [MDN clear](https://developer.mozilla.org/en-US/docs/Web/CSS/clear) |
| `caption-side: block-start` / `block-end` | Légende de table logique | Standardisé (support variable) | [CSS Tables 3](https://drafts.csswg.org/css-tables-3/) |
| `resize: block` / `inline` | Redimensionnement logique | Standardisé (support variable) | [MDN resize](https://developer.mozilla.org/en-US/docs/Web/CSS/resize) |
| `scroll-margin-block`, `scroll-padding-inline` | Snap logique | Standardisé (support variable) | [CSS Scroll Snap 1](https://drafts.csswg.org/css-scroll-snap-1/) |
| `overflow-block`, `overflow-inline` | Débordement logique | Proposition / à vérifier | [CSS Overflow 3](https://drafts.csswg.org/css-overflow-3/) |
| `anchor()` avec `start`, `end`, `self-start`, `self-end`, `inside`, `outside`, `center` | Côtés d'ancre logiques | Baseline 2026 | [MDN anchor()](https://developer.mozilla.org/en-US/docs/Web/CSS/anchor) |

### Inferences
- Les propriétés logiques sont le socle d'un rendu correct en `rtl` et en vertical : un framework qui ne les implémente pas devra dupliquer chaque propriété physique.
- Le mapping logique dépend de `writing-mode` et `direction` ; il ne suffit pas de renommer les propriétés.

### Gaps
- Support exact des valeurs logiques de `float`, `clear`, `caption-side`, `resize`.
- Statut d'`overflow-block`/`overflow-inline`.

---

## 14. Paysage expérimental et propositions-only (CSSWG, WICG, Houdini)

### Takeaway
Au-delà des features déjà citées, le paysage « proposition » comprend les exclusions, les regions, les page floats, `shape-inside`, les margin boxes de page, `margin-trim`, `margin-break`, `::column`, `::scrollbar`, le Houdini Layout API et `display-visibility`. Plusieurs sont de facto abandonnées (Regions, Exclusions) ; d'autres sont des drafts actifs (Grid 3, Gap Decorations, Anchor Positioning 2, Overflow 5, Display 4). Aucune ne doit être supposée supportée par un moteur sans vérification.

### Cited Findings
| Nom CSS exact | Description | Statut | Source |
|---|---|---|---|
| `flow-into`, `flow-from`, `region-fragment` | CSS Regions : contenu coulant dans des régions | Obsolète (retiré des moteurs ; Safari préfixé historique) | [CSS Regions 1](https://drafts.csswg.org/css-regions-1/) |
| `wrap-flow`, `wrap-through` | CSS Exclusions : contenu contournant un élément | Proposition abandonnée | [CSS Exclusions 1](https://drafts.csswg.org/css-exclusions-1/) |
| `float: top` / `bottom`, `float-reference`, `float-defer` | Page floats | Proposition | [CSS Page Floats 3](https://drafts.csswg.org/css-page-floats-3/) |
| `shape-inside`, `shape-padding` | Forme intérieure de contenu | Proposition | [CSS Shapes 2](https://drafts.csswg.org/css-shapes-2) |
| `margin-trim` | Suppression des marges aux bords | Proposition / support très partiel | [CSS Box 4](https://drafts.csswg.org/css-box-4/) |
| `margin-break` | Marge au début d'un fragment | Proposition | [CSS Fragmentation 4](https://drafts.csswg.org/css-break-4/) |
| `::column` | Pseudo-élément de colonne | Proposition | [CSS Multicol 2](https://drafts.csswg.org/css-multicol-2/) |
| `::scrollbar` | Pseudo-élément de scrollbar | Proposition | [CSS Scrollbars 2](https://drafts.csswg.org/css-scrollbars-2/) |
| `display-visibility` | Contrôle de génération de boîte (Display 4) | Proposition | [CSS Display 4](https://www.w3.org/TR/2026/WD-css-display-4-20261203) |
| `display: run-in` | En-tête run-in | Obsolète de facto | [CSSWG #9784](https://github.com/w3c/csswg-drafts/issues/9784) |
| Layout API Houdini : `layout()`, `display: layout(<custom-ident>)`, `CSS.registerLayout`, `LayoutWorklet` | Layout custom en worklet | Expérimental (Chromium origin trial ; pas d'autre moteur) | [CSS Layout API 1](https://drafts.css-houdini.org/css-layout-api-1/) |
| `@page` margin boxes | Contenu dans les marges de page | Proposition (non implémentée par les navigateurs) | [CSS Page 3](https://drafts.csswg.org/css-page-3/) |
| `position: running()` / `element()` | Élément courant dans une marge de page | Proposition (GCPM) | [CSS GCPM 3](https://drafts.csswg.org/css-gcpm-3/) |
| `border-shape` | Forme de bordure | Expérimental (Chromium) | [CSS Borders 4](https://drafts.csswg.org/css-borders-4/) |
| `item-pack`, `align-tracks`, `justify-tracks` | Propriétés de packing/alignement des lanes | Proposition (Grid 3) | [CSS Grid 3](https://drafts.csswg.org/css-grid-3/) |
| `scroll-target-group`, `scroll-start` | Ciblage et position initiale de scroll | Proposition / expérimental | [CSS Overflow 5](https://drafts.csswg.org/css-overflow-5/) |
| `anchor-scope` | Portée des noms d'ancre | Expérimental / à vérifier | [MDN anchor-scope](https://developer.mozilla.org/en-US/docs/Web/CSS/anchor-scope) |

### Inferences
- Le pipeline CSSWG est désormais très orienté « composants » : anchor positioning, gap decorations, carousels, reading flow. Le layout fondamental (tables, fragmentation) bouge peu.
- Les propositions les plus mortes sont celles qui touchent à la composition de pages (Regions, Exclusions, page floats) : les navigateurs n'ont jamais voulu les implémenter.

### Gaps
- Statut du Houdini Layout API en 2026 (origin trial active ou abandonnée ?).
- Statut exact de `display-visibility` (sémantique et implémentations).
- Liste à jour des issues CSSWG ouvertes sur `display: run-in`, `shape-inside`, `margin-trim`.

---

## Sources principales consultées

- MDN CSS reference : <https://developer.mozilla.org/en-US/docs/Web/CSS>
- caniuse : <https://caniuse.com/>
- CSSWG drafts : <https://drafts.csswg.org/>
- CSSWG issues : <https://github.com/w3c/csswg-drafts/issues>
- Chrome for Developers : <https://developer.chrome.com/blog/>
- CSS Grid 3 : <https://drafts.csswg.org/css-grid-3/>
- CSS Gap Decorations 1 : <https://drafts.csswg.org/css-gaps-1/>
- CSS Overflow 5 : <https://drafts.csswg.org/css-overflow-5/>
- CSS Conditional 5 : <https://drafts.csswg.org/css-conditional-5/>
- CSS Anchor Positioning 1 : <https://drafts.csswg.org/css-anchor-position-1/>
- CSS Display 4 : <https://www.w3.org/TR/2026/WD-css-display-4-20261203>

> Note de fiabilité : les statuts 2026 (Anchor Positioning Baseline, Grid Lanes Safari 26.4, gap decorations Chromium 149, text-box-trim Firefox 154, field-sizing juin 2026, @scope mars 2026, reading-flow) proviennent des sources web citées, souvent des blogs secondaires. Les dates exactes et les versions de navigateur doivent être revérifiées sur MDN BCD/caniuse avant d'être publiées comme faits définitifs.
