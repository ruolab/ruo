# AGENTS.md: instructions for AI agents working on Ruo

Ce fichier est le point d'entrée pour tout agent IA travaillant sur Ruo. Il ne remplace pas la documentation : il donne l'ordre de lecture, ce qui est interdit, et ce qui compte comme travail terminé. Pour l'état courant, lis d'abord `SESSION_STATE.md` s'il existe ; pour travailler sans brûler le budget de contexte, lis §13 ci-dessous.

## 1. État du projet

Ruo est un framework UI natif multiplateforme pour Python, avec JSX et une expérience développeur proche d'Expo. Il exécute déjà de vraies applications : un reconciler avec hooks, un moteur de styles CSS-like, un backend fenêtre GTK/Skia, un routeur basé sur des fichiers et une CLI (`ruo new`, `ruo init`, `ruo start`). Voir `docs/guide.md` pour l'API actuelle.

Principes :

- **Noyau minimal** : `View`, `Text`, `TextInput`, `Image`. La mise en page passe par les propriétés de style (`display: flex | grid | block`), jamais par des composants enveloppeurs comme `Row` ou `Grid`.
- **Styling CSS-like** : propriétés camelCase, support de `className`, objets `Style` typés en Python.
- **Backends interchangeables** : Toga est le premier backend, pas l'architecture.
- **Bibliothèques UI communautaires** : l'officiel `ruo-ui` n'est qu'un consommateur du core.

Dépôt (workspace `uv`, membres `packages/*`) :

| Path | Purpose |
| --- | --- |
| `packages/ruo` | Core : éléments, reconciler, hooks, style, layout, protocole hôte, CLI |
| `packages/ruo-lang` | Transformation JSX et hook d'import |
| `packages/ruo-ui` | Composants officiels et thème par défaut |
| `packages/elui` | ELUI : composants style shadcn + registre d'icônes, copiés avec `ruo add` |
| `packages/ruo-router` | Routeur basé sur des fichiers |
| `packages/ruo-toga` | Backend Toga |
| `packages/ruo-test` | Backend headless et kit de conformance de backend |
| `packages/ruo-skia`, `packages/ruo-tailwindcss`, `packages/ruo-web`, `packages/ruo-go`, `packages/ruo-native`, `packages/ewis`, `packages/egra` | packages d'extension du workspace |

