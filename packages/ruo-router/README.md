# ruo-router

File-based router for Ruo applications.

```python
from ruo import Root, useRouter
from ruo_router import Router, RouterView, scanApp

scanned = scanApp("app")
router = Router(scanned.routes, notFound=scanned.notfound, errors=scanned.errors)
root.render(RouterView(router=router))  # or el(RouterView, router=router)
```

Screens read the router with `useRouter()` (exported by `ruo`); it is never
passed as a prop. `Link` and `useRouter` get it from the `RouterView` context.

Files under `app/` become routes:

| File                      | URL         |
| ------------------------- | ----------- |
| `app/index.py`            | `/`         |
| `app/about.py`            | `/about`    |
| `app/blog/index.py`       | `/blog`     |
| `app/blog/[id].py`        | `/blog/:id` |
| `app/blog/[...rest].py`    | `/blog/*rest` |
| `app/(tabs)/home.py`       | `/home`     |

`layout.py` wraps its directory (and subdirectories). These special files are
inherited like layouts and never become routes:

| File           | Exposed as            |
| -------------- | --------------------- |
| `loading.py`   | `Route.loading`       |
| `error.py`     | `Route.error`         |
| `errors.py`    | `RoutedApp.errors`    |
| `notfound.py`  | `Router(notFound=...)` |

### Which component in a `.py` file is rendered?

There is no naming convention:

- a component marked with `@screen` (or `@layout` in `layout.py`) is used;
- otherwise, the file's only public callable is used;
- otherwise (none, or several unmarked ones) it raises a `ValueError`.

```python
from ruo import Text
from ruo_router import screen


@screen
def Whatever(params):
    return Text(children=["hello"])
```

Callables imported by the module (`View`, `useState`…) never count as the
screen. Only `.py` files are scanned; `_`-prefixed and `.`-prefixed files are
skipped.

Navigation: `router.push("/blog/7")`, `router.replace(...)`, `router.back()`.
JSX route files are supported whenever the `ruo-lang` import hook is installed.
