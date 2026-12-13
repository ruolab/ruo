# Paysage CSS : animations, transitions, timelines, view transitions et motion au 12 décembre 2026

Note de méthode : recherche web effectuée le 12 décembre 2026, à partir de MDN, caniuse, Chrome for Developers, web.dev, drafts.csswg.org, GitHub w3c/csswg-drafts, WebKit et W3C. Les statuts ci-dessous sont ceux observés à cette date ; ils peuvent changer après. Les fonctionnalités dont le statut a évolué après ma connaissance d'entraînement sont signalées « statut 2026 vérifié ».

Légende des statuts utilisés :
- **Baseline** : standardisé et implémenté dans les moteurs actuels. Je précise *Newly available* ou *Widely available* quand la source le donne.
- **Expérimental** : implémenté derrière un flag, un origin trial, ou seulement dans un moteur ; pas Baseline.
- **Proposition** : spécification CSSWG/WICG en cours, sans implémentation stable connue.
- **Obsolète** : retiré de la spécification ou remplacé.

## 1. Transitions CSS

### Takeaway
Le socle `transition` est Baseline. Les ajouts structurants sont `transition-behavior: allow-discrete` et `@starting-style` (Baseline depuis août 2024, Firefox 129), qui rendent animables les propriétés discrètes comme `display`. En revanche, la transition de `overlay` pour le top layer reste expérimentale et limitée à Chromium. `spring()` n'est toujours qu'une proposition.