Python 3.12+ (`.python-version` = 3.13) et [uv](https://docs.astral.sh/uv/) requis.

## 2. Ordre de lecture

Toujours commencer par :

1. `README.md` : présentation, principes, installation, développement.
2. `CONTRIBUTING.md` : installation, vérifications, branches, commits, style de code, layout.
3. Le document pertinent pour la tâche (`docs/guide.md`, `docs/architecture.md`, etc.).
4. `docs/architecture.md` : invariants et couches du core.
5. `pyproject.toml` : outils, règles ruff, mypy strict, configuration pytest.

## 3. Invariants qui ne doivent jamais se briser

- **Python 3.12+** avec annotations de type complètes ; `mypy --strict` propre sur `packages`, `tests`, `scripts`.
- **`ruff` propre** : `line-length = 100`, `target-version = "py312"`, `src = ["packages", "tests"]`, règles `E W F I UP B SIM RUF`. `ruff format` appliqué.
- **Le core `ruo` n'importe jamais un backend** : pas `toga`, `ruo_toga`, `gi`, `cairo`, `skia`, etc. dans `packages/ruo`. Les backends et bibliothèques UI sont des packages séparés, remplaçables sans toucher au core.
- **Tests unitaires avec le changement** : toute fonction, composant, hook, primitive ou correction arrive avec ses tests dans le même changement.
- **Aucun commit sur `main` ni `develop` directement** : tout passe par une pull request depuis une branche feature issue de `develop`.
- **Conventional Commits** : `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`.
- **Fichiers de scratch uniquement dans `tmp/`** (gitignoré), nettoyés avant la fin de session. Jamais `/tmp`.

## 4. Principes de développement

### 4.1 Pas de code sans tests

- Chaque fonction, composant, hook, primitive, data structure ou correction de bug arrive avec ses tests dans le même changement.
- Une correction commence par un test qui reproduit le défaut ; elle est acceptée quand ce test passe et reste dans la suite.
- Un changement sans test exécutable est refusé. Seuls la documentation, les fichiers de configuration et les données sont exempts, et ils sont alors validés par lint, analyse de schéma ou un démarrage à sec.
- Supprimer une fonctionnalité supprime aussi ses tests et mesures désormais inutiles.
- Un chiffre de couverture ne remplace pas un test : ce qui compte est que chaque branche, y compris chaque chemin d'erreur, soit exercée.

### 4.2 Niveaux de tests obligatoires

| Niveau | Portée | Exigence |
| --- | --- | --- |
| Unit | fonctions pures, hooks, style, layout, reconciler | chaque primitive |
| Propriétés | invariants : cohérence de l'arbre, conservation des noeuds, diff minimal | chaque structure de données |
| Intégration | composants combinés, hooks, navigation, IPC hôte | chaque milestone |
| Négatif et hostile | input malformé, props invalides, backend absent, erreur de rendu | chaque surface exposée |
| End to end | `ruo new` / `ruo init` / `ruo start`, prompt, redémarrage | chaque merge |
| Régression | chaque bug corrigé garde son test | définitivement |

Les tests unitaires et de propriétés tournent sur l'hôte quand le code le permet. Un test qui ne peut pas s'exécuter dans CI n'est pas un test.

### 4.3 Tests de sécurité

- Chaque primitive du core a au moins un test qui tente un accès non autorisé ou un input invalide et vérifie le refus, pas seulement le cas nominal.
- Les parseurs (JSX, formats de snapshot, fichiers de config) sont fuzzés dès qu'ils existent.
- Une surface qui échoue à un test hostile ne fusionne pas, même si le reste de CI est vert.

### 4.4 Performance et temps d'exécution

- Chaque chemin critique a un benchmark : démarrage, réconciliation, rendu, navigation, appel hôte.
- Les budgets sont des seuils CI, pas des objectifs indicatifs.
- Le temps qui compte est celui d'une vraie exécution : démarrage complet, latence d'une opération, pas seulement un débit moyen.
- Une régression supérieure à 5 % sur un budget bloque le merge ; en dessous, elle est enregistrée et justifiée. Le seuil peut être resserré par profil, jamais assoupli sans documenter la décision.
- Aucune optimisation n'est acceptée sans mesure avant et après ; le temps d'exécution se mesure, ne se devine pas.
- Une mesure indique la machine, le mode de build, la mémoire et la charge ; sinon elle n'est pas comparable.
- Toute mesure nouvelle ou corrigée est consignée.

### 4.5 Code propre et réutilisable

- Une seule implémentation : une fonctionnalité partagée par deux profils remonte dans le core, jamais dupliquée.
- Aucune abstraction sans une seconde utilisation réelle ; aucune couche intermédiaire qui ne sert qu'un seul appelant.
- Modules courts, responsabilité unique, interface explicite. Les invariants sont nommés et commentés ; le commentaire explique le pourquoi, pas le quoi.
- Erreurs explicites en tant que types. Pas de `panic`/`unwrap`/`expect` équivalent dans un chemin du core atteignable par l'utilisateur, en dehors des tests et des cas prouvés impossibles.
- Aucun avertissement compilateur n'est accepté : formatage et lint sont bloquants.
- Aucun code mort, drapeau de build oublié, dépendance inutilisée.
- Chaque nouvelle dépendance est justifiée, épinglée, auditée et compatible avec la licence.
- Le code doit se lire sans son auteur et sans explication orale.

### 4.6 Preuves de qualité au merge

Un changement qui touche le core, le reconciler, le style, le layout ou le protocole hôte requiert une seconde revue, la liste des tests exécutés et les mesures obtenues. Le rapport de tâche liste explicitement les tests ajoutés, les tests exécutés, les mesures et ce qui reste non couvert.

## 5. Faits sensibles vérifiés

Ces valeurs ont été vérifiées contre les sources du projet. Ne pas les contredire sans une nouvelle vérification et un enregistrement.

| Fact | Valeur retenue |
| --- | --- |
| Python | `>=3.12`, `.python-version` = `3.13` |
| Outil de build | `uv`, workspace `packages/*`, `package = false` |
| Lint | `ruff >= 0.9`, `line-length = 100`, `target-version = py312` |
| Types | `mypy >= 1.14`, `strict = true`, fichiers `packages`, `tests`, `scripts` |
| Tests | `pytest >= 8.0`, `testpaths = ["tests", "packages"]`, `--strict-markers`, `--basetemp=tmp/pytest` |
| Marqueur pytest | `toga` : requiert le backend Toga et un affichage |
| Pré-commit | `ruff` (`--fix`), `ruff-format`, `check-toml`, `check-yaml`, `end-of-file-fixer`, `trailing-whitespace` |
| Branches | `main` = release, `develop` = integration, feature depuis `develop` |
| Règle core | `packages/ruo` ne doit importer aucun backend (`toga`, `ruo_toga`, …) |

## 6. Règles de changement

1. **Lire avant d'écrire.** Ne pas modifier un fichier sans avoir lu le document pertinent et les fichiers liés.
2. **Plus petit changement possible.** Ne pas réécrire un document entier pour corriger une phrase.
3. **Une décision changée se remplace, ne se supprime pas.** Ouvrir une nouvelle décision / ADR et référencer l'ancienne.
4. **Chaque affirmation factuelle repose sur une source primaire.** Code du dépôt, spécification, dépôt officiel.
5. **Tracer les corrections.** Consigner le verdict, la valeur retenue et la source.
6. **Documenter les références.** Toute nouvelle référence scientifique ou technique va dans la documentation avec un DOI ou une URL primaire.
7. **Ne pas écraser le travail de l'utilisateur.** Un fichier apparu pendant la session peut être un travail en cours : l'inspecter avant de le modifier ou le supprimer.
8. **Ne pas inventer de commandes.** Documenter une commande seulement après qu'elle existe et a été exécutée (`uv sync`, `uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy packages tests scripts` sont testés).
9. **Rester dans le scope.** Aucun backend, plateforme ou composant hors milestones avant leur entrée.
10. **Écrire la documentation en français** et garder le style des documents existants.

## 7. Sécurité et précaution

- Ne pas ajouter de télémétrie, de collecte de données ou d'appels réseau non demandés.
- Ne pas affaiblir une vérification pour simplifier un prototype.
- Ne pas marquer un fait comme "confirmé" sans une source primaire consultée.
- Ne pas exécuter de commande destructive sur le dépôt ou le système.
- Ne pas initialiser Git, committer, pusher ou changer de branche sans une demande explicite.
- Ne jamais désactiver, ignorer ou affaiblir un test pour faire passer CI ; corriger le code ou ouvrir une décision.
- Quand un chemin ne peut pas être exercé (par ex. un rendu écran sans affichage), le dire dans le rapport ; ne jamais fabriquer un résultat de scénario.

## 8. Conventions de code et de dépôt

| Objet | Convention | Exemple |
| --- | --- | --- |
| Fonctions / variables | `snake_case` | `create_element` |
| Classes / types | `UpperCamelCase` | `StyleObject` |
| Fichiers de documentation | `kebab-case.md` | `architecture.md` |
| Branches | `feature/<topic>` | `feature/router-nested` |
| Commits | `<type>: <sujet>` | `feat: add flex layout` |
| Fichiers de scratch | `tmp/<tâche>/` | `tmp/router-test/` |

Typographie : utiliser uniquement les caractères typables sur un clavier français ou anglais standard. Pas de tiret cadratin ni demi-cadratin, pas de guillemets typographiques, pas de flèches Unicode : utiliser `-`, `"` et `->`. Les lettres accentuées françaises sont autorisées. Les titres bibliographiques exacts sont conservés tels quels.

## 9. Build et vérification

L'état actuel : le core, le reconciler, le moteur de styles, le routeur, le CLI et les backends existent. Ces commandes ont été exécutées :

```bash
uv sync
uv run pre-commit install
uv run ruff check .
uv run ruff format --check .
uv run mypy packages tests scripts
uv run pytest
```

Pour un changement touchant le core, le style, le layout ou le protocole hôte, l'ordre par changement est :

1. `uv run ruff check .`
2. `uv run ruff format --check .`
3. `uv run mypy packages tests scripts`
4. `uv run pytest` (unitaires + propriétés)
5. `uv run pytest -m toga` uniquement quand le comportement à l'écran a changé (nécessite Toga + affichage).

Les longs runs (CI complet, scénarios > ~60 s) vont en arrière-plan : lancer, faire d'autre travail borné, et utiliser le résultat à la notification de fin. Jamais de sondage, de boucle d'attente, ni de déclaration prématurée.

Une affirmation sans sortie de commande ne compte pas. Si un chemin ne peut pas être exercé, le dire dans la décision et dans le rapport ; ne jamais fabriquer un résultat.

Quand un échec survient, instrumenter minimalement (un marqueur, une exécution), lire les preuves, puis retirer l'instrumentation avant de committer.

## 10. Définition du fait accompli (done)

Un changement est terminé quand :

- les documents concernés sont à jour dans le même changement ;
- aucune décision n'est contournée ; une décision changée a sa nouvelle entrée ;
- les nouveaux faits sont enregistrés avec leur source ;
- tout code nouveau ou modifié a ses tests, y compris les tests négatifs et hostiles de la surface touchée ;
- les tests ajoutés passent, et le test de régression du défaut a échoué avant la correction ;
- les chemins critiques touchés ont été mesurés et ne régressent pas au-delà du seuil ;
- aucun avertissement, aucun `unsafe` non documenté, aucune dépendance non auditée ;
- les tables Markdown sont alignées et les liens internes valides ;
- CI passe : `ruff`, `ruff format --check`, `mypy --strict`, `pytest` ;
- les budgets du profil pertinent sont respectés, une fois du code exécutable présent ;
- le rapport final liste les fichiers modifiés, les tests exécutés, les mesures, les sources consultées et les points non vérifiés.

## 11. Prochaines étapes connues

1. Ajouter `SESSION_STATE.md` (mis à jour à chaque session) comme mémoire de travail.
2. Mesurer les coûts de réconciliation et de rendu sur des cas réels.
3. Porter les validations de conformité des backends dans le kit `ruo-test`.
4. Transformer les pistes de `docs/` en benchmarks CI à mesure que les milestones progressent.
5. Maintenir la règle "core ne importe aucun backend" lors de l'ajout de nouveaux backends.

## 12. Liens

- `README.md` : présentation, principes, installation, développement.
- `CONTRIBUTING.md` : installation, vérifications, branches, commits, style.
- `docs/guide.md` : guide de l'API actuelle.
- `docs/architecture.md` : architecture et invariants.
- `pyproject.toml` : configuration outils (ruff, mypy, pytest).

## 13. Méthode de travail : économe en tokens, précision d'abord

Comment un agent travaille sur ce projet dans une session, pour que le progrès soit réel, vérifié et peu coûteux en contexte.

**Lire borné, réfléchir une fois, éditer petit.**

- Commencer par lire `README.md`, `CONTRIBUTING.md` et cette section seulement. Ne pas relire des documents entiers, le graphe, ni des fichiers que le fichier d'état ne nomme pas.
- Localiser le code avec `grep -n` (numéros de ligne d'abord), puis lire l'intervalle exact (offset/limit). Jamais `cat` sur un gros fichier : `grep -m`, `sed -n 'a,bp'`, `tail -n 3` sur la sortie de commande.
- Avant d'éditer, énoncer l'hypothèse et l'étape concrète en une seule ligne. Plus petit changement qui satisfait la demande ; aucun test, doc, format ou refactor non demandé.
- Maintenir la sortie des outils de la session courte : rediriger les builds/tests vers `tail`, compter au lieu de déverser (`grep -c`), et ne jamais relancer une vérification qui passe "pour voir".

**Vérifier du moins cher au plus cher, ne revendiquer que ce qui a tourné.**

- Ordre par changement : `uv run ruff check .` → `uv run ruff format --check .` → `uv run mypy packages tests scripts` → `uv run pytest` → scénario QA/écran uniquement si le comportement affiché a changé.
- Les longs runs vont en arrière-plan ; utiliser le résultat à la notification.
- Quand un fix échoue, instrumenter minimalement, lire la preuve, retirer l'instrumentation avant de committer.

**Committer atomiquement, laisser l'arbre propre.**

- Une fonction/étape = un commit : code + mise à jour des docs ensemble, après fmt + tests + mypy verts ; puis `git pull --ff-only`, `git push`. Pas de commit sur rouge, pas de commit scratch.
- Scratch uniquement sous `tmp/<tâche>/` (gitignoré, nettoyé avant la fin de session : `rm -rf tmp/<tâche>` après avoir vérifié que le `realpath` est à l'intérieur du projet). Jamais `/tmp`.
- Sous-agents : uniquement pour des audits parallèles bornés (ex. "lister les lacunes ouvertes", ≤ 15 lignes en retour). Jamais déléguer le chemin de vérification critique, et jamais lancer un sous-agent pour refaire une lecture déjà faite.
- Barre de précision : avant de committer, re-vérifier les hunks de diff touchés — les contraintes de préservation de la demande tiennent encore, pas de traces de debug résiduelles, les marqueurs dans les scripts correspondent à la sortie du noyau, les counts dans les docs correspondent à `uv run pytest`.
