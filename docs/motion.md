# Composants async et motion atomique

## Composants async dans le JSX

Un composant `@component async def` s’appelle **comme un composant normal** ; ne pas le `await`. On ne l’enveloppe pas dans `asyncio.run`, `threading`, ni view model.

```python
from ruo import Element, Text, View, component

@component
async def Profile(userId: int) -> Element:
    profile = await fetchProfile(userId)
    return (
        <View>
            <Text>{profile["name"]}</Text>
        </View>
    )

@component
def App() -> Element:
    return (
        <View>
            <Profile userId={1} fallback={<Text>Chargement…</Text>} />
        </View>
    )
```

- `fallback` : `None`, `str`, `Element`, ou callable produisant un élément. Affiché au premier rendu en attente ; une sortie précédente reste en place lors d’un re-render en attente.
- **`Suspense`.** `<Suspense fallback={<Text>Chargement…</Text>}><Profile /></Suspense>`. En attente, les enfants sync + async + siblings internes sont cachés, les outputs précédents restent montés en retained output, et **un seul** `fallback` s’affiche. Ruo attend que **tous** les enfants async de la boundary résolvent (ou échouent) avant d’afficher le contenu. `fallback` : `Element`, `str`, `None`, callable. `mode` : `"fallback"` (défaut), `"hidden"`, `"retained"`. `onResolve`, `onExitComplete`. `propagate` enregistre aussi la pending sur une `Suspense` parente. Async component `fallback` interne est ignoré si une `Suspense` parente existe. `SuspenseList` existe comme alias partiel de `Suspense` ; `revealOrder`, `tail` sont acceptés en compatibilité mais ordre `forwards` / `backwards` / `together` complet, `tail`, etc. ne sont pas implémentés. `AnimatePresence`, `exit`, `mode` Framer, `onExitComplete` Framer AnimatePresence sont séparés ; `AnimatePresence` n’est pas implémenté.
- **`ErrorBoundary`.** `<ErrorBoundary fallback={...} onError={...} onReset={...} resetKeys={...}><Broken /></ErrorBoundary>`. Capture erreurs sync + async render, masque sous-arbre et rend **un** `fallback`. Fallback peut être `Element`, `str`, `None`, callable `(error, reset)`, ou `Component` recevant `error`, `reset`, `resetErrorBoundary`. `onError(error, info)`, `onReset`. `reset()`, `resetKeys`. Fallback rendering error remonte à une boundary extérieure. Sync errors incluent `info.componentStack`, `info.path`. Suspense pending settle avant boundary error. Pas de capture event handler erreurs, async callbacks hors render, cleanup erreurs, retry automatique, `resetKeys` deep equality, `FallbackComponent` Framer, `onCatch`, `onRenderError`, `componentDidCatch`, `getDerivedStateFromError`, `FallbackComponent`, `fallbackRender`, `Suspense` `ErrorBoundary` Framer APIs.
- **`SuspenseList`.** Alias partiel `Suspense`, pas `revealOrder` `forwards` / `backwards` / `together`, pas `tail`, pas coordination boundaries siblings.
- `onResolve`, `onExitComplete`, `mode`, `propagate`, `SuspenseList`, `ErrorBoundary`, `resetKeys`, `onReset`, `onError`, `fallback`, `children`.
- `motion`, `m`, `motionComponent`. Fragments `<>...</>`, chaînes brutes, providers, composants async, composants custom sans forwarding : mettre `animate` sur un hôte interne et s’assurer qu’il est rendu. Un composant custom peut animer zéro, un, ou plusieurs hôtes explicitement.
- **Non bloquant :** `Root.post` doit renvoyer les callbacks vers le thread / la boucle UI : `root.post = scheduleOnUIThread`. `GSK.run` le configure avec `GLib.idle_add`.
- Sans `Root.post`, sans event loop asyncio, un `render()` synchrone résout inline et peut bloquer. Avec une boucle asyncio active, Ruo planifie la tâche ; `post` reste la voie portable vers le thread UI.
- Hooks (`useState`, `useStore`, `useContext`, `useMemo`, `useReducedMotion`, etc.) : dans un composant **sync** ; pas après `await`. Le composant async rend simplement `Element`.
- Résultats obsolètes après démontage / remplacement sont ignorés.

## `animate={{...}}` : motion atomique opt-in

