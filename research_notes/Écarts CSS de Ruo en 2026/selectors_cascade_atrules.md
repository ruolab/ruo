# Sélecteurs, cascade, variables, nesting et at-rules CSS au 12 décembre 2026

> Notes de recherche destinées à l'analyse d'écarts du framework Ruo. Aucune hypothèse sur ce que Ruo supporte : tout est inventorié à partir de l'état du Web au 12 décembre 2026. Les éléments marqués **[2026]** ont été livrés après mon état de connaissances interne ; je m'appuie alors uniquement sur les sources datées citées. Les statuts « Baseline » sont ceux de web-features/MDN au moment des sources ; ils bougent vite et doivent être revérifiés avant décision.

## 1. Sélecteurs

### Takeaway
Le socle Selectors 3/4 est Baseline et stable. En 2026, les mouvements notables sont le premier Working Draft de Selectors Level 5 (février 2026), l'adoption du *class prefix selector* (août 2026), la livraison des pseudo-classes d'état des médias (`:playing`, `:paused`, etc.) dans Chrome 158, `:navigation-source` (Chrome 156), et la généralisation de `:open`/`:closed` (Chrome 133, Firefox 136, Safari 26.5). `:has()` est Baseline depuis décembre 2023 ; `:state()` et `:has-slotted` restent à support variable.

### Cited Findings

