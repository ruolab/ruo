"""File-based router for Ruo applications."""

from ruo.link import Link, NavigationEvent, RouterContext, RouterLike, useRouter
from ruo_router.router import Router, normalizePath
from ruo_router.routes import (
    Match,
    Route,
    RoutedApp,
    RouteIntersection,
    Segment,
    findRouteIntersections,
    matchRoute,
    scanApp,
    scanRoutes,
    splitPath,
)
from ruo_router.view import RouterView, usePathname

__all__ = [
    "Link",
    "Match",
    "NavigationEvent",
    "Route",
    "RouteIntersection",
    "RoutedApp",
    "Router",
    "RouterContext",
    "RouterLike",
    "RouterView",
    "Segment",
    "findRouteIntersections",
    "matchRoute",
    "normalizePath",
    "scanApp",
    "scanRoutes",
    "splitPath",
    "usePathname",
    "useRouter",
]
