# WhatsApp pour Ruo

Une interface WhatsApp complète (discussions, conversation, statuts, appels,
paramètres) construite avec [Ruo](https://github.com/ruolab/ruo), responsive
mobile web et desktop.

## Développer

Depuis ce dossier, avec l'environnement du dépôt Ruo :

```bash
../../.venv/bin/ruo start --backend web   # aperçu web, recharge à chaque changement
../../.venv/bin/ruo start                # fenêtre native (GSK/Toga)
../../.venv/bin/python -m pytest         # tests
```

Le backend web sert sur `http://127.0.0.1:8000/` (`PORT` pour changer).

## Structure

- `src/app/index.py` : liste des discussions (+ panneau vide sur grand écran)
- `src/app/chat/[id].py` : une conversation, ouverte par `/chat/:id`
- `src/app/status.py`, `calls.py`, `settings.py` : les autres sections
- `src/app/layout.py` : la coquille responsive (rail desktop, onglets mobile)
- `src/components/` : `ChatList`, `Conversation`, `MessageBubble`, `Composer`,
  `NavRail`, `MobileHeader`, `StatusPanel`, `CallsPanel`, `SettingsPanel`,
  `Avatar`, `Toggle`, `Icons` (icônes SVG dessinées avec les primitives Ruo)
- `src/data/chats.py` : données d'exemple et petit store en mémoire
- `src/global.css` : thème WhatsApp (couleurs, bulles, responsive)
- `src/tests/` : tests de structure rendue (`uv run pytest`)
- `public/` : fichiers statiques servis tels quels (`/favicon.svg`)

## Comportements

- Responsive : rail latéral + liste + conversation sur grand écran ; onglets,
  liste plein écran et conversation avec retour sur mobile.
- Recherche et filtres (`Tout`, `Non lus`, `Groupes`) sur la liste.
- Envoi de messages (bouton ou Entrée), badge non lu remis à zéro à
  l'ouverture d'une discussion, mise à jour de l'aperçu dans la liste.
- Statuts avec visionneuse, journal d'appels avec détails, paramètres avec
  interrupteurs.

Les données sont fictives et vivent en mémoire : rien n'est envoyé.
