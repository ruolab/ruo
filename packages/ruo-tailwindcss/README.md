# ruo-tailwindcss

The Tailwind CSS subset Ruo can render. A stylesheet gets it with:

```css
@import "tailwindcss";
```

Ruo expands the import itself (no build step), and the Python API is
available too:

```python
from ruo_tailwindcss import css

sheet = stylesheetFromCss(css(["w-[120px]"]))
```
