from collections.abc import Callable
from typing import Any

def layout(
    root: Any, width: float, height: float, measure: Callable[..., Any], ctx: tuple[Any, ...]
) -> bool: ...
def layout_subtree(
    root: Any,
    measure: Callable[..., Any],
    ctx: tuple[Any, ...],
    natural: bool = False,
    reuse_clean: bool = False,
    viewport: tuple[float, float] | None = None,
) -> tuple[float, float] | None: ...
def stats() -> tuple[int, int]: ...
def fallback_reasons() -> dict[str, int]: ...
def layout_instances(
    instance: Any,
    root_style: Callable[..., Any],
    adjust_top: Callable[..., Any],
    width: float,
    height: float,
    measure: Callable[..., Any],
    ctx: tuple[Any, ...],
    helpers: tuple[Any, ...],
    sent: dict[int, tuple[Any, Any]],
) -> tuple[list[tuple[Any, Any]], dict[int, tuple[Any, Any]], float, float] | None: ...
