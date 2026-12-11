"""Small vector `Canvas` + minimal 3D `Scene` primitives rendered as inline SVG."""

from __future__ import annotations

import dataclasses
import html
import math
from collections.abc import Mapping, Sequence
from typing import Any

from ruo.element import Element, component
from ruo.style import Style

__all__ = [
    "Canvas",
    "CanvasCommand",
    "Scene",
    "renderCanvasSvg",
    "renderSceneSvg",
]

CanvasCommand = Mapping[str, Any]


def _get(command: CanvasCommand, name: str, default: Any = None) -> Any:
    return command.get(name, default)


def _num(command: CanvasCommand, name: str, default: float = 0.0) -> float:
    try:
        return float(_get(command, name, default))
    except (TypeError, ValueError):
        return default


def _attr(name: str, value: Any) -> str:
    if value is None or value is False:
        return ""
    rendered = "true" if value is True else str(value)
    return f' {name}="{html.escape(rendered, quote=True)}"'


def _paint(command: CanvasCommand, *, line: bool = False) -> str:
    fill = _get(command, "fill", "none" if line else "black")
    stroke = _get(command, "stroke", _get(command, "fill", "black") if line else None)
    strokeWidth = _get(command, "strokeWidth", _get(command, "stroke-width", 1))
    output = _attr("fill", fill) + _attr("stroke", stroke)
    if stroke is not None:
        output += _attr("stroke-width", strokeWidth)
    output += _attr("opacity", _get(command, "opacity"))
    return output


def _points(value: Any) -> str:
    if isinstance(value, str):
        return value
    rendered: list[str] = []
    for point in value or []:
        if isinstance(point, Sequence) and len(point) >= 2:
            rendered.append(f"{float(point[0]):g},{float(point[1]):g}")
        elif isinstance(point, Mapping):
            rendered.append(f"{_num(point, 'x'):g},{_num(point, 'y'):g}")
    return " ".join(rendered)


def _renderCommand(command: CanvasCommand) -> str:
    kind = str(_get(command, "kind", _get(command, "type", ""))).strip()
    normalized = kind.replace("-", "").replace("_", "").lower()
    if normalized in {"group", "g"}:
        children = _get(command, "children", _get(command, "commands", []))
        inner = "".join(
            _renderCommand(child) for child in children or [] if isinstance(child, Mapping)
        )
        return f"<g{_paint(command)}>{inner}</g>"
    if normalized == "rect":
        return "".join(
            [
                "<rect",
                _attr("x", _get(command, "x", 0)),
                _attr("y", _get(command, "y", 0)),
                _attr("width", _get(command, "width", 0)),
                _attr("height", _get(command, "height", 0)),
                _attr("rx", _get(command, "rx", _get(command, "radius"))),
                _attr("ry", _get(command, "ry")),
                _paint(command),
                " />",
            ]
        )
    if normalized in {"roundedrect", "roundrect"}:
        radius = _get(command, "radius", _get(command, "rx", 0))
        return _renderCommand(
            {
                **command,
                "kind": "rect",
                "rx": radius,
                "ry": _get(command, "ry", radius),
            }
        )
    if normalized == "circle":
        return (
            f"<circle{_attr('cx', _get(command, 'cx', _get(command, 'x', 0)))}"
            f"{_attr('cy', _get(command, 'cy', _get(command, 'y', 0)))}"
            f"{_attr('r', _get(command, 'r', _get(command, 'radius', 0)))}{_paint(command)} />"
        )
    if normalized == "ellipse":
        return "".join(
            [
                "<ellipse",
                _attr("cx", _get(command, "cx", _get(command, "x", 0))),
                _attr("cy", _get(command, "cy", _get(command, "y", 0))),
                _attr(
                    "rx", _get(command, "rx", _get(command, "radiusX", _get(command, "radius", 0)))
                ),
                _attr(
                    "ry", _get(command, "ry", _get(command, "radiusY", _get(command, "radius", 0)))
                ),
                _paint(command),
                " />",
            ]
        )
    if normalized == "line":
        strokeWidth = _get(command, "strokeWidth", _get(command, "stroke-width", 1))
        return "".join(
            [
                "<line",
                _attr("x1", _get(command, "x1", _get(command, "x", 0))),
                _attr("y1", _get(command, "y1", _get(command, "y", 0))),
                _attr("x2", _get(command, "x2", _get(command, "x1", _get(command, "x", 0)))),
                _attr("y2", _get(command, "y2", _get(command, "y1", _get(command, "y", 0)))),
                _attr("stroke", _get(command, "stroke", _get(command, "fill", "black"))),
                _attr("stroke-width", strokeWidth),
                _attr("opacity", _get(command, "opacity")),
                " />",
            ]
        )
    if normalized in {"path", "fill", "stroke"}:
        data = _get(command, "d", _get(command, "path", _get(command, "data", "")))
        return f"<path{_attr('d', data)}{_paint(command, line=normalized == 'stroke')} />"
    if normalized in {"polygon", "polyline"}:
        points = _points(_get(command, "points", []))
        tag = normalized
        return f"<{tag}{_attr('points', points)}{_paint(command)} />"
    if normalized == "text":
        content = _get(command, "text", _get(command, "value", _get(command, "children", "")))
        content = str(content)
        return (
            f"<text{_attr('x', _get(command, 'x', 0))}{_attr('y', _get(command, 'y', 0))}"
            f"{_attr('font-size', _get(command, 'fontSize', _get(command, 'font-size', 16)))}"
            f"{_attr('text-anchor', _get(command, 'textAnchor', _get(command, 'anchor')))}"
            f"{_paint(command)}>{html.escape(content)}</text>"
        )
    if normalized == "image":
        return "".join(
            [
                "<image",
                _attr("x", _get(command, "x", 0)),
                _attr("y", _get(command, "y", 0)),
                _attr("width", _get(command, "width", 0)),
                _attr("height", _get(command, "height", 0)),
                _attr("href", _get(command, "href", _get(command, "src"))),
                " />",
            ]
        )
    return ""


