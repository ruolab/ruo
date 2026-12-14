# Icons and splash

All sources are SVG; export the raster sizes below where a platform needs them.

| Asset | Source | Exports |
|---|---|---|
| Web favicon | `favicon.svg` | 16, 32, 48 px (or keep the SVG: `<link rel="icon" type="image/svg+xml">`) |
| Web app icon | `logo.svg` | 192, 512 px (`manifest.json` icons) |
| Apple touch icon | `icon-desktop.svg` | 180 px (`apple-touch-icon`) |
| Android launcher | `icon-maskable.svg` | 192, 512 px, plus a maskable 512 px (80% safe zone) |
| Desktop app icon | `icon-desktop.svg` | 256, 512 px (`.desktop` `Icon=`, macOS `.icns`, Windows `.ico`); mark only, the OS draws the frame |
| Flash screen | `splash.svg` | per-window sizes, or drawn by `initial=` in `run()` |

The mark is a `#7C5CFF` rounded square with three white bars; the app background is `#09090B`.
