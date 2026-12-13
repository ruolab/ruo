"""Chart primitives, shadcn/coss-style."""

from typing import Any

from ruo import Element, Text, View
from ruo.svg import Svg, SvgLine, SvgPolyline, SvgText
from utils.cn import cn
from utils.renderChildren import renderChildren


def ChartContainer(
    children: Any = None,
    height: int = 180,
    className: str = "",
) -> Element:
    return (
        <View
            className={cn("flex w-full flex-col gap-2", className)}
            style={{"height": height}}
        >
            {renderChildren(children)}
        </View>
    )


CHART_VARIANTS = {
    "default": "bg-primary",
    "success": "bg-success",
    "warning": "bg-warning",
    "destructive": "bg-destructive",
}

CHART_COLORS = {
    "default": "#18181B",
    "success": "#16A34A",
    "warning": "#D97706",
    "destructive": "#DC2626",
}


def BarChart(
    data: list[dict[str, Any]] | None = None,
    maximum: float | None = None,
    height: int = 140,
    color: str | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    """Vertical bars with labels; heights are plain pixel values."""
    entries = data or []
    values = [float(entry.get("value", 0)) for entry in entries]
    peak = maximum if maximum is not None else (max(values) if values else 0)
    bars: list[Element] = []
    for entry in entries:
        value = float(entry.get("value", 0))
        barHeight = 0.0 if peak <= 0 else (value / peak) * height
        bars.append(
            <View
                key={str(entry.get("label", ""))}
                className="flex flex-1 flex-col items-center justify-end gap-1"
            >
                <View
                    className={cn(
                        "w-full rounded-t-sm",
                        CHART_VARIANTS.get(variant, CHART_VARIANTS["default"]),
                    )}
                    style={{"height": barHeight, "backgroundColor": color} if color else {"height": barHeight}}
                />
                <Text className="text-xs text-muted-foreground">
                    {str(entry.get("label", ""))}
                </Text>
            </View>
        )
    return (
        <View className={cn("flex flex-row items-end gap-2", className)}>
            {bars}
        </View>
    )


def LineChart(
    data: list[dict[str, Any]] | None = None,
    width: int = 240,
    height: int = 120,
    color: str | None = None,
    variant: str = "default",
    showGrid: bool = False,
    showAxis: bool = False,
    showLabels: bool = False,
    className: str = "",
) -> Element:
    """A polyline chart drawn with Ruo's SVG primitives."""
    entries = data or []
    values = [float(entry.get("value", 0)) for entry in entries]
    peak = max(values) if values else 0
    points: list[str] = []
    count = len(values)
    for index, value in enumerate(values):
        x = 0.0 if count <= 1 else width * index / (count - 1)
        y = height if peak <= 0 else height - (value / peak) * height
        points.append(f"{x:.1f},{y:.1f}")
    decorations: list[Element] = []
    if showGrid:
        for step in range(5):
            y = height * step / 4
            decorations.append(
                <SvgLine
                    x1={0}
                    y1={y}
                    x2={width}
                    y2={y}
                    stroke="currentColor"
                    opacity={0.15}
                />
            )
            if showAxis:
                decorations.append(
                    <SvgText x={2} y={y - 2} fill="currentColor" fontSize={9}>
                        {f"{peak * (4 - step) / 4:g}"}
                    </SvgText>
                )
    elif showAxis:
        decorations.append(
            <SvgText x={2} y={10} fill="currentColor" fontSize={9}>
                {f"{peak:g}"}
            </SvgText>
        )
        decorations.append(
            <SvgText x={2} y={height - 2} fill="currentColor" fontSize={9}>
                {"0"}
            </SvgText>
        )
    if showLabels:
        for index, entry in enumerate(entries):
            x = 0.0 if count <= 1 else width * index / (count - 1)
            decorations.append(
                <SvgText x={x} y={height - 1} fill="currentColor" fontSize={9}>
                    {str(entry.get("label", ""))}
                </SvgText>
            )
    return (
        <Svg
            width={width}
            height={height}
            viewBox={f"0 0 {width} {height}"}
            fill="none"
            stroke={color or CHART_COLORS.get(variant, CHART_COLORS["default"])}
            strokeWidth={2}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
        >
            {decorations}
            <SvgPolyline points={" ".join(points)} />
        </Svg>
    )


def ChartLegend(items: list[str] | None = None, className: str = "") -> Element:
    entries = items or []
    marks: list[Element] = []
    for item in entries:
        marks.append(
            <View key={item} className="flex flex-row items-center gap-1">
                <View className="h-2 w-2 rounded-full bg-primary" />
                <Text className="text-xs text-muted-foreground">{item}</Text>
            </View>
        )
    return <View className={cn("flex flex-row gap-3", className)}>{marks}</View>