def renderCanvasSvg(
    commands: Sequence[CanvasCommand] | None = None,
    *,
    width: float | int = 300,
    height: float | int = 150,
    background: str | None = None,
    viewBox: str | None = None,
) -> str:
    """Render supported vector commands to inline SVG."""
    body: list[str] = []
    if background:
        body.append(
            f'<rect x="0" y="0" width="{html.escape(str(width))}" '
            f'height="{html.escape(str(height))}" fill="{html.escape(background, quote=True)}" />'
        )
    body.extend(_renderCommand(command) for command in commands or [])
    viewBoxAttr = _attr("viewBox", viewBox or f"0 0 {width} {height}")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg"{_attr("width", width)}{_attr("height", height)}'
        f"{viewBoxAttr}>{''.join(body)}</svg>"
    )


def _style(style: Any, width: float | int, height: float | int) -> Any:
    if style is None:
        return {"width": width, "height": height}
    if isinstance(style, Style):
        return dataclasses.replace(
            style,
            width=style.width if style.width is not None else width,
            height=style.height if style.height is not None else height,
        )
    if isinstance(style, Mapping):
        merged = {"width": width, "height": height, **style}
        return merged
    return style


@component
def Canvas(
    commands: Sequence[CanvasCommand] | None = None,
    width: float | int = 300,
    height: float | int = 150,
    background: str | None = None,
    viewBox: str | None = None,
    style: Any = None,
    className: str = "",
    **props: Any,
) -> Element:
    """Render supported vector drawing commands inside a `Canvas` primitive."""
    from ruo import Image

    return Image(
        src=renderCanvasSvg(
            commands,
            width=width,
            height=height,
            background=background,
            viewBox=viewBox,
        ),
        style=_style(style, width, height),
        className=className,
        **props,
    )


# -- minimal 3D ---------------------------------------------------------------

Vec3 = list[float]


