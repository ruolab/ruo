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
    layout,
    matchRoute,
    scanApp,
    scanRoutes,
    screen,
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
    "layout",
    "matchRoute",
    "normalizePath",
    "scanApp",
    "scanRoutes",
    "screen",
    "splitPath",
    "usePathname",
    "useRouter",
]
