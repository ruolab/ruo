"""Internal navigation: router context, href handling, events and Link.

This package is a facade during the refactor: implementations still live in
``ruo.link``. ``ruo_router`` provides the router consumed through the context.
"""

from ruo.link import Link, NavigationEvent, RouterContext, RouterLike, useRouter

__all__ = ["Link", "NavigationEvent", "RouterContext", "RouterLike", "useRouter"]