def _vec3(value: Any, default: tuple[float, float, float] = (0.0, 0.0, 0.0)) -> Vec3:
    if isinstance(value, (int, float)):
        scalar = float(value)
        return [scalar, scalar, scalar]
    if isinstance(value, Sequence) and not isinstance(value, str) and len(value) >= 3:
        return [float(value[0]), float(value[1]), float(value[2])]
    return list(default)


def _add(a: Vec3, b: Vec3) -> Vec3:
    return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]


def _sub(a: Vec3, b: Vec3) -> Vec3:
    return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]


def _mul(a: Vec3, amount: float) -> Vec3:
    return [a[0] * amount, a[1] * amount, a[2] * amount]


def _dot(a: Vec3, b: Vec3) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _norm(a: Vec3) -> Vec3:
    return _mul(a, 1.0 / math.sqrt(max(_dot(a, a), 1e-12)))


def _cross(a: Vec3, b: Vec3) -> Vec3:
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _rotate(point: Vec3, rotation: Any) -> Vec3:
    angles = _vec3(rotation)
    rx, ry, rz = [math.radians(value) for value in angles]
    x, y, z = point
    cosX, sinX = math.cos(rx), math.sin(rx)
    cosY, sinY = math.cos(ry), math.sin(ry)
    cosZ, sinZ = math.cos(rz), math.sin(rz)
    y, z = y * cosX - z * sinX, y * sinX + z * cosX
    x, z = x * cosY + z * sinY, -x * sinY + z * cosY
    x, y = x * cosZ - y * sinZ, x * sinZ + y * cosZ
    return [x, y, z]


def _shade(color: str, amount: float) -> str:
    value = color.lstrip("#")
    if len(value) == 3:
        value = "".join(char * 2 for char in value)
    if len(value) != 6:
        return color
    try:
        channels = [int(value[index : index + 2], 16) for index in (0, 2, 4)]
    except ValueError:
        return color
    shaded = [max(0, min(255, round(channel * amount))) for channel in channels]
    return "#" + "".join(f"{channel:02X}" for channel in shaded)


Triangle = tuple[Vec3, Vec3, Vec3, str]


def _objectTransform(obj: Mapping[str, Any]) -> Any:
    position = _vec3(obj.get("position", obj.get("translation", [0, 0, 0])))
    rotation = obj.get("rotation", [0, 0, 0])
    size = obj.get("size", 1.0)
    sizeVec = _vec3(size, (1.0, 1.0, 1.0)) if isinstance(size, Sequence) else [float(size)] * 3
    scaleVec = _vec3(obj.get("scale", [1, 1, 1]), (1.0, 1.0, 1.0))
    factors = [sizeVec[i] * scaleVec[i] for i in range(3)]

    def transform(vertex: Vec3) -> Vec3:
        return _add(_rotate([vertex[i] * factors[i] for i in range(3)], rotation), position)

    return transform


def _meshTriangles(
    obj: Mapping[str, Any], vertices: Sequence[Vec3], faces: Sequence[Sequence[int]], color: str
) -> list[Triangle]:
    transform = _objectTransform(obj)
    triangles: list[Triangle] = []
    for face in faces:
        if len(face) < 3:
            continue
        try:
            a, b, c = int(face[0]), int(face[1]), int(face[2])
            triangles.append(
                (transform(vertices[a]), transform(vertices[b]), transform(vertices[c]), color)
            )
        except (IndexError, TypeError, ValueError):
            continue
        if len(face) >= 4:
            try:
                d = int(face[3])
                triangles.append(
                    (transform(vertices[a]), transform(vertices[c]), transform(vertices[d]), color)
                )
            except (IndexError, TypeError, ValueError):
                pass
    return triangles