Sur tout composant hôte (`View`, `Text`, `Button`, `TextInput`, `Image`, `Link`, `Canvas`, `Scene`, `HostComponent`, etc.). **Rien par défaut.** Pas besoin de `motion.Text`, `m.View`, `motion.View`, ou view model. `motion.*`, `m.*`, `motionComponent`, `motion`, `m` existent comme aliases légers pour composants hôtes, pas comme injection automatique dans un composant custom.

```jsx
<Text
    style={Style(opacity=0)}
    initial={{"opacity": 0, "x": -10}}
    animate={{"opacity": 1, "x": 0, "scale": 1.05}}
    transition={{"duration": 0.4, "ease": "easeOut"}}
>
    Bonjour
</Text>
```

- `animate` absent, `animate={None}`, `animate={{}}` = no-op. `animate={{}}` ne pas confondre avec `animate={}` invalide dans le JSX. `animate={{"opacity": 1}}` pour animer `opacity`.
- `animate={{...}}`, `initial={{...}}`, `transition={{...}}`, `motionTransition={{...}}`, `variants={{...}}`. `style` accepte `Style`, mapping, `None`.
- Clés de `Style`, alias CSS Ruo, plus shorthands atomic `x`, `y`, `scale`, `scaleX`, `scaleY`, `rotate`, `skewX`, `skewY`.
- `x`,`y` numériques = px ; chaînes = CSS ; `rotate`, `skewX`, `skewY` numériques = degrés. `scale`,`scaleX`,`scaleY`,`x`,`y`,`rotate`,`skewX`,`skewY`,`transform` sont ajoutés au `transform` existant.
- `opacity`, `color`, `backgroundColor`, `borderColor`, `borderRadius`, `width`, `height`, `fontSize`, `transform`, etc. Les clés inconnues et valeurs invalides lèvent `ValueError`. Scalaire chaîne / nombre.
- **Keyframes arrays par propriété scalaire** : `animate={{"opacity": [0, 1, 0.5], "color": ["#000000", "#FFFFFF"]}}`. Tableaux vides rejetés ; longueur 1 = `from` + `to`. Tableaux sur shorthands `x`,`y`,`scale`,`rotate`, etc. **non inclus**.
- `animate` cibles finales ; mergées dans `style` ; `animate` gagne en cas de conflit ; `animate` généré remplace `style.animation`. `animate={{}}` laisse `style` inchangé.
- `initial={{...}}` au montage ; `initial={{"x": ...}}` pour `x`. `initial=False`. Sans `initial`, départ = valeur courante rendue ; sinon `opacity` part de `1`, autres propriétés partent de la cible. `initial` concernant une propriété absente d’`animate` est ignoré.
- `variants={{"hidden": {...}, "visible": {...}}}` + `animate="visible"`, `initial="hidden"`, ou liste de noms. `transition` dans variant. Callables variant sans args. **`initial` + `animate` syntaxe Framer** `<Text initial="hidden" animate="visible" variants={{...}}>`.
- `transition` : `duration` nombre secondes ou `"300ms"` / `"0.3s"`, `ease`, `delay`, `repeat`, `repeatType` (`loop`, `mirror`, `reverse`), `fill`, alias `motionTransition`. `ease` : `linear`, `ease`, `easeIn`, `easeOut`, `easeInOut`, `ease-in`, `ease-out`, `ease-in-out`. Autre easing seulement si renderer le supporte.
- `ease` array `[x1, y1, x2, y2]` / CSS `cubic-bezier`, `steps`, springs avancés Framer, `repeatDelay`, `repeatType` avancés, per-prop / per-keyframe transition, `times`, `offset`, keyframe objets : **non inclus**.
- `type="spring"` ou `spring=True` : spring scalaire échantillonné pour propriétés numériques ; `stiffness`, `damping`, `mass`, `velocity`, `bounce`. `duration`, `repeat`, `repeatType`, `delay`, `fill`. `restSpeed`, `restDelta`, `restSpeed`/`restDelta`, `inertia`, `momentum`, `durationScale`, `durationDamping`, `durationMass`, `durationStiffness`, `durationVelocity`, `durationBounce`, `durationEase`, `durationType`, `durationRepeat`, `durationRepeatType`, `durationRepeatDelay`, `durationFill`, etc. **non inclus**.
- `prefers-reduced-motion` : `Root.environment.reducedMotion` désactive les keyframes `animate` générés mais applique la cible finale. Hook `useReducedMotion()`. CSS `@media(prefers-reduced-motion)` reste séparé. `animate` user-defined `style.animation`, transitions renderer existantes, etc. ne sont pas forcément coupées par `animate`.

## Renderer

