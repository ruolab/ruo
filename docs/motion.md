# Composants async et motion atomique

## Appeler un composant async dans le JSX

Un composant peut être déclaré avec `async def`. On l’appelle **comme un composant normal** dans le JSX ; on ne le `await` pas et on ne l’enveloppe pas dans `asyncio.run`, `threading`, ou un view model `motion`.

```python
from ruo import Element, Text, View, component


@component
async def Profile(userId: int) -> Element:
    profile = await fetchProfile(userId)
    return (
        <View>
            <Text>{profile.name}</Text>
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

Conditions pour que l’UI ne soit pas bloquée :

- `@component async def ...` est rendu avec `<Profile />`, **sans `await`** devant l’appel.
- `fallback` est un élément, une chaîne, `None`, ou un callable qui produit l’élément squelette. Il est affiché seulement au premier rendu en attente ; une sortie précédente reste en place lors d’un re-render en attente.
- `Root.post` doit pouvoir renvoyer un callback vers le thread / la boucle UI : `root.post = scheduleOnUIThread`. Sur le backend GSK fourni par `ruo`, `run()` configure `root.post = GLib.idle_add(...)`.
- Hors event loop, si `Root.post` est `None`, Ruo résout les composants async **inline pour rester sûr**, ce qui peut bloquer `render()`. C’est le comportement headless / synchrone ; les apps UI doivent fournir `post`.
- Si une boucle asyncio est déjà en cours, Ruo planifie la tâche ; le `post` reste la façon portable de revenir sur le thread UI.

**Hooks** (`useState`, `useStore`, `useContext`, `useMemo`, etc.) se mettent dans un composant **sync**. Un `async def` n’exécute pas ses hooks au premier `await` ; ne pas appeler de hooks après `await`. Un composant sync peut aussi retourner un awaitable et rendre ses hooks avant de retourner.

Erreurs et annulation : une résolution obsolète est ignorée après démontage ou remplacement d’un rendu. Une erreur async est remontée au gestionnaire d’erreur / logs du backend ; une `ErrorBoundary` cœur n’est pas ajoutée ici.

## `animate` : motion atomique opt-in

Aucune animation n’est ajoutée par défaut. Sur n’importe quel composant hôte (`View`, `Text`, `Button`, etc.), ajouter une prop `animate={{...}}`. Pas besoin de `motion.Text`, `m.View`, ou `m.View model` : `<Text animate={{...}}>`, juste sur le composant normal.

```python
from ruo import Element, Style, Text, component


@component
def Title() -> Element:
    return (
        <Text
            style={Style(opacity=0, fontSize=24)}
            animate={{"opacity": 1, "color": "#FFFFFF"}}
            initial={{"opacity": 0, "color": "#000000"}}
        >
            Bonjour
        </Text>
    )