def _sphereMesh(segments: int = 12, rings: int = 8) -> tuple[list[Vec3], list[list[int]]]:
    segments = max(4, min(segments, 32))
    rings = max(3, min(rings, 24))
    vertices: list[Vec3] = []
    for ring in range(rings + 1):
        phi = math.pi * ring / rings
        for segment in range(segments):
            theta = 2 * math.pi * segment / segments
            vertices.append(
                [
                    math.sin(phi) * math.cos(theta) * 0.5,
                    math.cos(phi) * 0.5,
                    math.sin(phi) * math.sin(theta) * 0.5,
                ]
            )
    faces: list[list[int]] = []
    for ring in range(rings):
        for segment in range(segments):
            nextSegment = (segment + 1) % segments
            a = ring * segments + segment
            b = ring * segments + nextSegment
            c = (ring + 1) * segments + segment
            d = (ring + 1) * segments + nextSegment
            if ring == 0:
                faces.append([a, c, b])
            elif ring == rings - 1:
                faces.append([a, d, b])
            else:
                faces.extend([[a, c, b], [b, c, d]])
    return vertices, faces


def _trianglesForObject(obj: Mapping[str, Any]) -> list[Triangle]:
    kind = str(obj.get("kind", obj.get("type", "cube"))).lower()
    color = str(obj.get("color", obj.get("fill", "#F500ED")))
    if kind in {"triangle", "tri"}:
        rawVertices = obj.get("vertices", [[0, 1, 0], [-1, -1, 0], [1, -1, 0]])
        vertices = (
            [_vec3(vertex) for vertex in rawVertices] if isinstance(rawVertices, Sequence) else []
        )
        return _meshTriangles(obj, vertices, [[0, 1, 2]], color) if len(vertices) >= 3 else []
    if kind in {"mesh", "model"}:
        rawVertices = obj.get("vertices", [])
        rawFaces = obj.get("faces", [])
        vertices = (
            [_vec3(vertex) for vertex in rawVertices] if isinstance(rawVertices, Sequence) else []
        )
        faces = [
            list(map(int, face[:3]))
            for face in rawFaces
            if isinstance(face, Sequence) and len(face) >= 3
        ]
        # Preserve quads separately; `_meshTriangles` accepts 4-sided faces too.
        faces = [
            list(map(int, face))
            for face in rawFaces
            if isinstance(face, Sequence) and len(face) >= 3
        ]
        return _meshTriangles(obj, vertices, faces, color)
    if kind == "sphere":
        vertices, faces = _sphereMesh(
            int(obj.get("segments", 12)),
            int(obj.get("rings", 8)),
        )
        return _meshTriangles(obj, vertices, faces, color)
    if kind in {"line", "point"}:
        return []
    vertices = [
        [-0.5, -0.5, -0.5],
        [0.5, -0.5, -0.5],
        [0.5, 0.5, -0.5],
        [-0.5, 0.5, -0.5],
        [-0.5, -0.5, 0.5],
        [0.5, -0.5, 0.5],
        [0.5, 0.5, 0.5],
        [-0.5, 0.5, 0.5],
    ]
    faces = [
        [0, 1, 2, 3],
        [4, 5, 6, 7],
        [0, 1, 5, 4],
        [2, 3, 7, 6],
        [1, 2, 6, 5],
        [0, 3, 7, 4],
    ]
    return _meshTriangles(obj, vertices, faces, color)


