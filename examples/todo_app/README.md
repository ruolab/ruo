# todo_app

A [Ruo](https://github.com/ruolab/ruo) application.

## Develop

```bash
uv run ruo start                  # headless preview, reloads on change
uv run ruo start --backend toga   # native Toga window
```

## Structure

- `src/global.css`: theme tokens and the Tailwind-style utilities
- `src/app/index.py`: the dashboard screen
- `src/app/about.py`: a second screen
- `src/app/layout.py`: the responsive shell shared by every screen
- `src/components/`: `AppShell` (sidebar on desktop, bottom bar on mobile),
  `Sidebar`, `BottomNav`, `Card`
- `src/hooks/`: reusable hooks (`useToggle`)
- `src/utils/`: helpers (`cn`, navigation items)
- `src/tests/`: rendered-structure tests (`uv run pytest`)
- `public/`: static files served as-is by the web backend (`/favicon.svg`)