Keypoints `@keyframes` `from` / `to`, arrays, spring scalaire sont enregistrées avec `defineKeyframes` si le backend l’expose. Sans `defineKeyframes`, pas de tween, cibles finales rendues. Sans backend keyframes, sans animation par défaut.

Skia : interpolation keyframes pour propriétés comme `opacity`, `color`, `backgroundColor`, `borderColor`, `borderRadius`, `width`, `height` ; transforms 2D `x`,`y`,`scale`,`scaleX`,`scaleY`,`rotate`,`skewX`,`skewY`. **Pas parité Framer Motion complète** ; parité exacte backend.

## Composants custom

Rien n’est injecté automatiquement. Un composant `@component` doit accepter `animate`, `initial`, `transition`, `variants`, etc. et les forwarder à un hôte interne. `motionComponent(Card)` ne forwarde pas pour vous. Fragments `<>...</>`, chaînes brutes, providers, composants async, composants custom sans forwarding : mettre `animate` sur un hôte interne et s’assurer qu’il est rendu. Un composant custom peut animer zéro, un, ou plusieurs hôtes explicitement.

```python
@component
def Card(animate=None, initial=None, children=None):
    return View(animate=animate, initial=initial, children=children or [])
```

## Non inclus

- 3D `z`, `translateZ`, `scaleZ`, `rotateX`, `rotateY`, `rotateZ`, `rotate3d`, `transformPerspective`, `perspective`, `originX`, `originY`, `originZ`, `transformOriginX`, `transformOriginY`, `transformOriginZ`, `preserve-3d`, `backfaceVisibility`, etc. `zIndex` n’est pas `z`.
- `originX`, `originY`, `transformOrigin`, `offset`, `offsetX`, `offsetY`, `offsetRotate`, `offsetDistance`, `offsetPath`, `motionPath`, `path`, `d`, `pathLength`, `pathOffset`, `pathSpacing`, `morph`, etc.
- `whileHover`, `whileTap`, `whileFocus`, `whileDrag`, `whileInView`, `whileViewport`, `whileHoverStart`, `whileHoverEnd`, `onHoverStart`, `onHoverEnd`, `onTap`, `onTapStart`, `onTapCancel`, `onFocus`, `onBlur`, `onDrag`, `onDragStart`, `onDragEnd`, `onDragCancel`, `onAnimationComplete`, `onAnimationStart`, `onAnimationIteration`, `onMotionStart`, `onMotionEnd`, `onLayoutAnimationComplete`, `onViewportEnter`, `onViewportLeave`, etc.
- `hover`, `tap`, `press`, `focus`, `drag`, `dragConstraints`, `dragElastic`, `dragMomentum`, `dragSnapToOrigin`, `dragDirectionLock`, `dragPropagation`, `dragControls`, `dragListener`, `dragMotion`, `dragTransition`, `pan`, `pinch`, `inertia`, etc.
- `AnimatePresence`, `exit`, `mode`, `onExitComplete`, `usePresence`, `useIsPresent`, `safeToRemove`, `propagate`, `custom`, `popLayout`, retained output, removal animation, keyed exit. **Démontage reste immédiat.**
- `layout`, `layoutId`, `layoutDependency`, `layoutRoot`, `layoutScroll`, `LayoutGroup`, `AnimateSharedLayout`, `Reorder`, `Reorder.Group`, `Reorder.Item`, `layoutTransition`, `crossfade`, `popLayout`, shared layout, automatic projection, scroll layout, etc.
- `staggerChildren`, `staggerDirection`, `delayChildren`, `when`, `transitionEnd`, `propagate`, `inherit`, `custom`, nested variant inheritance, per-prop transition, keyframe `ease`, `times`, `offset`, etc.
- `useMotionValue`, `useMotionValueEvent`, `useMotionTemplate`, `useSpring`, `useTransform`, `useVelocity`, `useAnimation`, `useAnimationFrame`, `useAnimationControls`, `useInView`, `useScroll`, `useDragControls`, `usePresence`, `useIsPresent`, `MotionConfig`, `LazyMotion`, `domAnimation`, `domMax`, etc.
- `motion.div`, `motion.span`, `motion.svg`, `motion.form`, `motion.input`, etc. sont des `HostComponent` Ruo créés par nom, pas des wrappers Framer ; rendu conditionnel backend. `motion(CustomComponent)` ne injecte rien automatiquement.
- CSS `@keyframes`, `animation` natif `Style.animation`, transitions renderer, `@media(prefers-reduced-motion)`, backend `defaultTransition` : séparés.
