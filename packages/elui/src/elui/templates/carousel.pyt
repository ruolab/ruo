"""Carousel primitive, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, View
from component.ui.button import Button
from component.ui.icons import ChevronLeft, ChevronRight
from utils.cn import cn
from utils.renderChildren import renderChildren


def Carousel(
    items: list[Any] | None = None,
    index: int = 0,
    onChange: Callable[[int], None] | None = None,
    loop: bool = True,
    showControls: bool = True,
    showDots: bool = True,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A controlled carousel showing one slide at a time."""
    entries = items or []
    if variant == "arrows":
        showDots = False
    elif variant == "dots":
        showControls = False
    count = len(entries)
    current = index
    if current < 0:
        current = 0
    if count and current >= count:
        current = count - 1

    def go(target: int) -> None:
        if onChange is None or count == 0:
            return
        if loop:
            target = target % count
        elif target < 0 or target >= count:
            return
        onChange(target)

    slides: list[Element] = []
    if count:
        slides.append(
            <View key={current} className="flex flex-1 items-center justify-center">
                {renderChildren(entries[current])}
            </View>
        )

    controls: list[Element] = []
    if showControls and count > 1:
        controls = [
            <Button key="previous" variant="outline" size="icon-sm" onPress={lambda: go(current - 1)}>
                <ChevronLeft size={16} />
            </Button>,
            <Button key="next" variant="outline" size="icon-sm" onPress={lambda: go(current + 1)}>
                <ChevronRight size={16} />
            </Button>,
        ]

    dots: list[Element] = []
    if showDots and count > 1:
        for dot in range(count):
            dots.append(
                <View
                    key={dot}
                    onPress={lambda target=dot: go(target)}
                    className={cn(
                        "h-1.5 w-1.5 rounded-full",
                        dot == current and "bg-primary" or "bg-muted",
                    )}
                />
            )

    return (
        <View className={cn("flex flex-col gap-2", className)}>
            <View className="flex flex-row items-center gap-2 overflow-hidden">
                {controls[:1]}
                {slides}
                {controls[1:]}
            </View>
            <View className="flex flex-row justify-center gap-1">{dots}</View>
        </View>
    )