### Cited Findings
- Le shorthand `transition` et ses longhands `transition-property`, `transition-duration`, `transition-timing-function`, `transition-delay` et `transition-behavior` sont documentés comme le socle des transitions CSS ; les valeurs multiples par propriété se font par listes séparées par des virgules — [MDN `transition`](https://developer.mozilla.org/en-US/docs/Web/CSS/transition).
- `transition-behavior` accepte `normal | allow-discrete`. `allow-discrete` permet de transitionner une propriété discrète ; la valeur bascule à 50 % de la transition (et non à 0 %) pour les propriétés discrètes — [MDN `transition-behavior`](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-behavior).
- `@starting-style` fournit l'état « avant premier rendu » d'un élément qui entre dans le DOM ou passe de `display: none` à affiché ; il peut être utilisé comme règle autonome ou imbriquée dans un sélecteur — [MDN `@starting-style`](https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style).
- `@starting-style` et `transition-behavior: allow-discrete` sont devenus Baseline Newly available avec Firefox 129, le 6 août 2024 (Chrome 117, Safari 17.5 pour les deux fonctionnalités) ; le billet web.dev décrit aussi le cas du passage au top layer avec `dialog`/`popover` — [web.dev, « Now in Baseline: animating entry effects »](https://web.dev/blog/baseline-entry-animations).
- La propriété `overlay` (`auto | none`) ne peut pas être fixée par l'auteur : elle sert uniquement dans la liste de `transition-property`, avec `allow-discrete`, pour maintenir un élément du top layer pendant son animation de sortie. MDN la classe « Limited availability / Experimental » — [MDN `overlay`](https://developer.mozilla.org/en-US/docs/Web/CSS/overlay).
- `overlay` est implémenté depuis Chrome 117 et Edge 117, mais n'est pas supporté par Firefox ni Safari : Mozilla standards-position #777 et bug 1841456 ; WebKit standards-position #169 — [web-platform-dx, feature `overlay`](https://web-platform-dx.github.io/web-features-explorer/features/overlay).
- Les fonctions de timing standard sont `<easing-function>` : mots-clés `linear`, `ease`, `ease-in`, `ease-out`, `ease-in-out`, `step-start`, `step-end`, `cubic-bezier()`, `steps()` et `linear()`. `steps()` accepte `jump-start`, `jump-end`, `jump-none` et `jump-both` — [MDN `<easing-function>`](https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function).
- `linear()` accepte une liste de stops avec pourcentages optionnels (`linear(0, 0.25 75%, 1)`), ce qui permet d'approximer ressort, rebond ou élasticité ; il est Baseline Widely available, supporté depuis Chrome/Edge 113, Firefox 112 et Safari 17.2 (décembre 2023) — [Chrome for Developers, `linear()`](https://developer.chrome.com/docs/css-ui/css-linear-easing-function) ; [MDN `linear()`](https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function/linear).
- `spring()` n'est pas une fonction de timing CSS standardisée : c'est une proposition de 2016 discutée dans le CSSWG (issue #280), avec une implémentation historique en Safari Technology Preview mais hors Safari stable à l'époque de l'issue. La page MDN `<easing-function>` consultée en 2026 ne liste toujours pas `spring()` parmi les fonctions exposées ; le besoin se contourne avec `linear()` échantillonné — [CSSWG issue #280, `[css-timing] spring() timing function`](https://github.com/w3c/csswg-drafts/issues/280) ; [MDN `<easing-function>`](https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function).
- `interpolate-size: allow-keywords` (avec `calc-size()`) permet de transitionner entre une taille numérique et un mot-clé intrinsèque comme `auto`, `min-content` ou `fit-content`. C'est expérimental : Chrome/Edge 129+, Safari Technology Preview seulement, Firefox non supporté (bug 1945962) ; MDN le classe « Limited availability » et Experimental — [MDN `interpolate-size`](https://developer.mozilla.org/en-US/docs/Web/CSS/interpolate-size).
- Les événements de transition sont `transitionrun`, `transitionstart`, `transitionend` et `transitioncancel` (DOM `TransitionEvent`), avec les propriétés `propertyName`, `elapsedTime` et `pseudoElement` — [MDN `TransitionEvent`](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent).

### Inferences
- Un framework qui cible le web moderne peut traiter `allow-discrete` + `@starting-style` comme du socle fiable, mais doit isoler les transitions de `overlay` derrière une détection de support (`@supports` sur `overlay` ou `transition-behavior`), car Firefox et Safari ne l'implémentent pas.
- `spring()` n'étant pas exposé, toute API de type « spring » doit soit être émulée avec `linear()` échantillonné, soit rester côté JavaScript (WAAPI).

### Gaps
- Aucune source consultée ne montre `spring()` livré dans Safari, Chrome ou Firefox stable au 12 décembre 2026 ; la date d'éventuelle livraison reste inconnue.
- Les versions exactes de Safari pour `@starting-style`/`allow-discrete` ne sont pas confirmées par une source primaire consultée (web.dev donne Firefox 129 et Chrome 117 comme repères).

## 2. Animations CSS

### Takeaway
L'ensemble des longhands `animation-*`, y compris `animation-timeline` et `animation-range`, est désormais Baseline 2026. `animation-composition` est Baseline Widely available. La nouvelle frontière déclarative est `animation-trigger` (Animation Triggers Level 1), publié en First Public Working Draft le 20 octobre 2026 et sans implémentation stable connue.

### Cited Findings
- Le shorthand `animation` et ses longhands sont `animation-name`, `animation-duration`, `animation-timing-function`, `animation-delay`, `animation-iteration-count`, `animation-direction`, `animation-fill-mode`, `animation-play-state`, `animation-composition`, `animation-timeline`, `animation-range-start`, `animation-range-end` (et le shorthand `animation-range`). Les listes séparées par des virgules permettent plusieurs animations sur un même élément — [MDN `animation`](https://developer.mozilla.org/en-US/docs/Web/CSS/animation).
- `@keyframes` accepte les sélecteurs `from`, `to` et des pourcentages (ainsi que des listes comme `0%, 50%`), avec `from`/`to` implicites si absents. Une `animation-timing-function` (et une composition) peuvent être déclarées dans un keyframe pour surcharger l'easing de cette étape — [MDN `@keyframes`](https://developer.mozilla.org/en-US/docs/Web/CSS/@keyframes).
- `animation-composition` accepte `replace`, `add` et `accumulate` ; elle contrôle la façon dont plusieurs animations affectant la même propriété se combinent. Support : Chrome/Edge 112, Firefox 115, Safari 16 ; MDN la classe Baseline Widely available, et web-platform-dx date la bascule « Widely Available » au 4 janvier 2026 — [MDN `animation-composition`](https://developer.mozilla.org/en-US/docs/Web/CSS/animation-composition) ; [web-platform-dx](https://web-platform-dx.github.io/web-features-explorer/features/animation-composition).
- Les événements d'animation sont `animationstart`, `animationend`, `animationiteration` et `animationcancel` (DOM `AnimationEvent`), avec `animationName`, `elapsedTime` et `pseudoElement` — [MDN `AnimationEvent`](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent).
- L'intégration Web Animations API expose les animations CSS comme objets `Animation` : `Element.animate()`, `Document.getAnimations()`, `Animation.play()/pause()/cancel()`, `KeyframeEffect` avec l'option `composite` (`replace | add | accumulate`), et les interfaces `ScrollTimeline`/`ViewTimeline` pour les timelines CSS — [MDN Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API).
- `animation-trigger` est défini dans Animation Triggers Level 1 : il relie une animation à un trigger nommé (`timeline-trigger` ou `event-trigger`) et à une action (`play`, `pause`, `play-forwards`, `play-backwards`, `play-once`, `reset`…). Le module définit aussi `trigger-scope` et l'interface `AnimationTrigger` côté API. Statut : First Public Working Draft du 20 octobre 2026, aucun support navigateur stable documenté — [W3C, « First Public Working Draft: Animation Triggers »](https://w3.org/news/2026/first-public-working-draft-animation-triggers) ; [drafts.csswg.org Animation Triggers Level 1](https://drafts.csswg.org/animation-triggers-1).
- Le design d'`animation-trigger` a été discuté et révisé dans le CSSWG en 2025-2026, notamment l'articulation triggers/timelines et la syntaxe ; l'issue #13010 documente la revue de `animation-trigger`, `timeline-trigger` et `event-trigger` — [CSSWG issue #13010](https://github.com/w3c/csswg-drafts/issues/13010).

### Inferences
- Un moteur d'animation déclaratif peut s'appuyer sur `animation-*` + `animation-composition` sans réserve. `animation-trigger` est à surveiller mais ne peut pas être une dépendance de production en 2026.
- L'intégration WAAPI signifie qu'un modèle d'animation interne doit rester compatible avec `getAnimations()` et les objets `Animation` du navigateur, pas seulement avec `@keyframes`.

### Gaps
- Aucune source consultée ne donne une implémentation navigateur de `animation-trigger` (même expérimentale) au 12 décembre 2026 ; seul le draft CSSWG est disponible.
- Le détail du support par navigateur des `animation-timing-function` par keyframe et de la composition par keyframe n'a pas été vérifié au-delà de la documentation MDN.

## 3. Animations pilotées par le défilement (scroll-driven animations)

### Takeaway
La famille complète est Baseline Newly available depuis Firefox 159 (27 octobre 2026) : Chrome/Edge 115, Safari 26, Firefox 159. Elle couvre `animation-timeline`, `animation-range`, `scroll-timeline-*`, `view-timeline-*` et `timeline-scope`. L'ancienne at-rule `@scroll-timeline` est obsolète et ne fonctionne dans aucun navigateur. `timeline-scope: all` reste moins supporté.

### Cited Findings
- `animation-timeline` accepte `auto`, `none`, `scroll()`, `view()` et un `<dashed-ident>` référençant une timeline nommée. La durée de l'animation est ignorée sur une timeline de défilement ; `animation-fill-mode` gère l'avant/après de la plage — [MDN `animation-timeline`](https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timeline).
- `scroll()` accepte une source (`nearest`, `root`, `self`) et un axe (`block`, `inline`, `x`, `y`) ; `view()` accepte un axe et un inset. Les deux créent des timelines anonymes rattachées à l'élément ou à son conteneur de défilement — [MDN, guide Scroll-driven animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations).
- `animation-range` (shorthand de `animation-range-start` et `animation-range-end`) accepte `normal`, des longueurs/pourcentages et les noms de plages `cover`, `contain`, `entry`, `exit`, ainsi que `entry-crossing` et `exit-crossing` pour les variantes de croisement. Statut MDN : Baseline 2026 Newly available — [MDN `animation-range`](https://developer.mozilla.org/en-US/docs/Web/CSS/animation-range) ; [WebKit, cheatsheet des animation-ranges](https://webkit.org/blog/17184/so-many-ranges-so-little-time-a-cheatsheet-of-animation-ranges-for-your-next-scroll-driven-animation).
- `scroll-timeline` est le shorthand de `scroll-timeline-name` et `scroll-timeline-axis` ; `view-timeline` celui de `view-timeline-name`, `view-timeline-axis` et `view-timeline-inset`. `view-timeline-inset` ajuste la zone de visibilité prise en compte (positif = rentre les bords, négatif = les étend ; `auto` suit `scroll-padding`) — [MDN `view-timeline-inset`](https://developer.mozilla.org/en-US/docs/Web/CSS/view-timeline-inset) ; [css.dev `view-timeline`](https://css.dev/properties/view-timeline).
- `timeline-scope` élargit la portée d'une timeline nommée à un ancêtre commun ; valeurs `none`, `all` ou une liste de `<dashed-ident>`. MDN : Baseline 2026 Newly available (Chrome 116, Firefox 159, Safari 26) ; `timeline-scope: all` n'est pas au même niveau (Chrome derrière flag en 146 selon BCD, Firefox 159 et Safari 26 l'ayant) — [MDN `timeline-scope`](https://developer.mozilla.org/en-US/docs/Web/CSS/timeline-scope) ; [MDN browser-compat-data timeline-scope](https://github.com/mdn/browser-compat-data/blob/main/css/properties/timeline-scope.json).
- Firefox 159, publié le 27 octobre 2026, active les scroll-driven animations par défaut ; avec Chrome 115 (juillet 2023) et Safari 26 (septembre 2025), cela rend la famille Baseline Newly available. Le sujet était aussi une priorité Interop 2026 — [InfoQ, « Firefox 159 Enables CSS Scroll-Driven Animations »](https://www.infoq.com/news/2026/12/firefox-159-scroll-animations) ; [web.dev, roundup octobre 2026 cité par un billet de synthèse](https://souravsharma.in/blog/scroll-driven-animations-baseline).
- `@scroll-timeline` a été retirée de la spécification et remplacée par les propriétés `scroll-timeline-*`/`view-timeline-*` et `animation-timeline` ; Chromium l'a supprimée en 2022 et elle n'a jamais été livrée comme API stable utilisable. Statut : obsolète — [Chromium issue 40222636](https://issues.chromium.org/issues/40222636) ; [WebKit bug 222295, commentaire 4](https://bugs.webkit.org/show_bug.cgi?id=222295).
- Les interfaces JavaScript `ScrollTimeline` et `ViewTimeline` exposent ces timelines à la Web Animations API, ce qui permet de les passer à `Element.animate()` via l'option `timeline` — [MDN Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API).

### Inferences
- Le socle scroll-driven peut être considéré comme Baseline en décembre 2026, mais un framework doit prévoir un fallback pour les navigateurs antérieurs (Chrome < 115, Safari < 26, Firefox < 159) et pour `timeline-scope: all`.
- `@scroll-timeline` ne doit apparaître que comme entrée « obsolète » dans une matrice de compatibilité, jamais comme cible d'implémentation.

### Gaps
- Je n'ai pas trouvé de source confirmant une at-rule `@view-timeline` : le mécanisme de view timeline passe par `view()` ou `view-timeline-*`. Si elle a existé, elle est absente des sources consultées.
- Le support exact de `entry-crossing`/`exit-crossing` par moteur n'a pas été vérifié individuellement au-delà de la documentation WebKit/MDN.
- Deux sources se contredisent sur `timeline-scope: all` (MDN/BCD le donne partiellement derrière flag Chrome 146, css-tricks affirme un support Safari/marginal) ; je retiens le BCD comme plus fiable.

## 4. Motion path CSS (`offset-*`)

### Takeaway
Motion Path Level 1 est livré et Baseline Widely available : le shorthand `offset` et les longhands `offset-path`, `offset-distance`, `offset-rotate`, `offset-anchor`, `offset-position`. Les valeurs nouvelles de `offset-path` (`shape()`, `coord-box`) sont plus récentes et moins uniformément supportées.

### Cited Findings
- Le shorthand `offset` regroupe `offset-position`, `offset-path`, `offset-distance`, `offset-rotate` et `offset-anchor` ; il est Baseline Widely available depuis septembre 2022. La spécification précoce l'appelait `motion` (nom obsolète) — [MDN `offset`](https://developer.mozilla.org/en-US/docs/Web/CSS/offset).
- `offset-anchor` est Baseline Widely available depuis août 2023 ; `offset-position` depuis janvier 2024. `offset-anchor` place un point du box de l'élément sur le chemin, `offset-position` définit le point de départ pour `ray()` et les formes sans position propre — [MDN `offset-anchor`](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-anchor) ; [MDN `offset-position`](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-position).
- `offset-path` accepte `none`, `ray()`, `url()` (référence SVG), une `<basic-shape>` (`circle()`, `ellipse()`, `inset()`, `polygon()`, `path()`, `shape()`), ou un `<coord-box>` (`content-box`, `padding-box`, `border-box`, `margin-box`, `fill-box`, `stroke-box`, `view-box`) — [MDN `offset-path`](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-path).
- `offset-distance` est la position le long du chemin (longueur ou pourcentage) ; `offset-rotate` contrôle l'orientation (`auto`, `reverse`, angle) et est animable. Ce sont les propriétés typiquement animées via `@keyframes` pour un mouvement sur chemin — [MDN `offset-distance`](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-distance) ; [MDN `offset-rotate`](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-rotate).

### Inferences
- Un framework de motion peut se reposer sur `offset-*` pour le suivi de chemin, mais doit détecter `offset-path: shape()` et `coord-box` séparément des formes historiques (`path()`, `ray()`, `circle()`, etc.).

### Gaps
- Le support navigateur exact de `offset-path: shape()` et des valeurs `<coord-box>` en décembre 2026 n'a pas été vérifié par une source de compatibilité dédiée ; MDN les documente mais sans statut Baseline explicite par valeur.

## 5. View Transitions

### Takeaway
Les transitions same-document sont largement supportées (Chrome 111, Safari 18, Firefox 144). Les transitions cross-document via `@view-transition` restent sans Firefox stable (Chrome 126, Safari 18.2). Les extensions Level 2 sont très inégales : types et classes sont livrés, les groupes imbriqués sont Chromium 140+, les transitions element-scoped et `view-transition-scope` sont Chromium 147+ seulement.

### Cited Findings
- L'API View Transition Level 1 permet une transition same-document via `document.startViewTransition()` ; elle expose les promesses `ready`, `finished` et `skipTransition()`. Support : Chrome/Edge 111+, Safari 18+, Firefox 144+ (same-document) selon un récapitulatif 2026 — [MDN View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) ; [Botmonster, tableau de support 2026](https://botmonster.com/web-dev/view-transitions-api-smooth-page-animations).
- `@view-transition { navigation: auto; }` active une transition cross-document sur une navigation same-origin, dans les deux documents. Level 2 définit aussi les événements `pageswap` et `pagereveal`, et l'intégration avec `NavigationActivation` de la Navigation API — [W3C CSS View Transitions Module Level 2](https://www.w3.org/TR/css-view-transitions-2) ; [@vtbag, niveaux de l'API](https://vtbag.dev/basics/levels).
- Cross-document : Chrome/Edge 126+, Safari 18.2+ ; Firefox n'a pas encore livré (bugzilla 1860854). Les types de transition sont Chrome 125+, Safari 18.2+, Firefox 147+ ; `view-transition-class` Chrome 125+, Safari 18.2+, Firefox 144+ ; `view-transition-name: match-element` Chrome 137+, Safari 18.4+, Firefox 144+ — [Botmonster, tableau de support 2026](https://botmonster.com/web-dev/view-transitions-api-smooth-page-animations).
- Le pseudo-arbre de transition comprend `::view-transition`, `::view-transition-group()`, `::view-transition-image-pair()`, `::view-transition-old()` et `::view-transition-new()` ; ces pseudo-éléments sont stylables et animables en CSS, ce qui permet de personnaliser les transitions par défaut — [MDN `::view-transition-group()`](https://developer.mozilla.org/en-US/docs/Web/CSS/::view-transition-group) ; [MDN View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API).
- `view-transition-name` identifie un participant (ou `none`), et `view-transition-class` ajoute une classe stylable aux groupes. `view-transition-name: match-element` laisse le navigateur dériver un nom unique de l'identité DOM de l'élément — [MDN `view-transition-name`](https://developer.mozilla.org/en-US/docs/Web/CSS/view-transition-name) ; [MDN `view-transition-class`](https://developer.mozilla.org/en-US/docs/Web/CSS/view-transition-class).
- Les groupes imbriqués (« nested view transition groups ») sont livrés dans Chrome 140 : la propriété `view-transition-group` (`contain` sur le parent, `nearest` sur les enfants) et le pseudo `::view-transition-group-children()` permettent de conserver clipping, masques, filtres et transformations 3D pendant la transition. Firefox et Safari ne les supportent pas encore selon le tableau 2026 — [Chrome for Developers, nested view transition groups](https://developer.chrome.com/docs/css-ui/view-transitions/nested-view-transition-groups) ; [Chrome 140 release notes](https://chromestatus.com/release-notes/140).
- Les transitions element-scoped (`element.startViewTransition()`, propriété `ViewTransition.transitionRoot`) sont livrées dans Chrome 147 ; `view-transition-scope: all` isole la découverte des `view-transition-name` dans un sous-arbre. Firefox et Safari ne l'implémentent pas. Le nom a changé plusieurs fois : `contain: view-transition` avant Chrome 146, `view-transition-scope: auto` avant Chrome 147, `view-transition-scope: all` ensuite (CSSWG issue #13123) — [MDN `view-transition-scope`](https://developer.mozilla.org/en-US/docs/Web/CSS/view-transition-scope) ; [Chrome for Developers, element-scoped view transitions](https://developer.chrome.com/docs/css-ui/view-transitions/element-scoped-view-transitions).
- Les types de transition Level 2 s'expriment via l'option `types` de `startViewTransition()` et les pseudo-classes `:active-view-transition` et `:active-view-transition-type()`. `:active-view-transition` est décrite comme Baseline par un récapitulatif 2026 et sert à neutraliser les artefacts pendant une transition — [Chrome for Developers, view transitions 2025](https://developer.chrome.com/blog/view-transitions-in-2025) ; [Brainstorms & Design, « The View Transitions API in 2026 »](https://brainstormsandraves.com/css/view-transitions-2026).
- `ViewTransition.waitUntil()` (Level 2) permet d'attendre une promesse avant que `finished` ne se résolve ; la fonctionnalité est documentée comme expérimentale en 2025-2026 — [@vtbag, actualités de l'API](https://vtbag.dev/basics/levels).
- Level 1 a été fusionné dans Level 2 : le document Level 1 n'est plus qu'historique, et le développement se poursuit dans `css-view-transitions-2` — [@vtbag, actualités de l'API](https://vtbag.dev/basics/levels) ; [drafts.csswg.org css-view-transitions-2](https://drafts.csswg.org/css-view-transitions-2).

### Inferences
- Same-document VT peut être une recommandation par défaut ; cross-document doit être traité comme amélioration progressive tant que Firefox ne l'a pas livré.
- Pour un framework, `view-transition-class` et les types sont plus sûrs à utiliser que `view-transition-group` (nested) ou `view-transition-scope`, qui restent mono-moteur.
- Le renommage `contain: view-transition` → `view-transition-scope` montre que la surface Level 2 n'est pas stabilisée ; un framework ne doit pas exposer ces noms comme API stable.

### Gaps
- Aucune date de livraison Firefox pour les transitions cross-document n'est donnée par les sources consultées (bug 1860854 ouvert).
- Les positions WebKit/Mozilla sur `view-transition-group` et `view-transition-scope` n'ont pas été lues directement ; le tableau 2026 indique « Not yet » pour Safari/Firefox.
- Le statut exact de `waitUntil()` et de `:active-view-transition-type()` par navigateur n'est pas confirmé par une source de compatibilité primaire.

## 6. Top layer, popover/dialog et requêtes d'état de défilement

### Takeaway
Animer l'entrée/sortie d'un `dialog` ou `popover` est faisable avec `allow-discrete` + `@starting-style` ; la transition de `overlay` reste Chromium-only. Les container queries `scroll-state()` sont expérimentales et, en décembre 2026, limitées à Chromium (Chrome 133+ pour `stuck`/`snapped`/`scrollable`, Chrome 144+ pour `scrolled`).

### Cited Findings
- Le pattern d'animation d'un élément du top layer consiste à transitionner `display` et `overlay` avec `allow-discrete`, à fournir l'état initial via `@starting-style`, et à animer aussi `::backdrop` si nécessaire ; `overlay` doit être présent dans la liste des transitions pour éviter que l'élément quitte le top layer avant la fin de l'animation de sortie — [web.dev, « `<dialog>` and popover: Baseline layered UI patterns »](https://web.dev/articles/baseline-in-action-dialog-popover) ; [Chrome for Developers, animate to/from top layer](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/animate-to-from-top-layer).
- `overlay` reste expérimental : Chrome 117+, Firefox non supporté (standards-position #777, bug 1841456), Safari non supporté (WebKit standards-position #169) — [MDN `overlay`](https://developer.mozilla.org/en-US/docs/Web/CSS/overlay) ; [web-platform-dx feature `overlay`](https://web-platform-dx.github.io/web-features-explorer/features/overlay).
- Les container queries `scroll-state()` s'activent avec `container-type: scroll-state` et s'interrogent via `@container scroll-state(stuck: ...)`, `snapped: ...`, `scrollable: ...` et `scrolled: ...`. Chrome 133 a livré `stuck`, `snapped` et `scrollable` ; `scrolled` est arrivé dans Chrome 144. Firefox et Safari ne les supportent pas en 2026 selon les relevés consultés — [caniuse `css-container-queries-scroll-state`](https://caniuse.com/css-container-queries-scroll-state) ; [Alexander Burgos, « CSS scroll-state() Queries »](https://alexanderburgos.netlify.app/blog/css-scroll-state-queries-sticky-snapped-no-javascript).
- MDN et caniuse documentent séparément les descripteurs `scrollable`, `scrolled`, `snapped` et `stuck`, ce qui implique qu'ils ne sont pas livrés au même rythme ; un `@supports (container-type: scroll-state)` est recommandé pour l'amélioration progressive — [caniuse](https://caniuse.com/css-container-queries-scroll-state) ; [W3Schools.in, scroll-state container queries](https://www.w3schools.in/css3/scroll-state-container-queries).

### Inferences
- Pour les overlays, la partie fiable est `display`/`overlay` avec fallback : sans `overlay`, l'animation de sortie peut être visuellement cassée, mais l'entrée reste correcte avec `@starting-style`.
- Les scroll-state queries sont utiles pour des effets liés au défilement (header collant, direction), mais ne peuvent pas être une dépendance de base pour un framework cross-browser en 2026.

### Gaps
- Une source (LogRocket) indique que Firefox devait arriver en 2026 ; aucune confirmation officielle n'a été trouvée, et les relevés caniuse/MDN consultés le donnent non supporté. Je retiens « non supporté à la date consultée » avec cette incertitude.
- Les valeurs exactes supportées par chaque descripteur (`stuck` top/bottom, `scrolled` directions, etc.) n'ont pas été vérifiées une par une.

## 7. Expérimental et propositions à surveiller (veille CSSWG / WICG / standards positions)

### Takeaway
Au 12 décembre 2026, les principaux chantiers non stabilisés sont `animation-trigger`, `spring()`, les extensions View Transitions Level 2 (`view-transition-scope`, groupes imbriqués, element-scoped), `overlay` en transition, `interpolate-size`/`calc-size()`, `timeline-scope: all` et les requêtes `scroll-state()`. `@scroll-timeline` et le nom `motion-path`/`motion` sont obsolètes.

### Cited Findings
- `spring()` : proposition CSSWG toujours ouverte (issue #280), non listée par MDN parmi les easing functions livrées en 2026 ; implémentation historique en Safari Technology Preview uniquement — [CSSWG issue #280](https://github.com/w3c/csswg-drafts/issues/280) ; [MDN `<easing-function>`](https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function).
- `animation-trigger` : First Public Working Draft du 20 octobre 2026 (Animation Triggers Level 1), avec `timeline-trigger`, `event-trigger`, `trigger-scope` et l'API `AnimationTrigger` ; aucun support stable documenté — [W3C news](https://w3.org/news/2026/first-public-working-draft-animation-triggers) ; [drafts.csswg.org/animation-triggers-1](https://drafts.csswg.org/animation-triggers-1).
- `view-transition-scope` : expérimental, Chrome 147 uniquement ; ancien nom `contain: view-transition` puis `view-transition-scope: auto` ; Firefox/Safari non supporté — [MDN `view-transition-scope`](https://developer.mozilla.org/en-US/docs/Web/CSS/view-transition-scope) ; [MDN BCD view-transition-scope](https://github.com/mdn/browser-compat-data/blob/main/css/properties/view-transition-scope.json).
- `view-transition-group` (groupes imbriqués) : Chrome 140+, non supporté ailleurs selon le tableau 2026 — [Chrome for Developers](https://developer.chrome.com/docs/css-ui/view-transitions/nested-view-transition-groups) ; [Chrome 140 release notes](https://chromestatus.com/release-notes/140).
- `overlay` : Chrome 117+, positions Mozilla #777 et WebKit #169 défavorables ou non implémentées — [web-platform-dx](https://web-platform-dx.github.io/web-features-explorer/features/overlay).
- `interpolate-size`/`calc-size()` : Chrome 129+, Safari TP, Firefox non supporté (bug 1945962) — [MDN `interpolate-size`](https://developer.mozilla.org/en-US/docs/Web/CSS/interpolate-size).
- `timeline-scope: all` : valeur la moins supportée de la famille scroll-driven (Chrome derrière flag en 146 selon BCD) — [MDN BCD timeline-scope](https://github.com/mdn/browser-compat-data/blob/main/css/properties/timeline-scope.json).
- `scroll-state()` : Chromium-only en 2026 (Chrome 133+/144+) ; pas de position publique WebKit trouvée, Firefox non livré — [caniuse](https://caniuse.com/css-container-queries-scroll-state).
- `@scroll-timeline` : retirée de la spécification, supprimée de Chromium en 2022, remplacée par `scroll-timeline-*`/`view-timeline-*` + `animation-timeline` ; statut obsolète — [Chromium issue 40222636](https://issues.chromium.org/issues/40222636) ; [WebKit bug 222295](https://bugs.webkit.org/show_bug.cgi?id=222295).
- `motion-path`/`motion` : anciens noms de `offset-path`/`offset` avant renommage ; statut obsolète, documenté comme tel par MDN — [MDN `offset`](https://developer.mozilla.org/en-US/docs/Web/CSS/offset) ; [MDN `offset-path`](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-path).
- Les transitions cross-document restent le principal trou de support : Firefox ne les a pas, et le suivi est le bugzilla 1860854 — [Botmonster, tableau 2026](https://botmonster.com/web-dev/view-transitions-api-smooth-page-animations).

### Inferences
- Une matrice de compatibilité de framework devrait distinguer au moins quatre niveaux : Baseline (transitions, animations, scroll-driven, offset), Baseline avec exceptions (`timeline-scope: all`), mono-moteur expérimental (`overlay`, `view-transition-scope`, nested groups, `scroll-state()`, `interpolate-size`) et proposition (`spring()`, `animation-trigger`).
- Les renommages récents (`contain: view-transition` → `view-transition-scope`, `motion` → `offset`) justifient de ne pas exposer ces noms directement dans une API publique stable.

### Gaps
- Je n'ai pas consulté directement les pages Chrome Platform Status de chaque fonctionnalité, ni les positions WebKit/Mozilla une par une ; certaines dates de version viennent de tableaux récapitulatifs 2026 (Botmonster, css.dev, web-platform-dx) et non des sources primaires.
- Le State of CSS 2026 n'a pas été trouvé/consulté ; les données d'usage 2026 ne sont donc pas incluses.
- Aucune source ne donne de date pour une éventuelle livraison de `spring()` ou d'`animation-trigger`.
