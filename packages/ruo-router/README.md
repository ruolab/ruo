# ruo-router

File-based router for Ruo applications.

```python
from ruo.element import el
from ruo_router import Router, RouterView, scanRoutes

router = Router(scanRoutes("app"))
root.render(el(RouterView, router=router))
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
`params`. A `layout.py` file wraps its directory in a `Layout` component that
receives `children` and `router`.

### Which component in a `.py` file is rendered?

Ruo does not render every component defined in a file. It looks for one named
entry component:

- **Route file:** `Screen`, or `default` if `Screen` is absent. `Screen` wins
  when both names are defined.
- **Layout file:** `Layout`, or `default` if `Layout` is absent. `Layout` wins
  when both names are defined.

Other components can be called by `Screen` / `Layout`, defined in the same file,
or placed in `_`-prefixed helper modules or outside `app/`. Component order and
additional names do not matter. A route or layout file without its named entry
component raises a `ValueError`; Ruo never picks an arbitrary first component.

Only `.py` files are scanned. `layout.py` is reserved for layout and is not a
route. `_`-prefixed and `.`-prefixed files are skipped. Every other `.py` file
under `app/`, including helper modules, must define `Screen` or `default` unless
it is renamed with a leading `_`, or moved outside `app/`.

Navigation: `router.push("/blog/7")`, `router.replace(...)`, `router.back()`.
JSX route files are supported whenever the `ruo-lang` import hook is installed.

### Parallel routes

A directory named `@slot` creates a named slot without adding a URL segment.
The shared parent `layout.py` receives the slot under its name. A slot can have
its own `index.py`, static or dynamic routes, route groups, nested routes,
`layout.py`, and `default.py` fallback:

```text
app/
├── layout.py               # receives `children`, `team`, `analytics`
├── members/[id].py
├── @team/
│   ├── members/[id].py     # rendered in `team`
│   └── default.py          # used when no other `team` route matches
└── @analytics/
    └── members/[id].py     # rendered in `analytics`
```

Slot screens receive `router` and `params`, match independently for their slot,
and are not rendered unless the parent layout accepts / renders the named prop.
Use `@slot` for parallel content, not as a URL named `@slot`. `children`,
`router`, and `key` are reserved slot names. The names `Screen`, `Layout`, and
`default` for components remain unchanged.

### Route intersections / conflicts

`findRouteIntersections(routes)` reports pairs of patterns in the same slot that
can match at least one common concrete URL:

```python
from ruo_router import findRouteIntersections, scanRoutes

for intersection in findRouteIntersections(scanRoutes("app")):
    print(intersection.first.pattern)
    print(intersection.second.pattern)
    print(intersection.example)  # e.g. /blog/new
    print(intersection.winner.pattern)  # current matching winner for `example`
```

An intersection is not automatically an error: `matchRoute` resolves overlaps
with **static > dynamic > catch-all** precedence, keeping input order for
ties. `winner` shows which route currently wins on `example`. Conflicts across
parallel slots are independent. `default.py` fallbacks are not URL patterns.
Route scanning does not reject intersecting patterns.

### Link

`Link` follows the Next.js model: it is the only navigation component, and
`href` accepts both internal and external destinations.

```python
from ruo import Link

Link(href="/users", children="Users")  # router.push
Link(href="/users", replace=True, children="Users")  # router.replace
Link(href="https://example.com", children="Website")  # forwarded / opened
Link(href={"pathname": "/users", "query": {"id": 7}, "hash": "top"}, children="User")
```

Supported `href` values:

- **Internal** (a path used by `Router`): `/users`, relative paths, `?page=2`,
  `#section`, and URL objects with `pathname` + `query` / `search` + `hash` /
  `fragment`.
- **External / protocol URLs** (not passed to `Router`): `http`, `https`,
  `http+unix`, `https+unix`, `ftp`, `ftps`, `ws`, `wss`, `file`, `data`, `blob`,
  `filesystem`, `mailto`, `tel`, `sms`, `callto`, `webcal`, `feed`, `xmpp`,
  `irc`, `ircs`, `news`, `nntp`, `gopher`, `magnet`, `geo`, `urn`, `about`,
  `view-source`, `chrome`, `chrome-extension`, `moz-extension`,
  `safari-extension`, `javascript`, `vbscript`, `web+custom`, protocol-relative
  `//host/path`, and any other scheme. There is no scheme whitelist in the
  component API.
- External links are opened through the platform URI handler when available;
  custom schemes remain forwarded on the `Link` node.

Props mirror Next.js where implemented: `href`, `replace`, `scroll`, `prefetch`,
`onNavigate`, plus web props `target`, `rel`, `download`, `disabled`,
`onPress`, `className`, `id`, `style`, and any other host prop. `onNavigate`
receives a cancelable `NavigationEvent`; `preventDefault()` stops navigation.
`scroll` and `prefetch` are accepted but scroll restoration and prefetching are
not implemented yet. `useRouter()` returns the router provided by `RouterView`.

There is a single `Link` component, exported by `ruo`: `ruo_router` only
re-exports the same object for convenience (`ruo_router.Link is ruo.Link`). The
rendered host node keeps its web-like meaning. On the GSk backend a host `Link`
with an `href` but no `onPress` opens that URI; `ruo.Link` installs an `onPress`
handler when a router is available, so internal hrefs never fall through to the
system URI opener.

### Modern router roadmap

Implemented: `Link` + `useRouter` + `RouterContext`, named parallel routes +
`default`, route intersections, static / dynamic / catch-all matching, route
groups, nested layouts, optional entry component names `Screen` / `default`,
`Layout` / `default`, programmatic `push`, `replace`, `back`, and route params.
`layout.py`, not `_layout.py`, is the layout convention.

Still to add, in priority order:

1. **Matching:** optional catch-all `[[...rest]]`, query / `searchParams`, URL
   decoding, typed routes + inferred params, stricter conflict diagnostics,
   not-found matching, optional route `hash`, trailing-slash policy.
2. **Rendering:** route-level `loading`, `error`, `not-found`, `template`;
   `Suspense` + `ErrorBoundary` per route and per slot; independently pending
   slots; `notFound`, `redirect`, route resets; proper
   scroll restoration; view transitions; route-level code splitting + Fast
   Refresh preservation.
3. **Navigation:** `forward`, `navigate`, `reload`, `prefetch`, relative
   navigation, history controls, blockers, scroll restoration, query patching;
   `useParams`, `useSearchParams`, `useMatch`, `useLocation`; fully wired
   `scroll` / `prefetch`, and `Link` prefetch on visibility / hover.
4. **Interception:** Next.js-style intercepting routes `(.)`, `(..)`,
   `(..)(..)`, `(...)`, masked URLs, modal + full-page rendering, and
   soft-vs-hard navigation; keep `@slot` + `default` foundations first.
5. **Data / apps:** route handlers, metadata, server rendering / static
   generation / revalidation, server components + actions, middleware / proxy,
   caching + streaming, async routes, web + native deep links, native screens;
   platform-specific route conventions. These require renderer + runtime
   design, not just route discovery.

Part of [Ruo](https://github.com/ruolab/ruo). MIT licensed.
