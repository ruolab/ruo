"""Codicon-style icons drawn with Ruo's SVG primitives."""

from __future__ import annotations

from ruo.svg import Circle, Line, Path, Polygon, Polyline, Rect, Svg

# A 16x16 grid, stroked by the parent <Svg>; filled dots set fill explicitly.
SHAPES: dict[str, list] = {
    "files": [
        <Path d="M5 2h5l3 3v9H5z" />,
        <Path d="M10 2v3h3" />,
        <Path d="M3 5v9h8" />,
    ],
    "search": [
        <Circle cx={6.5} cy={6.5} r={4} />,
        <Line x1={9.5} y1={9.5} x2={14} y2={14} />,
    ],
    "git": [
        <Circle cx={5} cy={3} r={1.8} />,
        <Circle cx={5} cy={13} r={1.8} />,
        <Circle cx={11} cy={7} r={1.8} />,
        <Line x1={5} y1={4.8} x2={5} y2={11.2} />,
        <Path d="M11 8.8c0 2.2-6 1.2-6 3.4" />,
    ],
    "run": [<Polygon points="5,3 13,8 5,13" />],
    "extensions": [
        <Rect x={2} y={2} width={5} height={5} rx={1} />,
        <Rect x={9} y={2} width={5} height={5} rx={1} />,
        <Rect x={2} y={9} width={5} height={5} rx={1} />,
        <Rect x={9} y={9} width={5} height={5} rx={1} />,
    ],
    "settings": [
        <Circle cx={8} cy={8} r={2.2} />,
        <Path
            d={
                "M8 1.5v3M8 11.5v3M1.5 8h3M11.5 8h3"
                "M3.4 3.4l2.1 2.1M10.5 10.5l2.1 2.1M12.6 3.4l-2.1 2.1M5.5 10.5l-2.1 2.1"
            }
        />,
    ],
    "account": [
        <Circle cx={8} cy={5} r={2.6} />,
        <Path d="M3 14c0-3 2.4-4.8 5-4.8s5 1.8 5 4.8" />,
    ],
    "chevronRight": [<Polyline points="6,3 11,8 6,13" />],
    "chevronDown": [<Polyline points="3,6 8,11 13,6" />],
    "close": [
        <Line x1={4} y1={4} x2={12} y2={12} />,
        <Line x1={12} y1={4} x2={4} y2={12} />,
    ],
    "terminal": [
        <Rect x={1.5} y={2.5} width={13} height={11} rx={1.5} />,
        <Polyline points="4,6 7,8.5 4,11" />,
        <Line x1={8.5} y1={11} x2={12} y2={11} />,
    ],
    "error": [
        <Circle cx={8} cy={8} r={6} />,
        <Line x1={8} y1={4.5} x2={8} y2={9} />,
        <Circle cx={8} cy={11.4} r={0.6} />,
    ],
    "warning": [
        <Path d="M8 2.2 14 13H2z" />,
        <Line x1={8} y1={6} x2={8} y2={9.5} />,
        <Line x1={8} y1={11} x2={8} y2={11.2} />,
    ],
    "bell": [
        <Path d="M4 11V7a4 4 0 0 1 8 0v4l1.3 2H2.7z" />,
        <Path d="M6.5 13a1.5 1.5 0 0 0 3 0" />,
    ],
    "plus": [
        <Line x1={8} y1={3} x2={8} y2={13} />,
        <Line x1={3} y1={8} x2={13} y2={8} />,
    ],
    "folder": [<Path d="M1.5 3.5h4.6l1.6 2h6.8v8H1.5z" />],
    "file": [
        <Path d="M4 1.5h5l3.5 3.5v9.5H4z" />,
        <Path d="M9 1.5V5h3.5" />,
    ],
    "dot": [<Circle cx={8} cy={8} r={3} />],
    "split": [
        <Rect x={2} y={2} width={12} height={12} rx={1.5} />,
        <Line x1={8} y1={2} x2={8} y2={14} />,
    ],
    "more": [
        <Circle cx={3.5} cy={8} r={0.9} />,
        <Circle cx={8} cy={8} r={0.9} />,
        <Circle cx={12.5} cy={8} r={0.9} />,
    ],
    "save": [
        <Path d="M2.5 2.5h8.5L13.5 5v8.5h-11z" />,
        <Rect x={5} y={2.5} width={4.5} height={3.5} />,
        <Rect x={4.5} y={9} width={7} height={4.5} />,
    ],
    "debug": [
        <Circle cx={8} cy={9} r={3.6} />,
        <Path
            d={
                "M8 2.5v2.9M4.4 9H1.8M14.2 9h-2.6M5 5.2 3.4 3.6"
                "M11 5.2l1.6-1.6M4.6 12l-1.8 1.8M11.4 12l1.8 1.8"
            }
        />,
    ],
    "lightbulb": [
        <Path d="M5.5 10.5a4 4 0 1 1 5 0L10 12H6z" />,
        <Line x1={6.3} y1={13.6} x2={9.7} y2={13.6} />,
    ],
}


def Icon(name: str, size: int = 16, color: str = "#CCCCCC"):
    """One icon of the set, tinted *color*."""
    shapes = SHAPES.get(name, SHAPES["file"])
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 16 16"
            fill="none"
            stroke={color}
            strokeWidth={1.2}
            strokeLinecap="round"
            strokeLinejoin="round"
        >
            {shapes}
        </Svg>
    )
