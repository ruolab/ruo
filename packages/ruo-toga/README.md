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

- Toga owns widget placement: frames from the Ruo layout engine are ignored
  for now, and exact positioning waits for the Skia renderer.
- Toga 0.6 has no padding style: a box's padding is added to its children's
  margins (cross axis for all, start and end for the first and last child),
  so an empty box with padding has no size.
- `position: absolute/fixed`, `borderRadius`, `backdropBlur` and `boxShadow`
  are not mapped yet.
- On Linux, Toga uses GTK3 by default; set `TOGA_GTK=4` to run on GTK4.

Part of [Ruo](https://github.com/ruolab/ruo). MIT licensed.