#### Sélecteurs simples, combinateurs et attributs

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| `E`, `*`, `.class`, `#id` | Type, universel, classe, identifiant | Baseline (CSS 2.1/Selectors 3) | [MDN Selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_selectors) |
| `[attr]`, `[attr=value]`, `[attr~=value]`, `[attr\|=value]`, `[attr^=value]`, `[attr$=value]`, `[attr*=value]` | Sélecteurs d'attribut, tous opérateurs | Baseline, largement disponibles depuis juillet 2015 | [MDN Attribute selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors) |
| `[attr=value i]`, `[attr=value s]` | Drapeaux de casse insensible (`i`) / sensible (`s`) | Standardisé, Baseline | [MDN Attribute selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors) |
| `A B`, `A > B`, `A + B`, `A ~ B` | Combinateurs descendant, enfant, frère adjacent, frère général | Baseline (Selectors 3) | [MDN CSS_selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_selectors) |
| `A \|\| B` | Combinateur de colonne (column combinator) | Selectors 4 ; support navigateur très limité/expérimental en 2026 | [MDN Selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_selectors) |
| `&` | Nesting selector | Baseline depuis décembre 2023 | [MDN Nesting selector](https://developer.mozilla.org/docs/Web/CSS/Nesting_selector) |
| `ns\|E`, `*\|E`, `\|E` | Sélecteurs avec namespace (liés à `@namespace`) | Standardisé ; usage marginal (XML/SVG) | [MDN @namespace](https://developer.mozilla.org/en-US/docs/Web/CSS/@namespace) |

#### Pseudo-classes

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| `:hover`, `:active`, `:focus`, `:focus-within`, `:focus-visible` | États d'interaction et de focus | Baseline | [MDN Pseudo-classes](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes) |
| `:checked`, `:disabled`, `:enabled`, `:required`, `:optional`, `:valid`, `:invalid`, `:in-range`, `:out-of-range`, `:default`, `:indeterminate`, `:placeholder-shown`, `:read-only`, `:read-write` | États de formulaires | Baseline (Selectors 4/HTML) | [MDN Pseudo-classes](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes) |
| `:autofill` | Champ rempli automatiquement | Standardisé, Baseline avec variantes préfixées historiques (`:-webkit-autofill`) | [MDN :autofill](https://developer.mozilla.org/en-US/docs/Web/CSS/:autofill) |
| `:user-valid`, `:user-invalid` | Validité après interaction utilisateur | Baseline (Chrome 119, Safari 16.5, Firefox 88) | [MDN :user-valid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-valid) |
| `:root`, `:empty`, `:first-child`, `:last-child`, `:only-child`, `:nth-child()`, `:nth-last-child()`, `:nth-of-type()`, `:nth-last-of-type()`, `:first-of-type`, `:last-of-type`, `:only-of-type` | Pseudo-classes structurelles | Baseline | [MDN Pseudo-classes](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes) |
| `:nth-child(An+B of S)`, `:nth-last-child(An+B of S)` | Filtrage par liste de sélecteurs | Standardisé, Baseline | [MDN :nth-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:nth-child) |
| `:is()`, `:where()`, `:not()` | Listes de sélecteurs ; `:where()` a une spécificité nulle | Baseline | [MDN :is](https://developer.mozilla.org/en-US/docs/Web/CSS/:is) |
| `:has()` | Sélecteur relationnel (parent/descendant conditionnel) | Baseline depuis décembre 2023 (Firefox 121 fut le dernier moteur) ; largement disponible ensuite | [MDN :has](https://developer.mozilla.org/en-US/docs/Web/CSS/:has) ; [State of CSS 2026](https://web-standards.dev/news/2026/08/state-of-css-2026) |
| `:scope` | Élément de référence du scope | Baseline | [MDN :scope](https://developer.mozilla.org/en-US/docs/Web/CSS/:scope) |
| `:lang()`, `:dir()` | Langue et directionnalité | Baseline (support de `:dir()` généralisé vers 2023) | [MDN :dir](https://developer.mozilla.org/en-US/docs/Web/CSS/:dir) |
| `:link`, `:visited`, `:any-link` | Liens | Baseline | [MDN :any-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:any-link) |
| `:local-link` | Lien vers la même origine | Proposition Selectors 4/5 ; aucun navigateur ne l'implémente | [MDN CSS_selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors) |
| `:target`, `:target-within` | Cible de fragment ; `:target-within` est une proposition | `:target` Baseline ; `:target-within` non implémenté | [MDN Selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_selectors) |
| `:defined` | Élément défini (custom element ou natif) | Baseline | [MDN :defined](https://developer.mozilla.org/en-US/docs/Web/CSS/:defined) |
| `:host`, `:host()`, `:host-context()` | Shadow DOM hôte | `:host`/`:host()` Baseline ; `:host-context()` support variable (Chromium/WebKit, pas Firefox) | [MDN :host](https://developer.mozilla.org/en-US/docs/Web/CSS/:host) |
| `:modal` | Élément modal (`<dialog>`, fullscreen) | Baseline (Chrome 105, Firefox 103, Safari 15.6) | [MDN :modal](https://developer.mozilla.org/en-US/docs/Web/CSS/:modal) |
| `:popover-open` | Popover ouvert | Baseline nouvellement disponible janvier 2025 | [Roo, Modern CSS 2026](https://roo.beehiiv.com/p/modern-css-2026-course) |
| `:open`, `:closed` | Élément ouvert/fermé (`details`, `dialog`, `select`, picker) | Nouvellement disponible 2026 : Chrome 133, Firefox 136, Safari 26.5 **[2026]** | [richi.codes, 2 déc. 2026](https://richi.codes/article/2026-12-02-css-open-and-toggleevent-source-who-opened-what) |
| `:state()` | État personnalisé d'un custom element (`CustomStateSet`) | Support variable ; une source secondaire annonce un statut Baseline largement disponible en 2026, à vérifier sur MDN/caniuse | [caniuse :state()](https://caniuse.com/mdn-css_selectors_state) ; [Online Learning Portal](https://onlinelearningportal.website/css-state-pseudo-class-baseline-widely-available) |
| `:has-slotted()` | Contenu distribué dans un slot | Expérimental : Firefox 136 seulement (pas Safari, pas Chrome) | [css.dev :has-slotted](https://css.dev/selectors/has-slotted) |
| `:blank` | Élément vide (redéfini dans Selectors 4/5, initialement vide ou espaces blancs) | Proposition ; pas de support navigateur fiable | [MDN Selectors Level 5](https://drafts.csswg.org/selectors-5) |
| `:target-current` | Cible courante d'un carrousel/scroll marker | Expérimental Chromium (scroll markers, Chrome 135+) | [Trade Assistance, carrousels CSS](https://trade-assistance.com/blog/native-css-carousels-scroll-marker-scroll-button) |
| `:playing`, `:paused`, `:seeking`, `:buffering`, `:stalled`, `:muted`, `:volume-locked` | États de lecture des médias | Livrées dans Chrome 158 en 2026 (Interop 2026), rejoignant Safari et Firefox ; nouvellement disponibles 2026 **[2026]** | [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |
| `:fullscreen` | Plein écran | Baseline | [MDN :fullscreen](https://developer.mozilla.org/en-US/docs/Web/CSS/:fullscreen) |
| `:picture-in-picture` | Mode image dans l'image | Support variable (Chromium/WebKit, Firefox partiel) | [MDN :picture-in-picture](https://developer.mozilla.org/en-US/docs/Web/CSS/:picture-in-picture) |
| `:current`, `:past`, `:future` | Pseudo-classes temporelles (WebVTT) | Proposition/implémentation partielle, pas de support CSS fiable | [Selectors Level 5](https://w3.org/TR/selectors-5) |
| `:active-view-transition`, `:active-view-transition-type()` | Transition de vue en cours / type | `:active-view-transition` Baseline nouvellement disponible janvier 2026 **[2026]** | [printemps.tokyo, CSS 2026](https://blog.printemps.tokyo/blog/css-2026-browser-native-features) |
| `:navigation-source` | Élément qui a déclenché la navigation (cross-document) | Expérimental : Chrome 156, CSS Navigation 1 **[2026]** | [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |
| `:toggle()` | État d'un toggle CSS | Proposition (brouillon non officiel de CSS Toggles), prototypage Chromium | [CSS Toggles](https://tabatkins.github.io/css-toggle) ; [LogRocket](https://blog.logrocket.com/advanced-guide-css-toggle-pseudo-class) |

#### Selectors Level 5 (travaux CSSWG)

| Élément | Statut | Source |
|---|---|---|
| Selectors Level 5 | Premier Working Draft public le 17 février 2026 **[2026]** | [W3C News](https://w3.org/news/2026/first-public-working-draft-selectors-level-5) |
| Class prefix selector | Adopté dans Selectors Level 5 par résolution CSSWG du 6 août 2026 **[2026]** ; proposition de Lea Verou (2024) | [ovfile](https://ovfile.com/css-selectors-level-5-spec-formally-adopts-the-class-prefix-selector-proposal) |

### Inferences
- Le socle de sélection est très mature : les manques restants concernent surtout les sélecteurs liés au shadow DOM (`:has-slotted`, `:host-context()`), au temps (`:current`, `:past`, `:future`) et aux états propriétaires (`:state()`, `:toggle()`).
- `:has()` étant Baseline depuis 2023, un framework qui ne l'exploite pas passe à côté du principal levier de sélection relationnelle de la décennie.
- Les sélecteurs 2026 récents (`:navigation-source`, `:target-current`, `:active-view-transition-type()`) sont liés à des fonctionnalités de navigation/scroll et restent mono-moteur.

### Gaps
- Statut exact de `:state()` et de `:closed` par navigateur au 12 décembre 2026 : les sources secondaires divergent, MDN/caniuse doivent être revérifiés.
- Support réel du column combinator `||` en 2026 : je n'ai pas trouvé de source primaire récente fiable.
- `:blank` : la définition a changé plusieurs fois dans les drafts ; aucune implémentation navigateur confirmée.

## 2. Pseudo-éléments

### Takeaway
Les pseudo-éléments classiques (`::before`, `::after`, `::marker`, `::selection`, `::placeholder`, `::backdrop`, `::part()`, `::slotted()`) sont Baseline. En 2026, trois familles sont encore expérimentales et mono-moteur : les carrousels natifs (`::scroll-marker`, `::scroll-marker-group`, `::scroll-button()`), le select personnalisable (`::picker()`, `::picker-icon`, `::checkmark`) et les pseudo-éléments de recherche/colonnes (`::search-text`, `::column`). Les pseudo-éléments de view transition sont livrés mais leur Baseline dépend du périmètre (même document vs cross-document).

### Cited Findings

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| `::before`, `::after` | Contenu généré | Baseline | [MDN ::before](https://developer.mozilla.org/en-US/docs/Web/CSS/::before) |
| `::first-line`, `::first-letter` | Première ligne / première lettre | Baseline | [MDN ::first-line](https://developer.mozilla.org/en-US/docs/Web/CSS/::first-line) |
| `::selection` | Sélection utilisateur | Baseline | [MDN ::selection](https://developer.mozilla.org/en-US/docs/Web/CSS/::selection) |
| `::placeholder` | Texte indicatif de champ | Baseline | [MDN ::placeholder](https://developer.mozilla.org/en-US/docs/Web/CSS/::placeholder) |
| `::marker` | Marqueur de liste / summary | Baseline | [MDN ::marker](https://developer.mozilla.org/en-US/docs/Web/CSS/::marker) |
| `::backdrop` | Arrière-plan des éléments en top layer | Baseline | [MDN ::backdrop](https://developer.mozilla.org/en-US/docs/Web/CSS/::backdrop) |
| `::file-selector-button` | Bouton du champ fichier | Baseline | [MDN ::file-selector-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::file-selector-button) |
| `::cue`, `::cue()` | Sous-titres WebVTT | Standardisé, support variable selon les propriétés autorisées | [MDN ::cue](https://developer.mozilla.org/en-US/docs/Web/CSS/::cue) |
| `::part()` | Parties exposées par un shadow tree | Baseline | [MDN ::part](https://developer.mozilla.org/en-US/docs/Web/CSS/::part) |
| `::slotted()` | Élément distribué dans un slot | Baseline | [MDN ::slotted](https://developer.mozilla.org/en-US/docs/Web/CSS/::slotted) |
| `::highlight()` | Custom highlights (API Highlight) | Support variable (Chrome 105+, Safari 17.2+, Firefox plus récent) | [MDN ::highlight](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) |
| `::target-text` | Texte ciblé par un fragment | Support variable (Chrome 89+, Safari 17.4+ ; Firefox incomplet) | [MDN ::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text) |
| `::spelling-error`, `::grammar-error` | Faute d'orthographe/grammaire | Proposition/expérimental ; support très limité | [MDN ::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error) |
| `::details-content` | Contenu repliable de `<details>` | Livré récemment ; MDN indique un support sur les dernières versions **[2026]** | [MDN ::details-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::details-content) |
| `::search-text` | Chaîne trouvée par la recherche dans la page | Expérimental, implémentations récentes | [MDN ::search-text](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text) |
| `::scroll-marker`, `::scroll-marker-group`, `::scroll-button()` | Carrousel natif : pastilles, groupe, boutons précédent/suivant | Expérimental : Chrome/Edge 135+ (avril 2025), pas Firefox/Safari ; non Baseline | [Trade Assistance](https://trade-assistance.com/blog/native-css-carousels-scroll-marker-scroll-button) ; [MDN ::scroll-marker](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker) |
| `::picker()`, `::picker-icon`, `::checkmark` | Select personnalisable (`appearance: base-select`) | Limité : Chrome/Edge 135+, Safari 27 ; pas Firefox ; non Baseline | [UI Archives](https://uiarchives.com/blog/customizable-select-base-select-guide) ; [MDN ::checkmark](https://developer.mozilla.org/en-US/docs/Web/CSS/::checkmark) |
| `::column` | Boîtes de colonne d'un conteneur multicol | Expérimental/partiel ; utilisé par Chrome pour le multicol wrappé (Chrome 145) **[2026]** | [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) ; [CSS Multicol 2](https://drafts.csswg.org/css-multicol-2/) |
| `::view-transition`, `::view-transition-group()`, `::view-transition-image-pair()`, `::view-transition-old()`, `::view-transition-new()` | Arbre de transition de vue | Livré ; transitions même document Baseline octobre 2025 ; cross-document partiel (Chromium + Safari en 2026) | [Roo, Modern CSS 2026](https://roo.beehiiv.com/p/modern-css-2026-course) ; [CSS-Tricks cross-document](https://css-tricks.com/cross-document-view-transitions-part-1/) |

### Inferences
- La frontière n'est plus « pseudo-élément = Baseline ou non » mais « pseudo-élément = standardisé ou propriétaire d'un composant natif ». `::picker()` et `::scroll-marker` suivent le sort du select personnalisable et du carrousel natif.
- Un framework qui cible le shadow DOM a besoin de `::part()` et `::slotted()` (Baseline), mais ne peut pas compter sur `::has-slotted` ni `::column`.

### Gaps
- Statut Baseline exact de `::details-content`, `::highlight()` et `::target-text` au 12 décembre 2026 (les sources MDN consultées sont partielles).
- Aucune source fiable trouvée sur un éventuel `::search-text` cross-browser.

## 3. Cascade et héritage

### Takeaway
La cascade moderne (origines, importance, couches, spécificité, `revert-layer`, `all`, `unset`) est Baseline. En 2026, deux ajouts comptent : `revert-rule` (Chrome 2026, CSS Cascade 6) et la proximité de scope (`@scope`) dans le tri de la cascade. `@layer` est Baseline depuis mars 2022 et `@scope` depuis mars 2026. Le shadow DOM reste le point le plus délicat : la cascade traverse les contextes d'arbre et `:host`/`::slotted()` ont leurs propres règles.

### Cited Findings

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| Origines UA / user / author | Ordre d'origine de la cascade | Baseline (CSS Cascade 4/5) | [MDN Cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascade) |
| `!important` | Inverse l'ordre des origines et des couches pour les déclarations importantes | Baseline | [MDN !important](https://developer.mozilla.org/en-US/docs/Web/CSS/important) |
| `@layer` (bloc, instruction, couches imbriquées, anonymes) | Couches de cascade | Baseline depuis mars 2022 | [Roo, Modern CSS 2026](https://roo.beehiiv.com/p/modern-css-2026-course) ; [MDN @layer](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) |
| Spécificité `(a,b,c)` | ids, classes/attributs/pseudo-classes, types/pseudo-éléments | Baseline | [MDN Specificity](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Specificity) |
| `:where()` | Spécificité nulle | Baseline | [MDN :where](https://developer.mozilla.org/en-US/docs/Web/CSS/:where) |
| `:is()`, `:not()`, `:has()` | Spécificité = celle de l'argument le plus spécifique | Baseline | [MDN Specificity](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Specificity) |
| `&` | Spécificité = plus grande spécificité de la liste parente (comme `:is()`) | Baseline depuis décembre 2023 | [MDN Nesting and specificity](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Nesting_and_specificity) |
| `inherit`, `initial`, `unset`, `revert`, `revert-layer` | Mots-clés d'héritage/retour | `revert`/`revert-layer` Baseline avec les couches (2022+) | [MDN revert-layer](https://developer.mozilla.org/en-US/docs/Web/CSS/revert-layer) |
| `all` | Réinitialise toutes les propriétés héritables/non héritables | Baseline | [MDN all](https://developer.mozilla.org/en-US/docs/Web/CSS/all) |
| `revert-rule` | Nouveau mot-clé de cascade : annule la règle courante au profit de la précédente | Expérimental : livré dans Chrome en 2026, CSS Cascade 6 **[2026]** | [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |
| `style` attribute | Styles attachés à l'élément, étape dédiée avant les couches | Baseline | [MDN Cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascade) |
| Proximité de `@scope` | Critère de tri après la spécificité (Cascade 6) | Supportée avec `@scope`, Baseline depuis mars 2026 | [Roo, Modern CSS 2026](https://roo.beehiiv.com/p/modern-css-2026-course) ; [MDN @scope](https://developer.mozilla.org/en-US/docs/Web/CSS/@scope) |
| Shadow DOM | Contextes de cascade séparés ; héritage via l'arbre aplati ; `:host`, `::slotted()` | Standardisé, comportements subtils selon origine/importance | [MDN Shadow DOM](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM) |

### Inferences
- Les couches + `@scope` + `revert-layer` donnent désormais à CSS l'essentiel de ce que les préprocesseurs et les architectures CSS-in-JS faisaient pour la gestion des conflits.
- `revert-rule` est encore mono-moteur en 2026 ; tout framework qui l'utilise doit prévoir un fallback.

### Gaps
- Sémantique exacte de `revert-rule` (portée, interaction avec `!important` et les couches) : le brouillon Cascade 6 évolue encore, la description de Chrome reste la source la plus fiable.
- Ordre précis des déclarations `!important` dans l'attribut `style` face aux couches importantes : à vérifier dans la spec Cascade 5/6.

## 4. Propriétés et valeurs personnalisées

### Takeaway
`var()`, `env()`, `attr()`, `@property` et les fonctions mathématiques de base sont largement Baseline. En 2026, le nouvel apport est `random()` (Chrome 156, Baseline annoncé en novembre 2026), `progress()` (Baseline septembre 2026), `sibling-count()`/`sibling-index()` (Baseline août 2026) et `if()` (Chrome 137, toujours non-Baseline). `@function` a livré dans Chrome/Edge 139, `@mixin` reste un brouillon derrière flag. `media-progress()`, `container-progress()`, `first-valid()`, `toggle()` et `calc-size()` restent expérimentaux ou au stade de proposition.

### Cited Findings

#### Propriétés personnalisées et fonctions de substitution

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| `--*`, `var()` | Propriétés personnalisées héritables et substitution avec fallback | Baseline | [MDN var()](https://developer.mozilla.org/en-US/docs/Web/CSS/var) |
| `env()` | Variables d'environnement UA (`safe-area-inset-*`, `keyboard-inset-*`, `viewport-segment-*`…) | Baseline ; `safe-area-max-inset-*` et `viewport-segment-*` ont un support très inégal | [MDN env()](https://developer.mozilla.org/docs/Web/CSS/env()) ; [CSS-Tricks env()](https://css-tricks.com/almanac/functions/e/env/) |
| `attr()` (chaîne, dans `content`) | Attribut HTML comme chaîne générée | Baseline depuis 2015 | [MDN attr()](https://developer.mozilla.org/en-US/docs/Web/CSS/attr) |
| `attr(<name> <type-or-unit>, <fallback>)` | `attr()` typé utilisable dans toute propriété | Expérimental : Chromium récent, non Baseline | [Chrome for Developers, advanced attr()](https://developer.chrome.com/blog/advanced-attr) ; [modern.css](https://modern-css.com/typed-attribute-values-without-javascript) |
| `@property` (`syntax`, `inherits`, `initial-value`) | Enregistrement de propriétés personnalisées typées | Baseline nouvellement disponible juillet 2024 | [Roo, Modern CSS 2026](https://roo.beehiiv.com/p/modern-css-2026-course) ; [MDN @property](https://developer.mozilla.org/en-US/docs/Web/CSS/@property) |

#### Fonctions mathématiques et de valeurs

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| `calc()`, `min()`, `max()`, `clamp()` | Calculs et bornes | Baseline | [MDN calc()](https://developer.mozilla.org/en-US/docs/Web/CSS/calc) |
| `round()`, `mod()`, `rem()` | Arrondi et restes | Baseline | [MDN round()](https://developer.mozilla.org/en-US/docs/Web/CSS/round) |
| `abs()`, `sign()` | Valeur absolue et signe | Baseline | [MDN abs()](https://developer.mozilla.org/en-US/docs/Web/CSS/abs) |
| `pow()`, `sqrt()`, `hypot()`, `log()`, `exp()` | Exponentielles et logarithmes | Baseline | [MDN pow()](https://developer.mozilla.org/en-US/docs/Web/CSS/pow) |
| `sin()`, `cos()`, `tan()`, `asin()`, `acos()`, `atan()`, `atan2()` | Trigonométrie | Baseline | [MDN sin()](https://developer.mozilla.org/en-US/docs/Web/CSS/sin) |
| `progress()` | Position d'une valeur entre début et fin | Baseline nouvellement disponible septembre 2026 **[2026]** | [MDN progress()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/progress) |
| `media-progress()`, `container-progress()` | Progression dans une plage de media query / de conteneur | Proposition CSS Values 5, non livrée ; discussions CSSWG ouvertes | [csswg-drafts #10802](https://github.com/w3c/csswg-drafts/issues/10802) |
| `random()`, `random-item()` | Valeur aléatoire dans une plage, avec pas et clé | `random()` : Chrome 156 (20 oct. 2026), Safari 26.2 ; Firefox stable non livré selon les sources de novembre 2026, mais MDN annonce Baseline novembre 2026 (sources contradictoires) **[2026]** ; `random-item()` non supporté | [MDN random()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/random) ; [swrice](https://swrice.com/css-random-function) |
| `sibling-count()`, `sibling-index()` | Nombre de frères/sœurs et index de l'élément | Baseline nouvellement disponible août 2026 (Chrome 138, Firefox 154, Safari 26.2) **[2026]** | [Roo, Modern CSS 2026](https://roo.beehiiv.com/p/modern-css-2026-course) ; [csslib](https://csslib.github.io/site/modern-css) |
| `if()` | Conditionnel en ligne (`media()`, `style()`, `supports()`, `else`) | Expérimental : Chrome 137, pas Firefox/Safari ; non Baseline **[2026]** | [MDN if()](https://developer.mozilla.org/en-US/docs/Web/CSS/if) ; [caniuse](http://www.caniuse.com/css-if) |
| `toggle()` | Valeur conditionnée par un toggle CSS | Proposition (CSS Toggles), prototypage Chromium | [CSS Toggles](https://tabatkins.github.io/css-toggle) |
| `anchor()`, `anchor-size()` | Position/dimension relative à une ancre | Baseline nouvellement disponible janvier 2026 (Firefox 147) ; certaines parties (`position-anchor`) ont suivi en 2026 **[2026]** | [Refonte Learning](https://www.refontelearning.com/blog/css-anchor-positioning-reaches-baseline) ; [printemps.tokyo](https://blog.printemps.tokyo/blog/css-2026-browser-native-features) |
| `calc-size()` | Calculs sur tailles intrinsèques (`auto`, `fit-content`…) | Limité : Chrome 129+, support partiel ailleurs, non Baseline **[2026]** | [MDN calc-size()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc-size) ; [Jawad Hassan](https://jawadhassan.dev/blog/css-anchor-positioning-calc-size-baseline) |
| `first-valid()` | Première valeur valide d'une liste | Proposition CSS Values 5, non livrée | [A. Montoro](https://alvaromontoro.com/blog/68062/new-values-and-functions-in-CSS) |

#### Fonctions de couleur

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| `rgb()`, `hsl()`, `hwb()`, `hex` | Couleurs de base | Baseline | [MDN color](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value) |
| `lab()`, `lch()`, `oklab()`, `oklch()`, `color()` | Espaces colorimétriques modernes | Baseline (2023–2024) | [MDN color_value](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value) |
| `color-mix()` | Mélange de couleurs | Baseline | [MDN color-mix()](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix) |
| `light-dark()` | Couleur selon `color-scheme` | Baseline mai 2024 | [Roo, Modern CSS 2026](https://roo.beehiiv.com/p/modern-css-2026-course) |
| Relative color syntax (`rgb(from …)`, `oklch(from …)`) | Dériver une couleur d'une autre | Baseline nouvellement disponible septembre 2024 | [Roo, Modern CSS 2026](https://roo.beehiiv.com/p/modern-css-2026-course) |
| `contrast-color()` | Couleur contrastante automatique | Baseline nouvellement disponible avril 2026 **[2026]** | [printemps.tokyo](https://blog.printemps.tokyo/blog/css-2026-browser-native-features) |
| `alpha()` | Extraction/modification du canal alpha | Nouveau dans Chrome 2026 **[2026]** | [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |

### Inferences
- La famille « valeurs » est celle où l'écart entre spec et navigateurs est le plus grand : beaucoup de fonctions CSS Values 5 existent dans les drafts sans implémentation, tandis que les fonctions mathématiques classiques sont sûres.
- `if()` est la fonction la plus attendue de 2026 (State of CSS), mais son absence hors Chromium en fait un piège pour un framework cross-browser.
- `random()` illustre le risque des statuts annoncés : Chrome et Safari l'ont livré, Firefox a suivi (ou non) selon les sources ; il faut revérifier au 12 décembre 2026.

### Gaps
- Statut exact de `random()` dans Firefox stable au 12 décembre 2026 (MDN dit Baseline novembre 2026, swrice dit non).
- Support de `media-progress()`/`container-progress()` : aucune implémentation connue, mais le draft évolue.
- `attr()` typé : support exact de Firefox/Safari en 2026 non vérifié.
- `env(viewport-segment-*)` : CSS-Tricks indique « aucun support » tandis que MDN documente des variables pour foldables ; contradiction non résolue.

## 5. Nesting

### Takeaway
Le nesting natif est Baseline depuis décembre 2023 (Chrome 120, Safari 17.2, Firefox 117). En 2026, la question n'est plus « est-ce supporté » mais « comment gérer les déclarations imbriquées, la spécificité de `&` et l'interaction avec `@scope`/`@layer` ». `@nest` est un ancien proposal abandonné au profit de `&`.

### Cited Findings

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| Nesting de règles | Règle de style imbriquée sans `&` (descendant implicite) | Baseline depuis décembre 2023 | [MDN Using CSS nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Using) ; [Roo](https://roo.beehiiv.com/p/modern-css-2026-course) |
| `&` | Référence explicite au parent, y compris en position non initiale | Baseline depuis décembre 2023 | [MDN Nesting selector](https://developer.mozilla.org/docs/Web/CSS/Nesting_selector) |
| Déclarations imbriquées (`CSSNestedDeclarations`) | Déclarations après une règle imbriquée restent attachées au parent | Support interopérable après Chrome 130 / Safari 17.4 / Firefox 132 ; Baseline ensuite | [web.dev CSSNestedDeclarations](https://web.dev/blog/css-nesting-cssnesteddeclarations) |
| At-rules imbriquées (`@media`, `@supports`, `@layer`, `@scope`) | At-rules conditionnelles à l'intérieur d'une règle de style | Standardisé avec le nesting | [MDN Using CSS nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Using) |
| Spécificité de `&` | Égale à la plus grande spécificité de la liste parente | Standardisé | [MDN Nesting and specificity](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Nesting_and_specificity) |
| `@nest` | Ancienne syntaxe de nesting | Obsolète/abandonnée | [MDN Using CSS nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Using) |

### Inferences
- Le nesting natif remplace désormais une grande partie de l'usage de Sass pour l'imbrication, mais pas les mixins/fonctions (`@mixin`/`@function`).
- La spécificité de `&` étant équivalente à `:is()`, les frameworks qui génèrent du CSS imbriqué doivent surveiller les explosions de spécificité dans les listes de sélecteurs.

### Gaps
- Date Baseline exacte des déclarations imbriquées (probablement 2025) : non confirmée par une source primaire dans cette recherche.

## 6. At-rules

### Takeaway
Les at-rules historiques (`@media`, `@supports`, `@import`, `@namespace`, `@charset`, `@page`, `@font-face`, `@counter-style`) sont stables. Les at-rules modernes se répartissent en trois groupes au 12 décembre 2026 : Baseline (`@layer` 2022, `@property` 2024, `@starting-style` 2024, `@scope` mars 2026, `@view-transition`/`@position-try` selon périmètre), expérimental (`@function` Chrome 139, `@custom-media` derrière flag Firefox) et proposition (`@mixin`/`@apply`, `@when`/`@else`, `@custom-selector`, `@document` obsolète).

### Cited Findings

#### At-rules de base

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| `@charset` | Encodage de la feuille ; doit être la première règle | Standardisé (CSS Syntax), usage obsolète en pratique (UTF-8 par défaut) | [MDN @charset](https://developer.mozilla.org/en-US/docs/Web/CSS/@charset) |
| `@import` (`layer()`, `layer(name)`, `supports()`, media) | Import de feuilles avec couche, supports et media | Baseline | [MDN @import](https://developer.mozilla.org/en-US/docs/Web/CSS/@import) |
| `@namespace` | Namespace par défaut/préfixé pour les sélecteurs | Baseline, usage marginal | [MDN @namespace](https://developer.mozilla.org/en-US/docs/Web/CSS/@namespace) |
| `@media` | Media queries : types, features, plages, `and`/`or`/`not`/`only` | Baseline ; syntaxe de plage supportée depuis 2023 | [MDN @media](https://developer.mozilla.org/en-US/docs/Web/CSS/@media) |
| `@supports` (`(prop: value)`, `selector()`, `font-tech()`, `font-format()`, `at-rule()`, `named-feature()`, `not`/`and`/`or`) | Détection de fonctionnalités | `selector()` Baseline depuis Chrome 83/Firefox 69/Safari 14.1 ; `at-rule()` et `named-feature()` livrés dans Chrome en 2026 **[2026]** | [Can I use @supports selector()](https://trade-assistance.com/blog/native-css-carousels-scroll-marker-scroll-button) ; [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |
| `@page` (+ boîtes de marge) | Page imprimée, marges, en-têtes/pieds | `@page` Baseline ; boîtes de marge supportées par Chrome et Firefox avec variations | [Chrome for Developers, print margins](https://developer.chrome.com/blog/print-margins) ; [MDN @page](https://developer.mozilla.org/en-US/docs/Web/CSS/@page) |
| `@font-face` | Police web et descripteurs (`src`, `unicode-range`, `font-display`, `size-adjust`…) | Baseline | [MDN @font-face](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face) |
| `@counter-style` | Styles de compteurs personnalisés | Baseline largement disponible | [MDN @counter-style](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style) |
| `@color-profile` | Profil ICC pour `color()` | Support variable, non Baseline | [MDN @color-profile](https://developer.mozilla.org/en-US/docs/Web/CSS/@color-profile) |

#### At-rules modernes

| Nom exact | Description | Maturité | Source |
|---|---|---|---|
| `@layer` | Couches de cascade | Baseline depuis mars 2022 | [Roo](https://roo.beehiiv.com/p/modern-css-2026-course) |
| `@container` (`size`, `style()`, `scroll-state()`) | Requêtes de conteneur | `size` Baseline depuis février 2023 ; `scroll-state()` expérimental Chromium, non Baseline | [MDN @container](https://developer.mozilla.org/en-US/docs/Web/CSS/@container) ; [Alexander Burgos](https://alexanderburgos.netlify.app/blog/css-scroll-state-queries-sticky-snapped-no-javascript) ; [caniuse scroll-state](https://caniuse.com/css-container-queries-scroll-state) |
| `@scope` | Portée de style avec racine et limite | Baseline nouvellement disponible mars 2026 **[2026]** | [Roo](https://roo.beehiiv.com/p/modern-css-2026-course) ; [printemps.tokyo](https://blog.printemps.tokyo/blog/css-2026-browser-native-features) |
| `@starting-style` | Styles initiaux pour les transitions d'entrée | Baseline nouvellement disponible août 2024 | [Roo](https://roo.beehiiv.com/p/modern-css-2026-course) |
| `@property` | Enregistrement de propriétés personnalisées | Baseline nouvellement disponible juillet 2024 | [Roo](https://roo.beehiiv.com/p/modern-css-2026-course) |
| `@view-transition` (`navigation`, `types`) | Opt-in aux transitions cross-document | Livré ; cross-document supporté par Chromium et Safari en 2026, Firefox partiel | [MDN @view-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/@view-transition) ; [CSS-Tricks](https://css-tricks.com/cross-document-view-transitions-part-1/) |
| `@position-try` | Positions de repli pour anchor positioning | Baseline avec anchor positioning début 2026 ; `@position-try` flip nécessite Safari 18.4+ | [Nexgismo](https://www.nexgismo.com/blog/css-anchor-positioning-replace-javascript-tooltip-library-2026) |
| `@function` | Fonctions CSS personnalisées (`--name()`) | Expérimental : Chrome/Edge 139, pas Firefox/Safari ; non Baseline **[2026]** | [cssdna](https://cssdna.com/blog/modern-css-2026) ; [MDN @function](https://developer.mozilla.org/en-US/docs/Web/CSS/@function) |
| `@mixin` + `@apply` | Mixins CSS natifs | Proposition (CSS Functions and Mixins) ; Chrome Canary derrière flag `CSSMixins`, aucun navigateur stable **[2026]** | [cssdna](https://cssdna.com/blog/modern-css-2026) ; [maximov.by](https://maximov.by/css-mixins-chromium.html) |
| `@custom-media` | Alias de media queries | Support très faible : Firefox derrière `layout.css.custom-media.enabled`, autres moteurs non | [MDN @custom-media](https://developer.mozilla.org/docs/Web/CSS/Reference/At-rules/@custom-media) ; [caniuse](https://caniuse.com/mdn-css_at-rules_custom-media) |
| `@custom-selector` | Alias de sélecteurs | Proposition non implémentée (draft CSS Extensions) | [CSS Extensions](https://drafts.csswg.org/css-extensions-1/) |
| `@when` / `@else` | Chaînes conditionnelles | Proposition adoptée dans CSS Conditional Rules 5, non livrée | [CSS Conditional 5](https://drafts.csswg.org/css-conditional-5) ; [CSS when/else](https://tabatkins.github.io/specs/css-when-else) |
| `@document` | Ciblage par URL (Firefox historique) | Obsolète, retiré ; ne pas utiliser | [MDN @document](https://developer.mozilla.org/en-US/docs/Web/CSS/@document) |

#### Media features et types (inventaire)

| Famille | Noms exacts | Maturité | Source |
|---|---|---|---|
| Dimension | `width`, `height`, `min-width`, `max-width`, `aspect-ratio`, `orientation` | Baseline | [MDN @media](https://developer.mozilla.org/en-US/docs/Web/CSS/@media) |
| Résolution/écran | `resolution`, `display-mode`, `dynamic-range`, `video-dynamic-range`, `color-gamut`, `monochrome`, `color`, `color-index` | Baseline pour l'essentiel, support variable pour les plus récentes | [MDN @media](https://developer.mozilla.org/en-US/docs/Web/CSS/@media) |
| Interaction | `hover`, `any-hover`, `pointer`, `any-pointer`, `scripting` | Baseline | [MDN @media](https://developer.mozilla.org/en-US/docs/Web/CSS/@media) |
| Préférences | `prefers-color-scheme`, `prefers-contrast`, `prefers-reduced-motion`, `prefers-reduced-transparency`, `prefers-reduced-data`, `prefers-reduced-*` | Baseline pour color-scheme/reduced-motion ; support variable pour les autres | [MDN @media](https://developer.mozilla.org/en-US/docs/Web/CSS/@media) |
| Environnement | `forced-colors`, `inverted-colors`, `environment-blending`, `device-posture`, `shape`, `horizontal-viewport-segments`, `vertical-viewport-segments`, `nav-controls`, `overflow-block`, `overflow-inline`, `update`, `grid` | Mélange de Baseline et de support limité | [MDN @media](https://developer.mozilla.org/en-US/docs/Web/CSS/@media) |
| Types de média | `all`, `screen`, `print` ; `speech` ; types historiques dépréciés (`tty`, `tv`, `projection`, `handheld`, `braille`, `embossed`, `aural`) | `all`/`screen`/`print` Baseline ; historiques obsolètes | [MDN @media](https://developer.mozilla.org/en-US/docs/Web/CSS/@media) |

### Inferences
- Le paysage des at-rules est désormais dominé par les at-rules « composables » (`@layer`, `@scope`, `@container`, `@starting-style`, `@property`) qui remplacent des hacks JS/préprocesseurs, alors que les at-rules « méta » (`@mixin`, `@when`, `@custom-media`) restent en retard.
- `@function` livré seulement dans Chromium en 2026 reproduit le schéma de `if()` : une capacité puissante mais non portable à court terme.
- `@scope` Baseline en mars 2026 est le changement le plus structurant pour l'architecture CSS des frameworks.

### Gaps
- Support exact de `@container style()` et `@container scroll-state()` par navigateur au 12 décembre 2026.
- Statut de `@color-profile` et des boîtes de marge `@page` selon les moteurs.
- `@custom-media` : aucune source ne confirme une implémentation stable hors flag Firefox.
- `@custom-selector` : statut formel (retiré ou dormant) non confirmé par une résolution CSSWG récente.

## 7. Paysage expérimental et propositions au 12 décembre 2026

### Takeaway
Au 12 décembre 2026, la frontière n'est plus « standard vs non standard » mais « Baseline vs expérimental mono-moteur vs proposition CSSWG ». Les propositions vivantes visibles dans CSSWG/GitHub concernent surtout les fonctions et mixins (`@mixin`, `@function`, `toggle()`, `first-valid()`, `media-progress()`, `container-progress()`), les conditions (`@when`/`@else`, `if()`), et les sélecteurs temporels ou propriétaires (`:current`, `:past`, `:future`, `:blank`, `:state()`). Les standards positions WebKit/Mozilla n'ont pas pu être consultées directement dans cette recherche.

### Cited Findings

#### Expérimental (livré dans au moins un moteur, non Baseline)

| Fonctionnalité exacte | Statut au 12 déc. 2026 | Source |
|---|---|---|
| `if()` | Chrome/Edge 137+, Firefox en cours, Safari 2026-2027 ; non Baseline | [MDN if()](https://developer.mozilla.org/en-US/docs/Web/CSS/if) ; [caniuse](http://www.caniuse.com/css-if) |
| `@function` | Chrome/Edge 139 ; Firefox/Safari non | [cssdna](https://cssdna.com/blog/modern-css-2026) |
| `calc-size()` | Chrome 129+, support partiel ; non Baseline | [MDN calc-size()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc-size) |
| `@container scroll-state()` (`stuck`, `scrollable`, `scrolled`, `snapped`) | Chromium uniquement ; non Baseline ; `scrolled` ajouté dans Chrome 144 **[2026]** | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_conditional_rules/Container_scroll-state_queries) ; [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |
| `::scroll-marker`, `::scroll-marker-group`, `::scroll-button()` | Chrome/Edge 135+ ; pas Firefox/Safari | [Trade Assistance](https://trade-assistance.com/blog/native-css-carousels-scroll-marker-scroll-button) |
| `::picker()`, `::picker-icon`, `::checkmark`, `appearance: base-select` | Chrome/Edge 135+, Safari 27 ; pas Firefox | [UI Archives](https://uiarchives.com/blog/customizable-select-base-select-guide) |
| `attr()` typé | Chromium ; non Baseline | [Chrome for Developers](https://developer.chrome.com/blog/advanced-attr) |
| `@custom-media` | Firefox derrière flag ; autres non | [caniuse](https://caniuse.com/mdn-css_at-rules_custom-media) |
| `:has-slotted()` | Firefox 136 seulement | [css.dev](https://css.dev/selectors/has-slotted) |
| `:state()` | Support variable, statut Baseline annoncé par une source secondaire | [caniuse](https://caniuse.com/mdn-css_selectors_state) |
| `::search-text`, `::column` | Implémentations Chromium récentes, support variable | [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |
| Cross-document view transitions (`@view-transition`) | Chromium + Safari ; Firefox partiel | [CSS-Tricks](https://css-tricks.com/cross-document-view-transitions-part-1/) |
| `revert-rule` | Chrome 2026 ; CSS Cascade 6 | [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |
| `:navigation-source` | Chrome 156 ; CSS Navigation 1 | [CSS Wrapped 2026](https://chrome.dev/css-wrapped-2026/) |
| `random()` | Chrome 156, Safari 26.2 ; statut Firefox/Baseline contradictoire | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/random) ; [swrice](https://swrice.com/css-random-function) |

#### Proposition-only (draft CSSWG/WICG, aucune implémentation stable)

| Fonctionnalité exacte | Statut | Source |
|---|---|---|
| `@mixin`, `@apply` | CSS Functions and Mixins ; Chrome Canary derrière flag `CSSMixins` | [cssdna](https://cssdna.com/blog/modern-css-2026) ; [maximov.by](https://maximov.by/css-mixins-chromium.html) |
| `toggle()`, `:toggle()`, CSS Toggles | Draft non officiel, prototypage Chromium | [CSS Toggles](https://tabatkins.github.io/css-toggle) |
| `@when`, `@else` | CSS Conditional Rules 5, non livré | [CSS Conditional 5](https://drafts.csswg.org/css-conditional-5) |
| `@custom-selector` | CSS Extensions, non implémenté | [CSS Extensions](https://drafts.csswg.org/css-extensions-1/) |
| `media-progress()`, `container-progress()` | CSS Values 5, non livré | [csswg-drafts #10802](https://github.com/w3c/csswg-drafts/issues/10802) |
| `first-valid()` | CSS Values 5, non livré | [A. Montoro](https://alvaromontoro.com/blog/68062/new-values-and-functions-in-CSS) |
| `random-item()` | CSS Values 5, aucun support | [DEV Community](https://dev.to/alvaromontoro/native-random-values-in-css-a7e) |
| `:blank` | Selectors 4/5, aucun support navigateur fiable | [Selectors Level 5](https://drafts.csswg.org/selectors-5) |
| `:target-within`, `:local-link` | Selectors 4/5, non implémentés | [MDN CSS_selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors) |
| `:current`, `:past`, `:future` | Selectors 4/5, support CSS non fiable | [Selectors Level 5](https://w3.org/TR/selectors-5) |
| `::spelling-error`, `::grammar-error` | Pseudo-elements 4, support très limité | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error) |
| Class prefix selector | Selectors Level 5, adopté août 2026 | [ovfile](https://ovfile.com/css-selectors-level-5-spec-formally-adopts-the-class-prefix-selector-proposal) |

#### Obsolète / déprécié

| Fonctionnalité exacte | Statut | Source |
|---|---|---|
| `@document` | Obsolète, retiré | [MDN @document](https://developer.mozilla.org/en-US/docs/Web/CSS/@document) |
| `@nest` | Ancienne syntaxe de nesting, abandonnée | [MDN Using CSS nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Using) |
| Media types `tty`, `tv`, `projection`, `handheld`, `braille`, `embossed`, `aural` | Dépréciés | [MDN @media](https://developer.mozilla.org/en-US/docs/Web/CSS/@media) |
| `@charset` | Toujours spécifié mais inutile en pratique (UTF-8 par défaut) | [MDN @charset](https://developer.mozilla.org/en-US/docs/Web/CSS/@charset) |
| Préfixes `:-webkit-autofill`, `:-moz-*` | Legacy, remplacés par les formes standard | [MDN :autofill](https://developer.mozilla.org/en-US/docs/Web/CSS/:autofill) |

### Inferences
- Le rythme d'innovation s'est déplacé vers Chromium en 2026 : `if()`, `@function`, `random()`, `scroll-state()`, carrousels et select personnalisable y sont livrés avant les autres moteurs. Un framework cross-browser doit traiter ces fonctions comme des enhancements, pas comme des prérequis.
- À l'inverse, `@scope`, `anchor positioning`, `sibling-index()` et `progress()` ont atteint Baseline en 2026 : ce sont les candidats les plus sûrs pour une adoption immédiate.
- Les propositions « values » (`media-progress()`, `container-progress()`, `first-valid()`, `random-item()`) sont nombreuses mais sans implémentation : elles ne doivent pas peser dans une analyse d'écarts comme des fonctionnalités attendues.

### Gaps
- Les standards positions WebKit et Mozilla n'ont pas été consultés directement (budget de recherche) ; les statuts « pas Firefox/Safari » proviennent de sources secondaires datées.
- Aucun inventaire exhaustif des issues CSSWG ouvertes au 12 décembre 2026 n'a été réalisé ; seules les plus citées par les sources sont listées.
- Le statut de `random()` dans Firefox et celui de `:state()`/`:closed` restent contradictoires selon les sources.