def renderSceneSvg(
    objects: Sequence[Mapping[str, Any]] | None = None,
    *,
    width: float | int = 640,
    height: float | int = 360,
    background: str = "#09090B",
    rotation: Any = (0, 0, 0),
    camera: Mapping[str, Any] | None = None,
    lights: Sequence[Mapping[str, Any]] | None = None,
) -> str:
    """Render a painter-sorted minimal 3D scene to inline SVG."""
    widthNumber = float(width)
    heightNumber = float(height)
    cameraSettings = camera or {}
    cameraPosition = _vec3(cameraSettings.get("position", [0, 0, 5]), (0.0, 0.0, 5.0))
    distance = _num(
        cameraSettings,
        "distance",
        abs(cameraPosition[2]) or math.sqrt(max(_dot(cameraPosition, cameraPosition), 1.0)) or 5.0,
    )
    distance = max(distance, 0.1)
    sceneRotation = _vec3(rotation)
    sceneObjects = list(
        objects or [{"kind": "cube", "position": [0, 0, 0], "size": 1, "color": "#F500ED"}]
    )
    triangles: list[tuple[list[list[float]], str, float]] = []
    lines: list[tuple[list[float], list[float], str, float]] = []
    points: list[tuple[list[float], str, float]] = []
    lightSettings = (lights or [{"direction": [-0.4, 0.6, 1.0]}])[0]
    lightDirection = _norm(
        _vec3(lightSettings.get("direction", [-0.4, 0.6, 1.0]), (-0.4, 0.6, 1.0))
    )

    def project(point: Vec3) -> tuple[float, float, float]:
        rotated = _rotate(point, sceneRotation)
        zDistance = max(distance - rotated[2], 0.1)
        scale = min(widthNumber, heightNumber) * 0.38
        x = widthNumber / 2 + rotated[0] * scale / zDistance
        y = heightNumber / 2 - rotated[1] * scale / zDistance
        return x, y, rotated[2]

    for obj in sceneObjects:
        kind = str(obj.get("kind", obj.get("type", "cube"))).lower()
        color = str(obj.get("color", obj.get("fill", "#F500ED")))
        if kind in {"line", "point"}:
            if kind == "line":
                rawVertices = obj.get("vertices", obj.get("points", []))
                if isinstance(rawVertices, Sequence) and len(rawVertices) >= 2:
                    startVertex = _vec3(rawVertices[0])
                    endVertex = _vec3(rawVertices[1])
                else:
                    startVertex = _vec3(obj.get("start", obj.get("from", [0, 0, 0])))
                    endVertex = _vec3(obj.get("end", obj.get("to", [1, 0, 0])))
                projected1 = project(startVertex)
                projected2 = project(endVertex)
                lines.append(
                    (
                        [projected1[0], projected1[1]],
                        [projected2[0], projected2[1]],
                        color,
                        projected1[2] + projected2[2],
                    )
                )
            else:
                point = _vec3(obj.get("position", obj.get("vertices", [0, 0, 0])))
                projected = project(point)
                points.append(([projected[0], projected[1]], color, projected[2]))
            continue
        for a, b, c, faceColor in _trianglesForObject(obj):
            normal = _norm(_cross(_sub(b, a), _sub(c, a)))
            shade = 0.45 + 0.55 * abs(_dot(normal, lightDirection))
            projectedTriangle = [project(vertex) for vertex in (a, b, c)]
            projected2d = [[vertex[0], vertex[1]] for vertex in projectedTriangle]
            depth = sum(vertex[2] for vertex in projectedTriangle) / 3
            triangles.append((projected2d, _shade(faceColor, shade), depth))
    triangles.sort(key=lambda item: item[2], reverse=True)
    commands: list[CanvasCommand] = []
    for projectedPoints, fill, _depth in triangles:
        commands.append(
            {
                "kind": "polygon",
                "points": [(point[0], point[1]) for point in projectedPoints],
                "fill": fill,
                "stroke": "none",
            }
        )
    for start, end, color, _depth in lines:
        commands.append(
            {
                "kind": "line",
                "x1": start[0],
                "y1": start[1],
                "x2": end[0],
                "y2": end[1],
                "stroke": color,
                "fill": "none",
            }
        )
    for point, color, _depth in points:
        commands.append({"kind": "circle", "cx": point[0], "cy": point[1], "r": 3, "fill": color})
    return renderCanvasSvg(commands, width=width, height=height, background=background)


@component
def Scene(
    objects: Sequence[Mapping[str, Any]] | None = None,
    width: float | int = 640,
    height: float | int = 360,
    background: str = "#09090B",
    rotation: Any = (0, 0, 0),
    camera: Mapping[str, Any] | None = None,
    lights: Sequence[Mapping[str, Any]] | None = None,
    style: Any = None,
    className: str = "",
    **props: Any,
) -> Element:
    """Render a minimal vector-projected 3D scene."""
    from ruo import Image

    return Image(
        src=renderSceneSvg(
            objects,
            width=width,
            height=height,
            background=background,
            rotation=rotation,
            camera=camera,
            lights=lights,
        ),
        style=_style(style, width, height),
        className=className,
        **props,
    )
