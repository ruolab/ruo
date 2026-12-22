# ruo-toga

Toga backend for Ruo, the cross-platform UI framework for Python.

Install the backend with its extra:

```bash
pip install "ruo-toga[toga]"
```

## Usage

```python
from ruo_toga import run

run(appElement, title="My app", size=(390, 844))
```

`TogaBackend` implements the `HostConfig` protocol: `View` maps to a Toga
`Box`, `Text` to a `Box` wrapping a `Label` (so nested text works), `Input`
and `Image` to their Toga widgets. `onPress` is wired to a click gesture on
the native widget.

## Known limitations

- Toga owns widget placement: frames from the Ruo layout engine feed the
  `flex-wrap` and `grid` line grouping, and exact positioning waits for the
  Skia renderer.
- Toga 0.6 has no padding style: a box's padding is added to its children's
  margins (cross axis for all, start and end for the first and last child),
  so an empty box with padding has no size.
- `clip-path` cannot be expressed on GTK: its CSS parser rejects the
  property. `circle()` and `ellipse()` are approximated with a 50%
  border radius; `inset()` and `polygon()` are not approximated (no faithful
  equivalent without a custom Gtk.Widget snapshot mask - a GTK platform
  limitation, accepted as web-only).
- `position: absolute/fixed` are not mapped onto Toga widgets yet.
- On Linux, Toga uses GTK3 by default; set `TOGA_GTK=4` to run on GTK4.

## What is emulated

- `justify-content`: `space-between/around/evenly` via expanding spacers
  (GTK distributes extra space equally among expanding children).
- `flex-wrap` and `grid`: children are grouped into one `Box` per line/row
  from the engine's frames; grid cells take their Pack size from the frames.
- `box-shadow`, gradients (`background-image`), `transform`, `filter` and
  `text-shadow` through GTK's CSS (GTK4 supports them).

Part of [Ruo](https://github.com/ruolab/ruo). MIT licensed.
