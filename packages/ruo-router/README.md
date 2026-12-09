# ruo-router

File-based router for Ruo applications.

```python
from ruo_router import Router, RouterView, scanRoutes

router = Router(scanRoutes("app"))
root.render(RouterView(router=router))
```

Files under `app/` become routes:

| File                      | URL         |
| ------------------------- | ----------- |
| `app/index.py`            | `/`         |
| `app/about.py`            | `/about`    |
| `app/blog/index.py`       | `/blog`     |
| `app/blog/[id].py`        | `/blog/:id` |
| `app/blog/[...rest].py`   | `/blog/*rest` |
| `app/(tabs)/home.py`      | `/home`     |

A screen file defines a `Screen` component that receives `router` and
`params`. A `_layout.py` file wraps its directory in a `Layout` component that
receives `children` and `router`.

Navigation: `router.push("/blog/7")`, `router.replace(...)`, `router.back()`.
JSX route files are supported whenever the `ruo-lang` import hook is installed.

Part of [Ruo](https://github.com/ruolab/ruo). MIT licensed.
