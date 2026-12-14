# Runtime natif iOS de Ruo Go

## Objectif

Ruo Go exécute le Python de l'app Ruo **sur l'iPhone**, rendu par les widgets
UIKit natifs via `ruo-toga`, au lieu d'afficher dans une `WKWebView` l'app
servie par `ruo start`. Le web reste un backend de Ruo, pas son identité.

## État actuel (2026-12-14)

| Élément | État |
| --- | --- |
| Coquille iOS (`packages/ruo-go/ios`) | SwiftUI : accueil, scan QR, découverte, Dev Menu ; projet en `WKWebView` |
| `ruo-toga` | existe, `toga>=0.5`, 12 tests verts sur Linux (GTK) |
| `toga-ios` | résolu par uv pour `sys_platform == 'ios'` (Toga 0.6) |
| `ruo-native` | Rust/PyO3 `abi3-py312` : exige Python ≥ 3.12 embarqué |
| CPython pour iOS | absent du dépôt |
| Backend de rendu iOS | absent (Skia est branché sur GTK, Egra en conception) |

## Deux architectures

### A. App Python complète (Briefcase + Toga)

Briefcase génère le projet Xcode iOS avec CPython, la stdlib et le bootstrap
Toga ; toute l'UI de Ruo Go (accueil, scan, découverte) est réécrite en
Python/Toga, y compris l'accès caméra et Bonjour via `rubicon-objc`.

- Avantages : chemin officiellement supporté par BeeWare, tout en Python,
  CPython et la stdlib gérés par Briefcase, `toga-ios` est le backend prévu.
- Coûts : réécrire la coquille SwiftUI en Toga ; caméra et Bonjour à faire
  en `rubicon-objc` ; on quitte xtool/SwiftPM pour Xcode/Briefcase.

### B. Coquille SwiftUI + CPython embarqué

On garde l'accueil SwiftUI (scan, découverte, récents) et on n'embarque
CPython que pour l'écran projet : initialisation de l'interpréteur, import
de `ruo` et de l'app, bootstrap Toga dans un conteneur UIKit.

- Avantages : la coquille native déjà écrite reste ; l'écran projet est natif.
- Coûts : fournir CPython-iOS soi-même (xcframework Python-Apple-support),
  initialiser Toga hors de son bootstrap Briefcase, glue Swift ↔ CPython,
  et `ruo-native` à cross-compiler en staticlib `aarch64-apple-ios`.

### Recommandation

Commencer par **A** sur un projet d'exemple : c'est le seul chemin où
« Python natif sur iPhone » est supporté sans réinventer le bootstrap, et il
valide `ruo` + `ruo-toga` sur l'appareil. La coquille SwiftUI de Ruo Go peut
rester l'entrée web pendant ce temps ; B n'a de sens qu'une fois A prouvé.

Attention à l'environnement : A exige macOS/Xcode (Briefcase), alors que cette
machine Linux ne dispose que de xtool. Si tu restes sur Linux, seul **B** est
outillable ici - à condition de récupérer un CPython-iOS précompilé
(Python-Apple-support) et de faire bootstrapper Toga à la main.

## Étapes

1. `briefcase new` + `toga-ios` sur un exemple Ruo minimal ; le faire tourner
   sur l'iPhone (nécessite un appareil, la signature et macOS/Xcode ou un
   runner macOS).
2. Mesurer : rendre la galerie ELUI en Toga, comparer au backend web.
3. Porter `ruo-native` en `aarch64-apple-ios` (target Rust + SDK iOS).
4. Décider de la reprise de la coquille Ruo Go (A complète ou B hybride).

## Blocages connus

- Pas de build CPython-iOS possible sur cette machine Linux ; pas de
  simulateur iOS ; vérification obligatoirement sur appareil.
- `ruo-native` : pyo3 cross-compilé exige les en-têtes Python de la cible.
- Le scan caméra et Bonjour n'ont pas d'API Toga : `rubicon-objc` (AVFoundation,
  Network) ou pont Swift.