```

Comportement :

- `animate` absent, `animate={None}`, ou `animate={{}}` = rendu inchangé.
- Clés acceptées : champs de `Style` (`opacity`, `color`, `backgroundColor`, `borderColor`, `borderRadius`, `transform`, `width`, `height`, `fontSize`, etc.) et alias CSS connus de Ruo (`background-color`, `border-radius`, etc.). Clé inconnue ou valeur invalide : `ValueError`. Les valeurs scalaires acceptées sont chaînes et nombres ; les unités / syntaxes valides sont celles du champ `Style`.
- Valeurs dans `animate` = cibles finales ; elles sont mergées dans `style`. Si `animate` contient une propriété déjà dans `style`, `animate` gagne. `style` peut être `Style`, mapping, ou `None`.
- `initial={{...}}` ne concerne que le montage. Par défaut, le point de départ est la valeur courante rendue pour la propriété ; sinon, `opacity` part de `1`, et les autres propriétés partent de la valeur cible. Sur les renderers sans animation keyframes, la valeur finale s’applique sans tween.
- Animation générée : keyframes uniques `from` / `to`, durée `.2s`, timing `ease`, `fill: both`, nom dérivé de la cible. Rendu pendant que `animate` change : nom / keyframes changent avec la cible. `animate` inchangé ne redemande pas une animation.
- `initial` concernant une propriété non présente dans `animate` est ignoré. `initial={{}}` est accepté.
- `transition`, `transitionDuration`, etc. de `Style`, si présents, ne paramètrent pas cette animation `animate` générée. Il faut `style={Style(...)}` séparé pour les transitions natives du renderer, ou étendre le motion runtime. La motion `animate` a priorité sur `style.animation`.
- Renderer : les keyframes sont enregistrées avec `defineKeyframes` si le backend l’expose. Skia supporte l’interpolation keyframes pour propriétés comme `opacity`, `color`, `backgroundColor`, `borderColor`, `borderRadius`, `width`, `height` ; la parité exacte dépend du backend. Sans `defineKeyframes`, pas de tween mais la cible finale est rendue.
- Pas de `motion`, `motion.View`, `m.View`, `AnimatePresence`, `variants`, `whileHover`, `whileTap`, `exit`, `layout`, springs, `x` / `y` / `scale` / `rotate` shorthands Framer, ni animation séquence pour l’instant. `x`, `y`, `scale`, `rotate`, `scaleX`, `scaleY`, `translateX`, `translateY`, `skewX`, `skewY`, `z`, `originX`, `originY`, `pathLength`, `pathOffset`, `pathSpacing`, `drag`, `gestures` : pas implémentés. Utiliser `transform`, si le renderer le supporte, ou ajouter un motion renderer dédié. `animate` mapping vers `x` sera rejeté.
- `prefers-reduced-motion`, composition avec `style.animation` existante, `initial={False}`, tableaux keyframes `[0, 1, 0.5]`, valeurs par keyframe, `transition` mapping Framer, `motionTransition`, `whileHover`, `whileFocus`, `whileDrag`, `exit`, `layoutId`, `viewport`, `inView`, `inertia`, `spring`, `stagger`, `repeat`, `duration` / `ease` par prop, `delay`, `easing`, `onAnimationComplete`, `onAnimationStart`, `onAnimationIteration`, `onMotionStart`, `onMotionEnd`, `useMotionValue`, `useMotionValueEvent`, `useSpring`, `useTransform`, `useScroll`, `useVelocity`, `useAnimation`, `useAnimationFrame`, `useInView`, `useDragControls`, `drag`, `dragConstraints`, `dragElastic`, `dragMomentum`, `dragSnapToOrigin`, `dragDirectionLock`, `dragPropagation`, `dragControls`, `dragListener`, `dragMotion`, `dragTransition`, `Reorder`, `LayoutGroup`, `LazyMotion`, `domAnimation`, `domMax`, `m`, `motion`, `MotionConfig`, `AnimateSharedLayout`, `FramerMotion` : non inclus.
- Motion ciblant `Style`, pas seulement `View`. Composants custom : rien n’est injecté automatiquement ; accepter explicitement `animate` / `initial` et les forwarder à un composant hôte. Fragments : pas de prop `animate`, la mettre sur un hôte interne. Chaîne brute : impossible, l’envelopper dans `Text`. Hôte custom `HostComponent` : rendu conditionnel au backend. Built-ins `View`, `Text`, `Button`, `TextInput`, `Image`, `Link`, `Canvas`, `Scene`, etc. : prop acceptée par le reconciler, animation rendue selon le backend.

```python
from typing import Any

from ruo import Element, View, component


@component
def Card(
    animate: dict[str, Any] | None = None,
    initial: dict[str, Any] | None = None,
    children: list[Any] | None = None,
) -> Element:
    return View(animate=animate, initial=initial, children=children or [])
```

Puis `<Card animate={{...}}>...</Card>`. Un composant custom qui ne forwarde pas `animate`, ou qui ne l’accepte pas, ne reçoit pas cette motion. Un composant custom peut cibler un seul hôte interne, plusieurs hôtes, ou aucun ; ce n’est pas une animation automatique de tout le sous-arbre. Appliquer `animate` séparément sur plusieurs hôtes anime plusieurs éléments.
