"""Icon primitives, lucide/heroicons-style.

Icon geometry comes from Lucide (ISC) and Heroicons (MIT);
see THIRD_PARTY_NOTICES.md. Stroke defaults follow Heroicons outline.

Usage:
    from component.ui.icon import House, Search

    <House size={16} />
"""

from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import (
    Circle as _Circle,
    Ellipse as _Ellipse,
    Line as _Line,
    Path as _Path,
    Polygon as _Polygon,
    Polyline as _Polyline,
    Rect as _Rect,
    Svg,
)


ICON_NODES: dict[str, list[tuple[Any, dict[str, Any]]]] = {
    "a-arrow-down": [
        (_Path, {"d": "m14 12 4 4 4-4"}),
        (_Path, {"d": "M18 16V7"}),
        (_Path, {"d": "m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16"}),
        (_Path, {"d": "M3.304 13h6.392"}),
    ],
    "a-arrow-up": [
        (_Path, {"d": "m14 11 4-4 4 4"}),
        (_Path, {"d": "M18 16V7"}),
        (_Path, {"d": "m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16"}),
        (_Path, {"d": "M3.304 13h6.392"}),
    ],
    "a-large-small": [
        (_Path, {"d": "m15 16 2.536-7.328a1.02 1.02 1 0 1 1.928 0L22 16"}),
        (_Path, {"d": "M15.697 14h5.606"}),
        (_Path, {"d": "m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16"}),
        (_Path, {"d": "M3.304 13h6.392"}),
    ],
    "academic-cap": [
        (_Path, {"d": "M4.26 10.147a60.438 60.438 0 0 0-.491 6.347A48.62 48.62 0 0 1 12 20.904a48.62 48.62 0 0 1 8.232-4.41 60.46 60.46 0 0 0-.491-6.347m-15.482 0a50.636 50.636 0 0 0-2.658-.813A59.906 59.906 0 0 1 12 3.493a59.903 59.903 0 0 1 10.399 5.84c-.896.248-1.783.52-2.658.814m-15.482 0A50.717 50.717 0 0 1 12 13.489a50.702 50.702 0 0 1 7.74-3.342M6.75 15a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5Zm0 0v-3.675A55.378 55.378 0 0 1 12 8.443m-7.007 11.55A5.981 5.981 0 0 0 6.75 15.75v-1.5"}),
    ],
    "accessibility": [
        (_Path, {"d": "M13.76 17.5a5 5 0 0 0-6.88-6"}),
        (_Path, {"d": "M18 19v-5.78a1 1 0 0 0-1.196-.98L13 13"}),
        (_Path, {"d": "M4.24 14.5a5 5 0 0 0 6.88 6"}),
        (_Path, {"d": "m5 8 2.527-2.527a1 1 0 0 1 1.091-.215l4.802 2a.5.5 0 0 1 .215.753L11.14 11.5"}),
        (_Circle, {"cx": 16, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "activity": [
        (_Path, {"d": "M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2"}),
    ],
    "activity-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M17 12h-2l-2 5-2-10-2 5H7"}),
    ],
    "ad": [
        (_Path, {"d": "M10 13H6"}),
        (_Path, {"d": "M10 15v-4a2 2 0 0 0-4 0v4"}),
        (_Path, {"d": "M14 14.5a.5.5 0 0 0 .5.5h1a2.5 2.5 0 0 0 2.5-2.5v-1A2.5 2.5 0 0 0 15.5 9h-1a.5.5 0 0 0-.5.5z"}),
        (_Rect, {"x": 2, "y": 5, "width": 20, "height": 14, "rx": 2}),
    ],
    "adjustments-horizontal": [
        (_Path, {"d": "M10.5 6h9.75M10.5 6a1.5 1.5 0 1 1-3 0m3 0a1.5 1.5 0 1 0-3 0M3.75 6H7.5m3 12h9.75m-9.75 0a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m-3.75 0H7.5m9-6h3.75m-3.75 0a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m-9.75 0h9.75"}),
    ],
    "adjustments-vertical": [
        (_Path, {"d": "M6 13.5V3.75m0 9.75a1.5 1.5 0 0 1 0 3m0-3a1.5 1.5 0 0 0 0 3m0 3.75V16.5m12-3V3.75m0 9.75a1.5 1.5 0 0 1 0 3m0-3a1.5 1.5 0 0 0 0 3m0 3.75V16.5m-6-9V3.75m0 3.75a1.5 1.5 0 0 1 0 3m0-3a1.5 1.5 0 0 0 0 3m0 9.75V10.5"}),
    ],
    "air-vent": [
        (_Path, {"d": "M18 17.5a2.5 2.5 0 1 1-4 2.03V12"}),
        (_Path, {"d": "M6 12H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M6 8h12"}),
        (_Path, {"d": "M6.6 15.572A2 2 0 1 0 10 17v-5"}),
    ],
    "airplay": [
        (_Path, {"d": "M5 17H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-1"}),
        (_Path, {"d": "m12 15 5 6H7Z"}),
    ],
    "alarm-check": [
        (_Circle, {"cx": 12, "cy": 13, "r": 8}),
        (_Path, {"d": "M5 3 2 6"}),
        (_Path, {"d": "m22 6-3-3"}),
        (_Path, {"d": "M6.38 18.7 4 21"}),
        (_Path, {"d": "M17.64 18.67 20 21"}),
        (_Path, {"d": "m9 13 2 2 4-4"}),
    ],
    "alarm-clock": [
        (_Circle, {"cx": 12, "cy": 13, "r": 8}),
        (_Path, {"d": "M12 9v4l2 2"}),
        (_Path, {"d": "M5 3 2 6"}),
        (_Path, {"d": "m22 6-3-3"}),
        (_Path, {"d": "M6.38 18.7 4 21"}),
        (_Path, {"d": "M17.64 18.67 20 21"}),
    ],
    "alarm-clock-check": [
        (_Circle, {"cx": 12, "cy": 13, "r": 8}),
        (_Path, {"d": "M5 3 2 6"}),
        (_Path, {"d": "m22 6-3-3"}),
        (_Path, {"d": "M6.38 18.7 4 21"}),
        (_Path, {"d": "M17.64 18.67 20 21"}),
        (_Path, {"d": "m9 13 2 2 4-4"}),
    ],
    "alarm-clock-minus": [
        (_Circle, {"cx": 12, "cy": 13, "r": 8}),
        (_Path, {"d": "M5 3 2 6"}),
        (_Path, {"d": "m22 6-3-3"}),
        (_Path, {"d": "M6.38 18.7 4 21"}),
        (_Path, {"d": "M17.64 18.67 20 21"}),
        (_Path, {"d": "M9 13h6"}),
    ],
    "alarm-clock-off": [
        (_Path, {"d": "M6.87 6.87a8 8 0 1 0 11.26 11.26"}),
        (_Path, {"d": "M19.9 14.25a8 8 0 0 0-9.15-9.15"}),
        (_Path, {"d": "m22 6-3-3"}),
        (_Path, {"d": "M6.26 18.67 4 21"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M4 4 2 6"}),
    ],
    "alarm-clock-plus": [
        (_Circle, {"cx": 12, "cy": 13, "r": 8}),
        (_Path, {"d": "M5 3 2 6"}),
        (_Path, {"d": "m22 6-3-3"}),
        (_Path, {"d": "M6.38 18.7 4 21"}),
        (_Path, {"d": "M17.64 18.67 20 21"}),
        (_Path, {"d": "M12 10v6"}),
        (_Path, {"d": "M9 13h6"}),
    ],
    "alarm-minus": [
        (_Circle, {"cx": 12, "cy": 13, "r": 8}),
        (_Path, {"d": "M5 3 2 6"}),
        (_Path, {"d": "m22 6-3-3"}),
        (_Path, {"d": "M6.38 18.7 4 21"}),
        (_Path, {"d": "M17.64 18.67 20 21"}),
        (_Path, {"d": "M9 13h6"}),
    ],
    "alarm-plus": [
        (_Circle, {"cx": 12, "cy": 13, "r": 8}),
        (_Path, {"d": "M5 3 2 6"}),
        (_Path, {"d": "m22 6-3-3"}),
        (_Path, {"d": "M6.38 18.7 4 21"}),
        (_Path, {"d": "M17.64 18.67 20 21"}),
        (_Path, {"d": "M12 10v6"}),
        (_Path, {"d": "M9 13h6"}),
    ],
    "alarm-smoke": [
        (_Path, {"d": "M11 21c0-2.5 2-2.5 2-5"}),
        (_Path, {"d": "M16 21c0-2.5 2-2.5 2-5"}),
        (_Path, {"d": "m19 8-.8 3a1.25 1.25 0 0 1-1.2 1H7a1.25 1.25 0 0 1-1.2-1L5 8"}),
        (_Path, {"d": "M21 3a1 1 0 0 1 1 1v2a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V4a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M6 21c0-2.5 2-2.5 2-5"}),
    ],
    "album": [
        (_Path, {"d": "M11 3v7.751a.25.25 0 0 0 .407.195l2.28-1.834a.5.5 0 0 1 .627 0l2.28 1.834a.25.25 0 0 0 .406-.195V3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "alert-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12.01, "y1": 16, "y2": 16}),
    ],
    "alert-octagon": [
        (_Path, {"d": "M12 16h.01"}),
        (_Path, {"d": "M12 8v4"}),
        (_Path, {"d": "M15.312 2a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586l-4.688-4.688A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2z"}),
    ],
    "alert-triangle": [
        (_Path, {"d": "m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"}),
        (_Path, {"d": "M12 9v4"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "align-center": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M17 12H7"}),
        (_Path, {"d": "M19 19H5"}),
    ],
    "align-center-horizontal": [
        (_Path, {"d": "M2 12h20"}),
        (_Path, {"d": "M10 16v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-4"}),
        (_Path, {"d": "M10 8V4a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v4"}),
        (_Path, {"d": "M20 16v1a2 2 0 0 1-2 2h-2a2 2 0 0 1-2-2v-1"}),
        (_Path, {"d": "M14 8V7c0-1.1.9-2 2-2h2a2 2 0 0 1 2 2v1"}),
    ],
    "align-center-vertical": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "M8 10H4a2 2 0 0 1-2-2V6c0-1.1.9-2 2-2h4"}),
        (_Path, {"d": "M16 10h4a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2h-4"}),
        (_Path, {"d": "M8 20H7a2 2 0 0 1-2-2v-2c0-1.1.9-2 2-2h1"}),
        (_Path, {"d": "M16 14h1a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2h-1"}),
    ],
    "align-end-horizontal": [
        (_Rect, {"width": 6, "height": 16, "x": 4, "y": 2, "rx": 2}),
        (_Rect, {"width": 6, "height": 9, "x": 14, "y": 9, "rx": 2}),
        (_Path, {"d": "M22 22H2"}),
    ],
    "align-end-vertical": [
        (_Rect, {"width": 16, "height": 6, "x": 2, "y": 4, "rx": 2}),
        (_Rect, {"width": 9, "height": 6, "x": 9, "y": 14, "rx": 2}),
        (_Path, {"d": "M22 22V2"}),
    ],
    "align-horizontal-distribute-center": [
        (_Rect, {"width": 6, "height": 14, "x": 4, "y": 5, "rx": 2}),
        (_Rect, {"width": 6, "height": 10, "x": 14, "y": 7, "rx": 2}),
        (_Path, {"d": "M17 22v-5"}),
        (_Path, {"d": "M17 7V2"}),
        (_Path, {"d": "M7 22v-3"}),
        (_Path, {"d": "M7 5V2"}),
    ],
    "align-horizontal-distribute-end": [
        (_Rect, {"width": 6, "height": 14, "x": 4, "y": 5, "rx": 2}),
        (_Rect, {"width": 6, "height": 10, "x": 14, "y": 7, "rx": 2}),
        (_Path, {"d": "M10 2v20"}),
        (_Path, {"d": "M20 2v20"}),
    ],
    "align-horizontal-distribute-start": [
        (_Rect, {"width": 6, "height": 14, "x": 4, "y": 5, "rx": 2}),
        (_Rect, {"width": 6, "height": 10, "x": 14, "y": 7, "rx": 2}),
        (_Path, {"d": "M4 2v20"}),
        (_Path, {"d": "M14 2v20"}),
    ],
    "align-horizontal-justify-center": [
        (_Rect, {"width": 6, "height": 14, "x": 2, "y": 5, "rx": 2}),
        (_Rect, {"width": 6, "height": 10, "x": 16, "y": 7, "rx": 2}),
        (_Path, {"d": "M12 2v20"}),
    ],
    "align-horizontal-justify-end": [
        (_Rect, {"width": 6, "height": 14, "x": 2, "y": 5, "rx": 2}),
        (_Rect, {"width": 6, "height": 10, "x": 12, "y": 7, "rx": 2}),
        (_Path, {"d": "M22 2v20"}),
    ],
    "align-horizontal-justify-start": [
        (_Rect, {"width": 6, "height": 14, "x": 6, "y": 5, "rx": 2}),
        (_Rect, {"width": 6, "height": 10, "x": 16, "y": 7, "rx": 2}),
        (_Path, {"d": "M2 2v20"}),
    ],
    "align-horizontal-space-around": [
        (_Rect, {"width": 6, "height": 10, "x": 9, "y": 7, "rx": 2}),
        (_Path, {"d": "M4 22V2"}),
        (_Path, {"d": "M20 22V2"}),
    ],
    "align-horizontal-space-between": [
        (_Rect, {"width": 6, "height": 14, "x": 3, "y": 5, "rx": 2}),
        (_Rect, {"width": 6, "height": 10, "x": 15, "y": 7, "rx": 2}),
        (_Path, {"d": "M3 2v20"}),
        (_Path, {"d": "M21 2v20"}),
    ],
    "align-justify": [
        (_Path, {"d": "M3 5h18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M3 19h18"}),
    ],
    "align-left": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M15 12H3"}),
        (_Path, {"d": "M17 19H3"}),
    ],
    "align-right": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M21 12H9"}),
        (_Path, {"d": "M21 19H7"}),
    ],
    "align-start-horizontal": [
        (_Rect, {"width": 6, "height": 16, "x": 4, "y": 6, "rx": 2}),
        (_Rect, {"width": 6, "height": 9, "x": 14, "y": 6, "rx": 2}),
        (_Path, {"d": "M22 2H2"}),
    ],
    "align-start-vertical": [
        (_Rect, {"width": 9, "height": 6, "x": 6, "y": 14, "rx": 2}),
        (_Rect, {"width": 16, "height": 6, "x": 6, "y": 4, "rx": 2}),
        (_Path, {"d": "M2 2v20"}),
    ],
    "align-vertical-distribute-center": [
        (_Path, {"d": "M22 17h-3"}),
        (_Path, {"d": "M22 7h-5"}),
        (_Path, {"d": "M5 17H2"}),
        (_Path, {"d": "M7 7H2"}),
        (_Rect, {"x": 5, "y": 14, "width": 14, "height": 6, "rx": 2}),
        (_Rect, {"x": 7, "y": 4, "width": 10, "height": 6, "rx": 2}),
    ],
    "align-vertical-distribute-end": [
        (_Rect, {"width": 14, "height": 6, "x": 5, "y": 14, "rx": 2}),
        (_Rect, {"width": 10, "height": 6, "x": 7, "y": 4, "rx": 2}),
        (_Path, {"d": "M2 20h20"}),
        (_Path, {"d": "M2 10h20"}),
    ],
    "align-vertical-distribute-start": [
        (_Rect, {"width": 14, "height": 6, "x": 5, "y": 14, "rx": 2}),
        (_Rect, {"width": 10, "height": 6, "x": 7, "y": 4, "rx": 2}),
        (_Path, {"d": "M2 14h20"}),
        (_Path, {"d": "M2 4h20"}),
    ],
    "align-vertical-justify-center": [
        (_Rect, {"width": 14, "height": 6, "x": 5, "y": 16, "rx": 2}),
        (_Rect, {"width": 10, "height": 6, "x": 7, "y": 2, "rx": 2}),
        (_Path, {"d": "M2 12h20"}),
    ],
    "align-vertical-justify-end": [
        (_Rect, {"width": 14, "height": 6, "x": 5, "y": 12, "rx": 2}),
        (_Rect, {"width": 10, "height": 6, "x": 7, "y": 2, "rx": 2}),
        (_Path, {"d": "M2 22h20"}),
    ],
    "align-vertical-justify-start": [
        (_Rect, {"width": 14, "height": 6, "x": 5, "y": 16, "rx": 2}),
        (_Rect, {"width": 10, "height": 6, "x": 7, "y": 6, "rx": 2}),
        (_Path, {"d": "M2 2h20"}),
    ],
    "align-vertical-space-around": [
        (_Rect, {"width": 10, "height": 6, "x": 7, "y": 9, "rx": 2}),
        (_Path, {"d": "M22 20H2"}),
        (_Path, {"d": "M22 4H2"}),
    ],
    "align-vertical-space-between": [
        (_Rect, {"width": 14, "height": 6, "x": 5, "y": 15, "rx": 2}),
        (_Rect, {"width": 10, "height": 6, "x": 7, "y": 3, "rx": 2}),
        (_Path, {"d": "M2 21h20"}),
        (_Path, {"d": "M2 3h20"}),
    ],
    "ambulance": [
        (_Path, {"d": "M10 10H6"}),
        (_Path, {"d": "M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"}),
        (_Path, {"d": "M19 18h2a1 1 0 0 0 1-1v-3.28a1 1 0 0 0-.684-.948l-1.923-.641a1 1 0 0 1-.578-.502l-1.539-3.076A1 1 0 0 0 16.382 8H14"}),
        (_Path, {"d": "M8 8v4"}),
        (_Path, {"d": "M9 18h6"}),
        (_Circle, {"cx": 17, "cy": 18, "r": 2}),
        (_Circle, {"cx": 7, "cy": 18, "r": 2}),
    ],
    "ampersand": [
        (_Path, {"d": "M16 12h3"}),
        (_Path, {"d": "M17.5 12a8 8 0 0 1-8 8A4.5 4.5 0 0 1 5 15.5c0-6 8-4 8-8.5a3 3 0 1 0-6 0c0 3 2.5 8.5 12 13"}),
    ],
    "ampersands": [
        (_Path, {"d": "M10 17c-5-3-7-7-7-9a2 2 0 0 1 4 0c0 2.5-5 2.5-5 6 0 1.7 1.3 3 3 3 2.8 0 5-2.2 5-5"}),
        (_Path, {"d": "M22 17c-5-3-7-7-7-9a2 2 0 0 1 4 0c0 2.5-5 2.5-5 6 0 1.7 1.3 3 3 3 2.8 0 5-2.2 5-5"}),
    ],
    "amphora": [
        (_Path, {"d": "M10 2v5.632c0 .424-.272.795-.653.982A6 6 0 0 0 6 14c.006 4 3 7 5 8"}),
        (_Path, {"d": "M10 5H8a2 2 0 0 0 0 4h.68"}),
        (_Path, {"d": "M14 2v5.632c0 .424.272.795.652.982A6 6 0 0 1 18 14c0 4-3 7-5 8"}),
        (_Path, {"d": "M14 5h2a2 2 0 0 1 0 4h-.68"}),
        (_Path, {"d": "M18 22H6"}),
        (_Path, {"d": "M9 2h6"}),
    ],
    "anchor": [
        (_Path, {"d": "M12 6v16"}),
        (_Path, {"d": "m19 13 2-1a9 9 0 0 1-18 0l2 1"}),
        (_Path, {"d": "M9 11h6"}),
        (_Circle, {"cx": 12, "cy": 4, "r": 2}),
    ],
    "angle": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M3 11a10 10 0 0 1 10 10"}),
    ],
    "angry": [
        (_Path, {"d": "M15 12v-1.584"}),
        (_Path, {"d": "M17 10a5 5 0 0 0-3 1"}),
        (_Path, {"d": "M7 10a5 5 0 0 1 3 1"}),
        (_Path, {"d": "M9 12v-1.584"}),
        (_Path, {"d": "M9 17a5 5 0 0 1 6.001 0"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "annoyed": [
        (_Path, {"d": "M14 10h2"}),
        (_Path, {"d": "M8 10h2"}),
        (_Path, {"d": "M8 16h8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "antenna": [
        (_Path, {"d": "M2 12 7 2"}),
        (_Path, {"d": "m7 12 5-10"}),
        (_Path, {"d": "m12 12 5-10"}),
        (_Path, {"d": "m17 12 5-10"}),
        (_Path, {"d": "M4.5 7h15"}),
        (_Path, {"d": "M12 16v6"}),
    ],
    "anvil": [
        (_Path, {"d": "M7 10H6a4 4 0 0 1-4-4 1 1 0 0 1 1-1h4"}),
        (_Path, {"d": "M7 5a1 1 0 0 1 1-1h13a1 1 0 0 1 1 1 7 7 0 0 1-7 7H8a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M9 12v5"}),
        (_Path, {"d": "M15 12v5"}),
        (_Path, {"d": "M5 20a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3 1 1 0 0 1-1 1H6a1 1 0 0 1-1-1"}),
    ],
    "aperture": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m14.31 8 5.74 9.94"}),
        (_Path, {"d": "M9.69 8h11.48"}),
        (_Path, {"d": "m7.38 12 5.74-9.94"}),
        (_Path, {"d": "M9.69 16 3.95 6.06"}),
        (_Path, {"d": "M14.31 16H2.83"}),
        (_Path, {"d": "m16.62 12-5.74 9.94"}),
    ],
    "app-window": [
        (_Rect, {"x": 2, "y": 4, "width": 20, "height": 16, "rx": 2}),
        (_Path, {"d": "M14 4v4"}),
        (_Path, {"d": "M18 4v4"}),
        (_Path, {"d": "M2 8h20"}),
    ],
    "app-window-mac": [
        (_Rect, {"width": 20, "height": 16, "x": 2, "y": 4, "rx": 2}),
        (_Path, {"d": "M6 8h.01"}),
        (_Path, {"d": "M10 8h.01"}),
        (_Path, {"d": "M14 8h.01"}),
    ],
    "app-window-mac-minus": [
        (_Path, {"d": "M10 8h.01"}),
        (_Path, {"d": "M13.354 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v7"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M6 8h.01"}),
    ],
    "app-window-mac-plus": [
        (_Path, {"d": "M10 8h.01"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M19 14v6"}),
        (_Path, {"d": "M22 11V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h9"}),
        (_Path, {"d": "M6 8h.01"}),
    ],
    "app-window-mac-x": [
        (_Path, {"d": "M10 8h.01"}),
        (_Path, {"d": "M12.5 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v4.5"}),
        (_Path, {"d": "m16.5 14.5 5 5"}),
        (_Path, {"d": "m21.5 14.5-5 5"}),
        (_Path, {"d": "M6 8h.01"}),
    ],
    "app-window-minus": [
        (_Path, {"d": "M13.354 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v7"}),
        (_Path, {"d": "M14 4v4"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M18 4v4"}),
        (_Path, {"d": "M22 8H2"}),
    ],
    "app-window-plus": [
        (_Path, {"d": "M14 4v4"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M18 4v4"}),
        (_Path, {"d": "M19 14v6"}),
        (_Path, {"d": "M2 8h20"}),
        (_Path, {"d": "M22 11V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h9"}),
    ],
    "app-window-x": [
        (_Path, {"d": "M12.5 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v4.5"}),
        (_Path, {"d": "M14 4v4"}),
        (_Path, {"d": "m16.5 14.5 5 5"}),
        (_Path, {"d": "M18 4v4"}),
        (_Path, {"d": "M2 8h20"}),
        (_Path, {"d": "m21.5 14.5-5 5"}),
    ],
    "apple": [
        (_Path, {"d": "M12 6.528V3a1 1 0 0 1 1-1"}),
        (_Path, {"d": "M18.237 21A15 15 0 0 0 22 11a6 6 0 0 0-10-4.472A6 6 0 0 0 2 11a15.1 15.1 0 0 0 3.763 10 3 3 0 0 0 3.648.648 5.5 5.5 0 0 1 5.178 0A3 3 0 0 0 18.237 21"}),
    ],
    "archive": [
        (_Rect, {"width": 20, "height": 5, "x": 2, "y": 3, "rx": 1}),
        (_Path, {"d": "M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8"}),
        (_Path, {"d": "M10 12h4"}),
    ],
    "archive-arrow-down": [
        (_Path, {"d": "M12 13v8"}),
        (_Path, {"d": "M20 8v11a2 2 0 0 1-2 2h-.343"}),
        (_Path, {"d": "M4 8v11a2 2 0 0 0 2 2h.343"}),
        (_Path, {"d": "m9 18 3 3 3-3"}),
        (_Rect, {"x": 2, "y": 3, "width": 20, "height": 5, "rx": 1}),
    ],
    "archive-arrow-up": [
        (_Path, {"d": "M12 13v8"}),
        (_Path, {"d": "M20 8v11a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M4 8v11a2 2 0 0 0 2 2h2"}),
        (_Path, {"d": "m9 16 3-3 3 3"}),
        (_Rect, {"x": 2, "y": 3, "width": 20, "height": 5, "rx": 1}),
    ],
    "archive-box": [
        (_Path, {"d": "m20.25 7.5-.625 10.632a2.25 2.25 0 0 1-2.247 2.118H6.622a2.25 2.25 0 0 1-2.247-2.118L3.75 7.5M10 11.25h4M3.375 7.5h17.25c.621 0 1.125-.504 1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125Z"}),
    ],
    "archive-box-arrow-down": [
        (_Path, {"d": "m20.25 7.5-.625 10.632a2.25 2.25 0 0 1-2.247 2.118H6.622a2.25 2.25 0 0 1-2.247-2.118L3.75 7.5m8.25 3v6.75m0 0-3-3m3 3 3-3M3.375 7.5h17.25c.621 0 1.125-.504 1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125Z"}),
    ],
    "archive-box-x-mark": [
        (_Path, {"d": "m20.25 7.5-.625 10.632a2.25 2.25 0 0 1-2.247 2.118H6.622a2.25 2.25 0 0 1-2.247-2.118L3.75 7.5m6 4.125 2.25 2.25m0 0 2.25 2.25M12 13.875l2.25-2.25M12 13.875l-2.25 2.25M3.375 7.5h17.25c.621 0 1.125-.504 1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125Z"}),
    ],
    "archive-restore": [
        (_Path, {"d": "M12 13v8"}),
        (_Path, {"d": "M20 8v11a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M4 8v11a2 2 0 0 0 2 2h2"}),
        (_Path, {"d": "m9 16 3-3 3 3"}),
        (_Rect, {"x": 2, "y": 3, "width": 20, "height": 5, "rx": 1}),
    ],
    "archive-x": [
        (_Rect, {"width": 20, "height": 5, "x": 2, "y": 3, "rx": 1}),
        (_Path, {"d": "M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8"}),
        (_Path, {"d": "m9.5 17 5-5"}),
        (_Path, {"d": "m9.5 12 5 5"}),
    ],
    "area-chart": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 11.207a.5.5 0 0 1 .146-.353l2-2a.5.5 0 0 1 .708 0l3.292 3.292a.5.5 0 0 0 .708 0l4.292-4.292a.5.5 0 0 1 .854.353V16a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1z"}),
    ],
    "armchair": [
        (_Path, {"d": "M19 9V6a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M3 16a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-5a2 2 0 0 0-4 0v1.5a.5.5 0 0 1-.5.5h-9a.5.5 0 0 1-.5-.5V11a2 2 0 0 0-4 0z"}),
        (_Path, {"d": "M5 18v2"}),
        (_Path, {"d": "M19 18v2"}),
    ],
    "armenian-dram": [
        (_Path, {"d": "M11 10h8"}),
        (_Path, {"d": "M11 14h8"}),
        (_Path, {"d": "M17 20V10a6 6 0 0 0-12 0"}),
    ],
    "arrow-big-down": [
        (_Path, {"d": "M9 5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v6a1 1 0 0 0 1 1h3.293a.707.707 0 0 1 .5 1.207l-7.086 7.086a1 1 0 0 1-1.414 0l-7.086-7.086a.707.707 0 0 1 .5-1.207H8a1 1 0 0 0 1-1z"}),
    ],
    "arrow-big-down-dash": [
        (_Path, {"d": "M14 8a1 1 0 0 1 1 1v2a1 1 0 0 0 1 1h3.293a.707.707 0 0 1 .5 1.207l-6.939 6.939a1.207 1.207 0 0 1-1.708 0l-6.94-6.94a.707.707 0 0 1 .5-1.206H8a1 1 0 0 0 1-1V9a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M9 4h6"}),
    ],
    "arrow-big-left": [
        (_Path, {"d": "M10.793 19.793a.707.707 0 0 0 1.207-.5V16a1 1 0 0 1 1-1h6a1 1 0 0 0 1-1v-4a1 1 0 0 0-1-1h-6a1 1 0 0 1-1-1V4.707a.707.707 0 0 0-1.207-.5l-6.94 6.94a1.207 1.207 0 0 0 0 1.707z"}),
    ],
    "arrow-big-left-dash": [
        (_Path, {"d": "M13 9a1 1 0 0 1-1-1V4.707a.707.707 0 0 0-1.207-.5l-6.94 6.94a1.207 1.207 0 0 0 0 1.707l6.94 6.94a.707.707 0 0 0 1.207-.5V16a1 1 0 0 1 1-1h2a1 1 0 0 0 1-1v-4a1 1 0 0 0-1-1z"}),
        (_Path, {"d": "M20 9v6"}),
    ],
    "arrow-big-right": [
        (_Path, {"d": "M13.207 19.793a.707.707 0 0 1-1.207-.5V16a1 1 0 0 0-1-1H5a1 1 0 0 1-1-1v-4a1 1 0 0 1 1-1h6a1 1 0 0 0 1-1V4.707a.707.707 0 0 1 1.207-.5l6.94 6.94a1.207 1.207 0 0 1 0 1.707z"}),
    ],
    "arrow-big-right-dash": [
        (_Path, {"d": "M11 9a1 1 0 0 0 1-1V4.707a.707.707 0 0 1 1.207-.5l6.94 6.94a1.207 1.207 0 0 1 0 1.707l-6.94 6.94a.707.707 0 0 1-1.207-.5V16a1 1 0 0 0-1-1H9a1 1 0 0 1-1-1v-4a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M4 9v6"}),
    ],
    "arrow-big-up": [
        (_Path, {"d": "M9 19a1 1 0 0 0 1 1h4a1 1 0 0 0 1-1v-6a1 1 0 0 1 1-1h3.293a.707.707 0 0 0 .5-1.207l-7.086-7.086a1 1 0 0 0-1.414 0l-7.086 7.086a.707.707 0 0 0 .5 1.207H8a1 1 0 0 1 1 1z"}),
    ],
    "arrow-big-up-dash": [
        (_Path, {"d": "M14 16a1 1 0 0 0 1-1v-2a1 1 0 0 1 1-1h3.293a.707.707 0 0 0 .5-1.207l-6.939-6.939a1.207 1.207 0 0 0-1.708 0l-6.94 6.94a.707.707 0 0 0 .5 1.206H8a1 1 0 0 1 1 1v2a1 1 0 0 0 1 1z"}),
        (_Path, {"d": "M9 20h6"}),
    ],
    "arrow-down": [
        (_Path, {"d": "M12 5v14"}),
        (_Path, {"d": "m19 12-7 7-7-7"}),
    ],
    "arrow-down-0-1": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Rect, {"x": 15, "y": 4, "width": 4, "height": 6, "ry": 2}),
        (_Path, {"d": "M17 20v-6h-2"}),
        (_Path, {"d": "M15 20h4"}),
    ],
    "arrow-down-01": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Rect, {"x": 15, "y": 4, "width": 4, "height": 6, "ry": 2}),
        (_Path, {"d": "M17 20v-6h-2"}),
        (_Path, {"d": "M15 20h4"}),
    ],
    "arrow-down-1-0": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Path, {"d": "M17 10V4h-2"}),
        (_Path, {"d": "M15 10h4"}),
        (_Rect, {"x": 15, "y": 14, "width": 4, "height": 6, "ry": 2}),
    ],
    "arrow-down-10": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Path, {"d": "M17 10V4h-2"}),
        (_Path, {"d": "M15 10h4"}),
        (_Rect, {"x": 15, "y": 14, "width": 4, "height": 6, "ry": 2}),
    ],
    "arrow-down-a-z": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Path, {"d": "M20 8h-5"}),
        (_Path, {"d": "M15 10V6.5a2.5 2.5 0 0 1 5 0V10"}),
        (_Path, {"d": "M15 14h5l-5 6h5"}),
    ],
    "arrow-down-az": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Path, {"d": "M20 8h-5"}),
        (_Path, {"d": "M15 10V6.5a2.5 2.5 0 0 1 5 0V10"}),
        (_Path, {"d": "M15 14h5l-5 6h5"}),
    ],
    "arrow-down-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 8v8"}),
        (_Path, {"d": "m8 12 4 4 4-4"}),
    ],
    "arrow-down-from-line": [
        (_Path, {"d": "M19 3H5"}),
        (_Path, {"d": "M12 21V7"}),
        (_Path, {"d": "m6 15 6 6 6-6"}),
    ],
    "arrow-down-left": [
        (_Path, {"d": "M17 7 7 17"}),
        (_Path, {"d": "M17 17H7V7"}),
    ],
    "arrow-down-left-from-circle": [
        (_Path, {"d": "M2 12a10 10 0 1 1 10 10"}),
        (_Path, {"d": "m2 22 10-10"}),
        (_Path, {"d": "M8 22H2v-6"}),
    ],
    "arrow-down-left-from-square": [
        (_Path, {"d": "M13 21h6a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v6"}),
        (_Path, {"d": "m3 21 9-9"}),
        (_Path, {"d": "M9 21H3v-6"}),
    ],
    "arrow-down-left-square": [
        (_Path, {"d": "M15 15H9l6-6"}),
        (_Path, {"d": "M9 15V9"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "arrow-down-narrow-wide": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Path, {"d": "M11 4h4"}),
        (_Path, {"d": "M11 8h7"}),
        (_Path, {"d": "M11 12h10"}),
    ],
    "arrow-down-on-square": [
        (_Path, {"d": "M9 8.25H7.5a2.25 2.25 0 0 0-2.25 2.25v9a2.25 2.25 0 0 0 2.25 2.25h9a2.25 2.25 0 0 0 2.25-2.25v-9a2.25 2.25 0 0 0-2.25-2.25H15M9 12l3 3m0 0 3-3m-3 3V2.25"}),
    ],
    "arrow-down-on-square-stack": [
        (_Path, {"d": "M7.5 7.5h-.75A2.25 2.25 0 0 0 4.5 9.75v7.5a2.25 2.25 0 0 0 2.25 2.25h7.5a2.25 2.25 0 0 0 2.25-2.25v-7.5a2.25 2.25 0 0 0-2.25-2.25h-.75m-6 3.75 3 3m0 0 3-3m-3 3V1.5m6 9h.75a2.25 2.25 0 0 1 2.25 2.25v7.5a2.25 2.25 0 0 1-2.25 2.25h-7.5a2.25 2.25 0 0 1-2.25-2.25v-.75"}),
    ],
    "arrow-down-right": [
        (_Path, {"d": "m7 7 10 10"}),
        (_Path, {"d": "M17 7v10H7"}),
    ],
    "arrow-down-right-from-circle": [
        (_Path, {"d": "M12 22a10 10 0 1 1 10-10"}),
        (_Path, {"d": "M22 22 12 12"}),
        (_Path, {"d": "M22 16v6h-6"}),
    ],
    "arrow-down-right-from-square": [
        (_Path, {"d": "M21 11V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h6"}),
        (_Path, {"d": "m21 21-9-9"}),
        (_Path, {"d": "M21 15v6h-6"}),
    ],
    "arrow-down-right-square": [
        (_Path, {"d": "M15 15 9 9"}),
        (_Path, {"d": "M9 15h6V9"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "arrow-down-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 8v8"}),
        (_Path, {"d": "m8 12 4 4 4-4"}),
    ],
    "arrow-down-to-dot": [
        (_Path, {"d": "M12 2v14"}),
        (_Path, {"d": "m19 9-7 7-7-7"}),
        (_Circle, {"cx": 12, "cy": 21, "r": 1}),
    ],
    "arrow-down-to-line": [
        (_Path, {"d": "M12 17V3"}),
        (_Path, {"d": "m6 11 6 6 6-6"}),
        (_Path, {"d": "M19 21H5"}),
    ],
    "arrow-down-tray": [
        (_Path, {"d": "M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3"}),
    ],
    "arrow-down-up": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Path, {"d": "m21 8-4-4-4 4"}),
        (_Path, {"d": "M17 4v16"}),
    ],
    "arrow-down-wide-narrow": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Path, {"d": "M11 4h10"}),
        (_Path, {"d": "M11 8h7"}),
        (_Path, {"d": "M11 12h4"}),
    ],
    "arrow-down-z-a": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M15 4h5l-5 6h5"}),
        (_Path, {"d": "M15 20v-3.5a2.5 2.5 0 0 1 5 0V20"}),
        (_Path, {"d": "M20 18h-5"}),
    ],
    "arrow-down-za": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M15 4h5l-5 6h5"}),
        (_Path, {"d": "M15 20v-3.5a2.5 2.5 0 0 1 5 0V20"}),
        (_Path, {"d": "M20 18h-5"}),
    ],
    "arrow-left": [
        (_Path, {"d": "m12 19-7-7 7-7"}),
        (_Path, {"d": "M19 12H5"}),
    ],
    "arrow-left-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m12 8-4 4 4 4"}),
        (_Path, {"d": "M16 12H8"}),
    ],
    "arrow-left-end-on-rectangle": [
        (_Path, {"d": "M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15M12 9l-3 3m0 0 3 3m-3-3h12.75"}),
    ],
    "arrow-left-from-line": [
        (_Path, {"d": "m9 6-6 6 6 6"}),
        (_Path, {"d": "M3 12h14"}),
        (_Path, {"d": "M21 19V5"}),
    ],
    "arrow-left-on-rectangle": [
        (_Path, {"d": "M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15M12 9l-3 3m0 0 3 3m-3-3h12.75"}),
    ],
    "arrow-left-right": [
        (_Path, {"d": "M8 3 4 7l4 4"}),
        (_Path, {"d": "M4 7h16"}),
        (_Path, {"d": "m16 21 4-4-4-4"}),
        (_Path, {"d": "M20 17H4"}),
    ],
    "arrow-left-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m12 8-4 4 4 4"}),
        (_Path, {"d": "M16 12H8"}),
    ],
    "arrow-left-start-on-rectangle": [
        (_Path, {"d": "M8.25 9V5.25A2.25 2.25 0 0 1 10.5 3h6a2.25 2.25 0 0 1 2.25 2.25v13.5A2.25 2.25 0 0 1 16.5 21h-6a2.25 2.25 0 0 1-2.25-2.25V15m-3 0-3-3m0 0 3-3m-3 3H15"}),
    ],
    "arrow-left-to-line": [
        (_Path, {"d": "M3 19V5"}),
        (_Path, {"d": "m13 6-6 6 6 6"}),
        (_Path, {"d": "M7 12h14"}),
    ],
    "arrow-long-down": [
        (_Path, {"d": "M15.75 17.25 12 21m0 0-3.75-3.75M12 21V3"}),
    ],
    "arrow-long-left": [
        (_Path, {"d": "M6.75 15.75 3 12m0 0 3.75-3.75M3 12h18"}),
    ],
    "arrow-long-right": [
        (_Path, {"d": "M17.25 8.25 21 12m0 0-3.75 3.75M21 12H3"}),
    ],
    "arrow-long-up": [
        (_Path, {"d": "M8.25 6.75 12 3m0 0 3.75 3.75M12 3v18"}),
    ],
    "arrow-path": [
        (_Path, {"d": "M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 0 3.181 3.183a8.25 8.25 0 0 0 13.803-3.7M4.031 9.865a8.25 8.25 0 0 1 13.803-3.7l3.181 3.182m0-4.991v4.99"}),
    ],
    "arrow-path-rounded-square": [
        (_Path, {"d": "M19.5 12c0-1.232-.046-2.453-.138-3.662a4.006 4.006 0 0 0-3.7-3.7 48.678 48.678 0 0 0-7.324 0 4.006 4.006 0 0 0-3.7 3.7c-.017.22-.032.441-.046.662M19.5 12l3-3m-3 3-3-3m-12 3c0 1.232.046 2.453.138 3.662a4.006 4.006 0 0 0 3.7 3.7 48.656 48.656 0 0 0 7.324 0 4.006 4.006 0 0 0 3.7-3.7c.017-.22.032-.441.046-.662M4.5 12l3 3m-3-3-3 3"}),
    ],
    "arrow-right": [
        (_Path, {"d": "M5 12h14"}),
        (_Path, {"d": "m12 5 7 7-7 7"}),
    ],
    "arrow-right-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m12 16 4-4-4-4"}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "arrow-right-end-on-rectangle": [
        (_Path, {"d": "M8.25 9V5.25A2.25 2.25 0 0 1 10.5 3h6a2.25 2.25 0 0 1 2.25 2.25v13.5A2.25 2.25 0 0 1 16.5 21h-6a2.25 2.25 0 0 1-2.25-2.25V15M12 9l3 3m0 0-3 3m3-3H2.25"}),
    ],
    "arrow-right-from-line": [
        (_Path, {"d": "M3 5v14"}),
        (_Path, {"d": "M21 12H7"}),
        (_Path, {"d": "m15 18 6-6-6-6"}),
    ],
    "arrow-right-left": [
        (_Path, {"d": "m16 3 4 4-4 4"}),
        (_Path, {"d": "M20 7H4"}),
        (_Path, {"d": "m8 21-4-4 4-4"}),
        (_Path, {"d": "M4 17h16"}),
    ],
    "arrow-right-on-rectangle": [
        (_Path, {"d": "M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m3 0 3-3m0 0-3-3m3 3H9"}),
    ],
    "arrow-right-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "m12 16 4-4-4-4"}),
    ],
    "arrow-right-start-on-rectangle": [
        (_Path, {"d": "M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m3 0 3-3m0 0-3-3m3 3H9"}),
    ],
    "arrow-right-to-line": [
        (_Path, {"d": "M17 12H3"}),
        (_Path, {"d": "m11 18 6-6-6-6"}),
        (_Path, {"d": "M21 5v14"}),
    ],
    "arrow-small-down": [
        (_Path, {"d": "M12 4.5v15m0 0 6.75-6.75M12 19.5l-6.75-6.75"}),
    ],
    "arrow-small-left": [
        (_Path, {"d": "M19.5 12h-15m0 0 6.75 6.75M4.5 12l6.75-6.75"}),
    ],
    "arrow-small-right": [
        (_Path, {"d": "M4.5 12h15m0 0-6.75-6.75M19.5 12l-6.75 6.75"}),
    ],
    "arrow-small-up": [
        (_Path, {"d": "M12 19.5v-15m0 0-6.75 6.75M12 4.5l6.75 6.75"}),
    ],
    "arrow-top-right-on-square": [
        (_Path, {"d": "M13.5 6H5.25A2.25 2.25 0 0 0 3 8.25v10.5A2.25 2.25 0 0 0 5.25 21h10.5A2.25 2.25 0 0 0 18 18.75V10.5m-10.5 6L21 3m0 0h-5.25M21 3v5.25"}),
    ],
    "arrow-trending-down": [
        (_Path, {"d": "M2.25 6 9 12.75l4.286-4.286a11.948 11.948 0 0 1 4.306 6.43l.776 2.898m0 0 3.182-5.511m-3.182 5.51-5.511-3.181"}),
    ],
    "arrow-trending-up": [
        (_Path, {"d": "M2.25 18 9 11.25l4.306 4.306a11.95 11.95 0 0 1 5.814-5.518l2.74-1.22m0 0-5.94-2.281m5.94 2.28-2.28 5.941"}),
    ],
    "arrow-turn-down-left": [
        (_Path, {"d": "m7.49 12-3.75 3.75m0 0 3.75 3.75m-3.75-3.75h16.5V4.499"}),
    ],
    "arrow-turn-down-right": [
        (_Path, {"d": "m16.49 12 3.75 3.75m0 0-3.75 3.75m3.75-3.75H3.74V4.499"}),
    ],
    "arrow-turn-left-down": [
        (_Path, {"d": "m11.99 16.5-3.75 3.75m0 0L4.49 16.5m3.75 3.75V3.75h11.25"}),
    ],
    "arrow-turn-left-up": [
        (_Path, {"d": "M11.99 7.5 8.24 3.75m0 0L4.49 7.5m3.75-3.75v16.499h11.25"}),
    ],
    "arrow-turn-right-down": [
        (_Path, {"d": "m11.99 16.5 3.75 3.75m0 0 3.75-3.75m-3.75 3.75V3.75H4.49"}),
    ],
    "arrow-turn-right-up": [
        (_Path, {"d": "m11.99 7.5 3.75-3.75m0 0 3.75 3.75m-3.75-3.75v16.499H4.49"}),
    ],
    "arrow-turn-up-left": [
        (_Path, {"d": "M7.49 12 3.74 8.248m0 0 3.75-3.75m-3.75 3.75h16.5V19.5"}),
    ],
    "arrow-turn-up-right": [
        (_Path, {"d": "m16.49 12 3.75-3.751m0 0-3.75-3.75m3.75 3.75H3.74V19.5"}),
    ],
    "arrow-up": [
        (_Path, {"d": "m5 12 7-7 7 7"}),
        (_Path, {"d": "M12 19V5"}),
    ],
    "arrow-up-0-1": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Rect, {"x": 15, "y": 4, "width": 4, "height": 6, "ry": 2}),
        (_Path, {"d": "M17 20v-6h-2"}),
        (_Path, {"d": "M15 20h4"}),
    ],
    "arrow-up-01": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Rect, {"x": 15, "y": 4, "width": 4, "height": 6, "ry": 2}),
        (_Path, {"d": "M17 20v-6h-2"}),
        (_Path, {"d": "M15 20h4"}),
    ],
    "arrow-up-1-0": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M17 10V4h-2"}),
        (_Path, {"d": "M15 10h4"}),
        (_Rect, {"x": 15, "y": 14, "width": 4, "height": 6, "ry": 2}),
    ],
    "arrow-up-10": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M17 10V4h-2"}),
        (_Path, {"d": "M15 10h4"}),
        (_Rect, {"x": 15, "y": 14, "width": 4, "height": 6, "ry": 2}),
    ],
    "arrow-up-a-z": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M20 8h-5"}),
        (_Path, {"d": "M15 10V6.5a2.5 2.5 0 0 1 5 0V10"}),
        (_Path, {"d": "M15 14h5l-5 6h5"}),
    ],
    "arrow-up-az": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M20 8h-5"}),
        (_Path, {"d": "M15 10V6.5a2.5 2.5 0 0 1 5 0V10"}),
        (_Path, {"d": "M15 14h5l-5 6h5"}),
    ],
    "arrow-up-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m16 12-4-4-4 4"}),
        (_Path, {"d": "M12 16V8"}),
    ],
    "arrow-up-down": [
        (_Path, {"d": "m21 16-4 4-4-4"}),
        (_Path, {"d": "M17 20V4"}),
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
    ],
    "arrow-up-from-dot": [
        (_Path, {"d": "m5 9 7-7 7 7"}),
        (_Path, {"d": "M12 16V2"}),
        (_Circle, {"cx": 12, "cy": 21, "r": 1}),
    ],
    "arrow-up-from-line": [
        (_Path, {"d": "m18 9-6-6-6 6"}),
        (_Path, {"d": "M12 3v14"}),
        (_Path, {"d": "M5 21h14"}),
    ],
    "arrow-up-left": [
        (_Path, {"d": "M7 17V7h10"}),
        (_Path, {"d": "M17 17 7 7"}),
    ],
    "arrow-up-left-from-circle": [
        (_Path, {"d": "M2 8V2h6"}),
        (_Path, {"d": "m2 2 10 10"}),
        (_Path, {"d": "M12 2A10 10 0 1 1 2 12"}),
    ],
    "arrow-up-left-from-square": [
        (_Path, {"d": "M13 3h6a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-6"}),
        (_Path, {"d": "m3 3 9 9"}),
        (_Path, {"d": "M3 9V3h6"}),
    ],
    "arrow-up-left-square": [
        (_Path, {"d": "M15 15 9 9"}),
        (_Path, {"d": "M9 15V9h6"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "arrow-up-narrow-wide": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M11 12h4"}),
        (_Path, {"d": "M11 16h7"}),
        (_Path, {"d": "M11 20h10"}),
    ],
    "arrow-up-on-square": [
        (_Path, {"d": "M9 8.25H7.5a2.25 2.25 0 0 0-2.25 2.25v9a2.25 2.25 0 0 0 2.25 2.25h9a2.25 2.25 0 0 0 2.25-2.25v-9a2.25 2.25 0 0 0-2.25-2.25H15m0-3-3-3m0 0-3 3m3-3V15"}),
    ],
    "arrow-up-on-square-stack": [
        (_Path, {"d": "M7.5 7.5h-.75A2.25 2.25 0 0 0 4.5 9.75v7.5a2.25 2.25 0 0 0 2.25 2.25h7.5a2.25 2.25 0 0 0 2.25-2.25v-7.5a2.25 2.25 0 0 0-2.25-2.25h-.75m0-3-3-3m0 0-3 3m3-3v11.25m6-2.25h.75a2.25 2.25 0 0 1 2.25 2.25v7.5a2.25 2.25 0 0 1-2.25 2.25h-7.5a2.25 2.25 0 0 1-2.25-2.25v-.75"}),
    ],
    "arrow-up-right": [
        (_Path, {"d": "M7 7h10v10"}),
        (_Path, {"d": "M7 17 17 7"}),
    ],
    "arrow-up-right-from-circle": [
        (_Path, {"d": "M22 12A10 10 0 1 1 12 2"}),
        (_Path, {"d": "M22 2 12 12"}),
        (_Path, {"d": "M16 2h6v6"}),
    ],
    "arrow-up-right-from-square": [
        (_Path, {"d": "M21 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h6"}),
        (_Path, {"d": "m21 3-9 9"}),
        (_Path, {"d": "M15 3h6v6"}),
    ],
    "arrow-up-right-square": [
        (_Path, {"d": "M15 15V9H9"}),
        (_Path, {"d": "m9 15 6-6"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "arrow-up-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m16 12-4-4-4 4"}),
        (_Path, {"d": "M12 16V8"}),
    ],
    "arrow-up-to-line": [
        (_Path, {"d": "M5 3h14"}),
        (_Path, {"d": "m18 13-6-6-6 6"}),
        (_Path, {"d": "M12 7v14"}),
    ],
    "arrow-up-tray": [
        (_Path, {"d": "M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5m-13.5-9L12 3m0 0 4.5 4.5M12 3v13.5"}),
    ],
    "arrow-up-wide-narrow": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M11 12h10"}),
        (_Path, {"d": "M11 16h7"}),
        (_Path, {"d": "M11 20h4"}),
    ],
    "arrow-up-z-a": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M15 4h5l-5 6h5"}),
        (_Path, {"d": "M15 20v-3.5a2.5 2.5 0 0 1 5 0V20"}),
        (_Path, {"d": "M20 18h-5"}),
    ],
    "arrow-up-za": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M15 4h5l-5 6h5"}),
        (_Path, {"d": "M15 20v-3.5a2.5 2.5 0 0 1 5 0V20"}),
        (_Path, {"d": "M20 18h-5"}),
    ],
    "arrow-uturn-down": [
        (_Path, {"d": "m15 15-6 6m0 0-6-6m6 6V9a6 6 0 0 1 12 0v3"}),
    ],
    "arrow-uturn-left": [
        (_Path, {"d": "M9 15 3 9m0 0 6-6M3 9h12a6 6 0 0 1 0 12h-3"}),
    ],
    "arrow-uturn-right": [
        (_Path, {"d": "m15 15 6-6m0 0-6-6m6 6H9a6 6 0 0 0 0 12h3"}),
    ],
    "arrow-uturn-up": [
        (_Path, {"d": "m9 9 6-6m0 0 6 6m-6-6v12a6 6 0 0 1-12 0v-3"}),
    ],
    "arrows-from-axis-dashed-horizontal": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M12 16v6"}),
        (_Path, {"d": "M12 2v6"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
        (_Path, {"d": "m9 19 3 3 3-3"}),
        (_Path, {"d": "m9 5 3-3 3 3"}),
    ],
    "arrows-from-axis-dashed-vertical": [
        (_Path, {"d": "M12 10V8"}),
        (_Path, {"d": "M12 16v-2"}),
        (_Path, {"d": "M12 22v-2"}),
        (_Path, {"d": "M12 4V2"}),
        (_Path, {"d": "m19 15 3-3-3-3"}),
        (_Path, {"d": "M22 12h-6"}),
        (_Path, {"d": "m5 15-3-3 3-3"}),
        (_Path, {"d": "M8 12H2"}),
    ],
    "arrows-from-axis-horizontal": [
        (_Path, {"d": "M12 16v6"}),
        (_Path, {"d": "M12 2v6"}),
        (_Path, {"d": "m15 19-3 3-3-3"}),
        (_Path, {"d": "m15 5-3-3-3 3"}),
        (_Path, {"d": "M22 12H2"}),
    ],
    "arrows-from-axis-vertical": [
        (_Path, {"d": "M12 22V2"}),
        (_Path, {"d": "m19 15 3-3-3-3"}),
        (_Path, {"d": "M22 12h-6"}),
        (_Path, {"d": "m5 15-3-3 3-3"}),
        (_Path, {"d": "M8 12H2"}),
    ],
    "arrows-pointing-in": [
        (_Path, {"d": "M9 9V4.5M9 9H4.5M9 9 3.75 3.75M9 15v4.5M9 15H4.5M9 15l-5.25 5.25M15 9h4.5M15 9V4.5M15 9l5.25-5.25M15 15h4.5M15 15v4.5m0-4.5 5.25 5.25"}),
    ],
    "arrows-pointing-out": [
        (_Path, {"d": "M3.75 3.75v4.5m0-4.5h4.5m-4.5 0L9 9M3.75 20.25v-4.5m0 4.5h4.5m-4.5 0L9 15M20.25 3.75h-4.5m4.5 0v4.5m0-4.5L15 9m5.25 11.25h-4.5m4.5 0v-4.5m0 4.5L15 15"}),
    ],
    "arrows-right-left": [
        (_Path, {"d": "M7.5 21 3 16.5m0 0L7.5 12M3 16.5h13.5m0-13.5L21 7.5m0 0L16.5 12M21 7.5H7.5"}),
    ],
    "arrows-to-axis-dashed-horizontal": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M12 22v-6"}),
        (_Path, {"d": "M12 8V2"}),
        (_Path, {"d": "m15 19-3-3-3 3"}),
        (_Path, {"d": "m15 5-3 3-3-3"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
    ],
    "arrows-to-axis-dashed-vertical": [
        (_Path, {"d": "M12 10V8"}),
        (_Path, {"d": "M12 16v-2"}),
        (_Path, {"d": "M12 22v-2"}),
        (_Path, {"d": "M12 4V2"}),
        (_Path, {"d": "M16 12h6"}),
        (_Path, {"d": "m19 15-3-3 3-3"}),
        (_Path, {"d": "M2 12h6"}),
        (_Path, {"d": "m5 15 3-3-3-3"}),
    ],
    "arrows-to-axis-horizontal": [
        (_Path, {"d": "M12 22v-6"}),
        (_Path, {"d": "M12 8V2"}),
        (_Path, {"d": "m15 19-3-3-3 3"}),
        (_Path, {"d": "m15 5-3 3-3-3"}),
        (_Path, {"d": "M22 12H2"}),
    ],
    "arrows-to-axis-vertical": [
        (_Path, {"d": "M12 22V2"}),
        (_Path, {"d": "M16 12h6"}),
        (_Path, {"d": "m19 15-3-3 3-3"}),
        (_Path, {"d": "M2 12h6"}),
        (_Path, {"d": "m5 15 3-3-3-3"}),
    ],
    "arrows-up-down": [
        (_Path, {"d": "M3 7.5 7.5 3m0 0L12 7.5M7.5 3v13.5m13.5 0L16.5 21m0 0L12 16.5m4.5 4.5V7.5"}),
    ],
    "arrows-up-from-line": [
        (_Path, {"d": "m4 6 3-3 3 3"}),
        (_Path, {"d": "M7 17V3"}),
        (_Path, {"d": "m14 6 3-3 3 3"}),
        (_Path, {"d": "M17 17V3"}),
        (_Path, {"d": "M4 21h16"}),
    ],
    "asterisk": [
        (_Path, {"d": "M12 5v14"}),
        (_Path, {"d": "m18.065 8.496-12.125 7"}),
        (_Path, {"d": "m5.94 8.504 12.125 7"}),
    ],
    "asterisk-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 8v8"}),
        (_Path, {"d": "m8.5 14 7-4"}),
        (_Path, {"d": "m8.5 10 7 4"}),
    ],
    "asterism": [
        (_Path, {"d": "M12 2v8"}),
        (_Path, {"d": "m14.5 15 7 4"}),
        (_Path, {"d": "m14.5 19 7-4"}),
        (_Path, {"d": "M18 13v8"}),
        (_Path, {"d": "m2.5 15 7 4"}),
        (_Path, {"d": "m2.5 19 7-4"}),
        (_Path, {"d": "M6 13v8"}),
        (_Path, {"d": "m8.5 4 7 4"}),
        (_Path, {"d": "m8.5 8 7-4"}),
    ],
    "astroid": [
        (_Path, {"d": "M12.983 21.186a1 1 0 0 1-1.966 0 10 10 0 0 0-8.203-8.203 1 1 0 0 1 0-1.966 10 10 0 0 0 8.203-8.203 1 1 0 0 1 1.966 0 10 10 0 0 0 8.203 8.203 1 1 0 0 1 0 1.966 10 10 0 0 0-8.203 8.203"}),
    ],
    "at-sign": [
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Path, {"d": "M16 8v5a3 3 0 0 0 6 0v-1a10 10 0 1 0-4 8"}),
    ],
    "at-symbol": [
        (_Path, {"d": "M16.5 12a4.5 4.5 0 1 1-9 0 4.5 4.5 0 0 1 9 0Zm0 0c0 1.657 1.007 3 2.25 3S21 13.657 21 12a9 9 0 1 0-2.636 6.364M16.5 12V8.25"}),
    ],
    "atom": [
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Path, {"d": "M20.2 20.2c2.04-2.03.02-7.36-4.5-11.9-4.54-4.52-9.87-6.54-11.9-4.5-2.04 2.03-.02 7.36 4.5 11.9 4.54 4.52 9.87 6.54 11.9 4.5"}),
        (_Path, {"d": "M15.7 15.7c4.52-4.54 6.54-9.87 4.5-11.9-2.03-2.04-7.36-.02-11.9 4.5-4.52 4.54-6.54 9.87-4.5 11.9 2.03 2.04 7.36.02 11.9-4.5"}),
    ],
    "audio-lines": [
        (_Path, {"d": "M2 10v3"}),
        (_Path, {"d": "M6 6v11"}),
        (_Path, {"d": "M10 3v18"}),
        (_Path, {"d": "M14 8v7"}),
        (_Path, {"d": "M18 5v13"}),
        (_Path, {"d": "M22 10v3"}),
    ],
    "audio-lines-off": [
        (_Path, {"d": "M10 10v11"}),
        (_Path, {"d": "M10 3v1.35"}),
        (_Path, {"d": "M14 14v1"}),
        (_Path, {"d": "M14 8v.35"}),
        (_Path, {"d": "M18 5v7.35"}),
        (_Path, {"d": "M2 10v3"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M22 10v3"}),
        (_Path, {"d": "M6 6v11"}),
    ],
    "audio-lines-x": [
        (_Path, {"d": "M10 3v18"}),
        (_Path, {"d": "M14 8v6.35"}),
        (_Path, {"d": "m17 17 5 5"}),
        (_Path, {"d": "M18 5v8.1"}),
        (_Path, {"d": "M2 10v3"}),
        (_Path, {"d": "M22 10v3"}),
        (_Path, {"d": "m22 17-5 5"}),
        (_Path, {"d": "M6 6v11"}),
    ],
    "audio-waveform": [
        (_Path, {"d": "M2 13a2 2 0 0 0 2-2V7a2 2 0 0 1 4 0v13a2 2 0 0 0 4 0V4a2 2 0 0 1 4 0v13a2 2 0 0 0 4 0v-4a2 2 0 0 1 2-2"}),
    ],
    "avocado": [
        (_Path, {"d": "M13.465 3.464a5 5 0 0 1 7.07 0 5 5 0 0 1 0 7.072c-1.204 1.203-2.38 2.89-2.614 4.577A8 8 0 1 1 8.886 6.08c1.687-.235 3.375-1.41 4.579-2.615"}),
        (_Circle, {"cx": 10, "cy": 14, "r": 3}),
    ],
    "award": [
        (_Path, {"d": "m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686a.5.5 0 0 1-.81-.469l1.514-8.526"}),
        (_Circle, {"cx": 12, "cy": 8, "r": 6}),
    ],
    "axe": [
        (_Path, {"d": "m14 12-8.381 8.38a1 1 0 0 1-3.001-3L11 9"}),
        (_Path, {"d": "M15 15.5a.5.5 0 0 0 .5.5A6.5 6.5 0 0 0 22 9.5a.5.5 0 0 0-.5-.5h-1.672a2 2 0 0 1-1.414-.586l-5.062-5.062a1.205 1.205 0 0 0-1.704 0L9.352 5.648a1.205 1.205 0 0 0 0 1.704l5.062 5.062A2 2 0 0 1 15 13.828z"}),
    ],
    "axis-3-d": [
        (_Path, {"d": "M13.5 10.5 15 9"}),
        (_Path, {"d": "M4 4v15a1 1 0 0 0 1 1h15"}),
        (_Path, {"d": "M4.293 19.707 6 18"}),
        (_Path, {"d": "m9 15 1.5-1.5"}),
    ],
    "axis-3d": [
        (_Path, {"d": "M13.5 10.5 15 9"}),
        (_Path, {"d": "M4 4v15a1 1 0 0 0 1 1h15"}),
        (_Path, {"d": "M4.293 19.707 6 18"}),
        (_Path, {"d": "m9 15 1.5-1.5"}),
    ],
    "azerbaijani-manat": [
        (_Path, {"d": "M12 4v16"}),
        (_Path, {"d": "M18 20v-8a6 6 0 0 0-12 0v8"}),
    ],
    "baby": [
        (_Path, {"d": "M10 16c.5.3 1.2.5 2 .5s1.5-.2 2-.5"}),
        (_Path, {"d": "M15 12h.01"}),
        (_Path, {"d": "M19.38 6.813A9 9 0 0 1 20.8 10.2a2 2 0 0 1 0 3.6 9 9 0 0 1-17.6 0 2 2 0 0 1 0-3.6A9 9 0 0 1 12 3c2 0 3.5 1.1 3.5 2.5s-.9 2.5-2 2.5c-.8 0-1.5-.4-1.5-1"}),
        (_Path, {"d": "M9 12h.01"}),
    ],
    "backpack": [
        (_Path, {"d": "M4 10a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v10a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"}),
        (_Path, {"d": "M8 10h8"}),
        (_Path, {"d": "M8 18h8"}),
        (_Path, {"d": "M8 22v-6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v6"}),
        (_Path, {"d": "M9 6V4a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"}),
    ],
    "backspace": [
        (_Path, {"d": "M12 9.75 14.25 12m0 0 2.25 2.25M14.25 12l2.25-2.25M14.25 12 12 14.25m-2.58 4.92-6.374-6.375a1.125 1.125 0 0 1 0-1.59L9.42 4.83c.21-.211.497-.33.795-.33H19.5a2.25 2.25 0 0 1 2.25 2.25v10.5a2.25 2.25 0 0 1-2.25 2.25h-9.284c-.298 0-.585-.119-.795-.33Z"}),
    ],
    "backward": [
        (_Path, {"d": "M21 16.811c0 .864-.933 1.406-1.683.977l-7.108-4.061a1.125 1.125 0 0 1 0-1.954l7.108-4.061A1.125 1.125 0 0 1 21 8.689v8.122ZM11.25 16.811c0 .864-.933 1.406-1.683.977l-7.108-4.061a1.125 1.125 0 0 1 0-1.954l7.108-4.061a1.125 1.125 0 0 1 1.683.977v8.122Z"}),
    ],
    "bacon": [
        (_Path, {"d": "M2.795 16.804c-.789-.79-1.09-2.018-.442-2.928 1.933-2.713 4.414-1.05 6.145-5.378 1.868-4.67 4.608-2.366 6.592-6.107.218-.412.78-.53 1.11-.2l5.005 5.005c.789.79 1.09 2.018.442 2.928-1.933 2.713-4.414 1.05-6.145 5.378-1.868 4.67-4.608 2.366-6.591 6.107-.22.412-.78.53-1.11.2z"}),
        (_Path, {"d": "M4.5 18.5c2-5 5-2 7-7s5-2 7-7"}),
    ],
    "badge": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
    ],
    "badge-alert": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12.01, "y1": 16, "y2": 16}),
    ],
    "badge-cent": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M12 7v10"}),
        (_Path, {"d": "M15.4 10a4 4 0 1 0 0 4"}),
    ],
    "badge-check": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
    ],
    "badge-dollar-sign": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8"}),
        (_Path, {"d": "M12 18V6"}),
    ],
    "badge-euro": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M7 12h5"}),
        (_Path, {"d": "M15 9.4a4 4 0 1 0 0 5.2"}),
    ],
    "badge-exclamation-point": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12.01, "y1": 16, "y2": 16}),
    ],
    "badge-help": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "badge-indian-rupee": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M8 8h8"}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "m13 17-5-1h1a4 4 0 0 0 0-8"}),
    ],
    "badge-info": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Line, {"x1": 12, "x2": 12, "y1": 16, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12.01, "y1": 8, "y2": 8}),
    ],
    "badge-japanese-yen": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "m9 8 3 3v7"}),
        (_Path, {"d": "m12 11 3-3"}),
        (_Path, {"d": "M9 12h6"}),
        (_Path, {"d": "M9 16h6"}),
    ],
    "badge-minus": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Line, {"x1": 8, "x2": 16, "y1": 12, "y2": 12}),
    ],
    "badge-percent": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "M9 9h.01"}),
        (_Path, {"d": "M15 15h.01"}),
    ],
    "badge-plus": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 16}),
        (_Line, {"x1": 8, "x2": 16, "y1": 12, "y2": 12}),
    ],
    "badge-pound-sterling": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M8 12h4"}),
        (_Path, {"d": "M10 16V9.5a2.5 2.5 0 0 1 5 0"}),
        (_Path, {"d": "M8 16h7"}),
    ],
    "badge-question-mark": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "badge-russian-ruble": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M9 16h5"}),
        (_Path, {"d": "M9 12h5a2 2 0 1 0 0-4h-3v9"}),
    ],
    "badge-swiss-franc": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "M11 17V8h4"}),
        (_Path, {"d": "M11 12h3"}),
        (_Path, {"d": "M9 16h4"}),
    ],
    "badge-turkish-lira": [
        (_Path, {"d": "M11 7v10a5 5 0 0 0 5-5"}),
        (_Path, {"d": "m15 8-6 3"}),
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
    ],
    "badge-x": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Line, {"x1": 15, "x2": 9, "y1": 9, "y2": 15}),
        (_Line, {"x1": 9, "x2": 15, "y1": 9, "y2": 15}),
    ],
    "baggage-claim": [
        (_Path, {"d": "M22 18H6a2 2 0 0 1-2-2V7a2 2 0 0 0-2-2"}),
        (_Path, {"d": "M17 14V4a2 2 0 0 0-2-2h-1a2 2 0 0 0-2 2v10"}),
        (_Rect, {"width": 13, "height": 8, "x": 8, "y": 6, "rx": 1}),
        (_Circle, {"cx": 18, "cy": 20, "r": 2}),
        (_Circle, {"cx": 9, "cy": 20, "r": 2}),
    ],
    "balcony": [
        (_Path, {"d": "M12 8v14"}),
        (_Path, {"d": "M16 15v7"}),
        (_Path, {"d": "M18 15V8A6 6 0 0 0 6 8h12"}),
        (_Path, {"d": "M20 15v5a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-5"}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "M6 8v7"}),
        (_Path, {"d": "M8 15v7"}),
    ],
    "ball-wave": [
        (_Path, {"d": "M2 20c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "M7.757 13.243a2 6 45 1 0 8.486-8.486 2 6 45 1 0-8.486 8.486"}),
        (_Circle, {"cx": 12, "cy": 9, "r": 6}),
    ],
    "balloon": [
        (_Path, {"d": "M12 16v1a2 2 0 0 0 2 2h1a2 2 0 0 1 2 2v1"}),
        (_Path, {"d": "M12 6a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M18 8c0 4-3.5 8-6 8s-6-4-6-8a6 6 0 0 1 12 0"}),
    ],
    "ban": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M4.929 4.929 19.07 19.071"}),
    ],
    "banana": [
        (_Path, {"d": "M4 13c3.5-2 8-2 10 2a5.5 5.5 0 0 1 8 5"}),
        (_Path, {"d": "M5.15 17.89c5.52-1.52 8.65-6.89 7-12C11.55 4 11.5 2 13 2c3.22 0 5 5.5 5 8 0 6.5-4.2 12-10.49 12C5.11 22 2 22 2 20c0-1.5 1.14-1.55 3.15-2.11"}),
    ],
    "bandage": [
        (_Path, {"d": "M10 10.01h.01"}),
        (_Path, {"d": "M10 14.01h.01"}),
        (_Path, {"d": "M14 10.01h.01"}),
        (_Path, {"d": "M14 14.01h.01"}),
        (_Path, {"d": "M18 6v12"}),
        (_Path, {"d": "M6 6v12"}),
        (_Rect, {"x": 2, "y": 6, "width": 20, "height": 12, "rx": 2}),
    ],
    "bangladeshi-taka": [
        (_Path, {"d": "M6 5a2 2 0 0 1 4 0v12a4 4 0 0 0 8 0 2 2 0 0 0-4 0"}),
        (_Path, {"d": "M6 9h12"}),
    ],
    "banknote": [
        (_Rect, {"width": 20, "height": 12, "x": 2, "y": 6, "rx": 2}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
        (_Path, {"d": "M6 12h.01M18 12h.01"}),
    ],
    "banknote-arrow-down": [
        (_Path, {"d": "M12 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5"}),
        (_Path, {"d": "m16 19 3 3 3-3"}),
        (_Path, {"d": "M18 12h.01"}),
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M6 12h.01"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "banknote-arrow-up": [
        (_Path, {"d": "M12 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5"}),
        (_Path, {"d": "M18 12h.01"}),
        (_Path, {"d": "M19 22v-6"}),
        (_Path, {"d": "m22 19-3-3-3 3"}),
        (_Path, {"d": "M6 12h.01"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "banknote-check": [
        (_Path, {"d": "M11.748 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v4.875"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
        (_Path, {"d": "M18 12h.01"}),
        (_Path, {"d": "M6 12h.01"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "banknote-x": [
        (_Path, {"d": "M13 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5"}),
        (_Path, {"d": "m17 17 5 5"}),
        (_Path, {"d": "M18 12h.01"}),
        (_Path, {"d": "m22 17-5 5"}),
        (_Path, {"d": "M6 12h.01"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "banknotes": [
        (_Path, {"d": "M2.25 18.75a60.07 60.07 0 0 1 15.797 2.101c.727.198 1.453-.342 1.453-1.096V18.75M3.75 4.5v.75A.75.75 0 0 1 3 6h-.75m0 0v-.375c0-.621.504-1.125 1.125-1.125H20.25M2.25 6v9m18-10.5v.75c0 .414.336.75.75.75h.75m-1.5-1.5h.375c.621 0 1.125.504 1.125 1.125v9.75c0 .621-.504 1.125-1.125 1.125h-.375m1.5-1.5H21a.75.75 0 0 0-.75.75v.75m0 0H3.75m0 0h-.375a1.125 1.125 0 0 1-1.125-1.125V15m1.5 1.5v-.75A.75.75 0 0 0 3 15h-.75M15 10.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Zm3 0h.008v.008H18V10.5Zm-12 0h.008v.008H6V10.5Z"}),
    ],
    "bar-chart": [
        (_Path, {"d": "M5 21v-6"}),
        (_Path, {"d": "M12 21V9"}),
        (_Path, {"d": "M19 21V3"}),
    ],
    "bar-chart-2": [
        (_Path, {"d": "M5 21v-6"}),
        (_Path, {"d": "M12 21V3"}),
        (_Path, {"d": "M19 21V9"}),
    ],
    "bar-chart-3": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M18 17V9"}),
        (_Path, {"d": "M13 17V5"}),
        (_Path, {"d": "M8 17v-3"}),
    ],
    "bar-chart-4": [
        (_Path, {"d": "M13 17V9"}),
        (_Path, {"d": "M18 17V5"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M8 17v-3"}),
    ],
    "bar-chart-big": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Rect, {"x": 15, "y": 5, "width": 4, "height": 12, "rx": 1}),
        (_Rect, {"x": 7, "y": 8, "width": 4, "height": 9, "rx": 1}),
    ],
    "bar-chart-horizontal": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 16h8"}),
        (_Path, {"d": "M7 11h12"}),
        (_Path, {"d": "M7 6h3"}),
    ],
    "bar-chart-horizontal-big": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Rect, {"x": 7, "y": 13, "width": 9, "height": 4, "rx": 1}),
        (_Rect, {"x": 7, "y": 5, "width": 12, "height": 4, "rx": 1}),
    ],
    "barcode": [
        (_Path, {"d": "M3 5v14"}),
        (_Path, {"d": "M8 5v14"}),
        (_Path, {"d": "M12 5v14"}),
        (_Path, {"d": "M17 5v14"}),
        (_Path, {"d": "M21 5v14"}),
    ],
    "barrel": [
        (_Path, {"d": "M10.5 2a34.5 34.5 0 0 0 0 20"}),
        (_Path, {"d": "M13.5 2a34.5 34.5 0 0 1 0 20"}),
        (_Path, {"d": "M4.67 17h14.67"}),
        (_Path, {"d": "M4.67 7h14.67"}),
        (_Path, {"d": "M6.23 3.06a19 19 0 0 0 0 17.88A2 2 0 0 0 8 22h8a2 2 0 0 0 1.77-1.06 19 19 0 0 0 0-17.88A2 2 0 0 0 16 2H8a2 2 0 0 0-1.77 1.06"}),
    ],
    "bars-2": [
        (_Path, {"d": "M3.75 9h16.5m-16.5 6.75h16.5"}),
    ],
    "bars-3": [
        (_Path, {"d": "M3.75 6.75h16.5M3.75 12h16.5m-16.5 5.25h16.5"}),
    ],
    "bars-3-bottom-left": [
        (_Path, {"d": "M3.75 6.75h16.5M3.75 12h16.5m-16.5 5.25H12"}),
    ],
    "bars-3-bottom-right": [
        (_Path, {"d": "M3.75 6.75h16.5M3.75 12h16.5M12 17.25h8.25"}),
    ],
    "bars-3-center-left": [
        (_Path, {"d": "M3.75 6.75h16.5M3.75 12H12m-8.25 5.25h16.5"}),
    ],
    "bars-4": [
        (_Path, {"d": "M3.75 5.25h16.5m-16.5 4.5h16.5m-16.5 4.5h16.5m-16.5 4.5h16.5"}),
    ],
    "bars-arrow-down": [
        (_Path, {"d": "M3 4.5h14.25M3 9h9.75M3 13.5h9.75m4.5-4.5v12m0 0-3.75-3.75M17.25 21 21 17.25"}),
    ],
    "bars-arrow-up": [
        (_Path, {"d": "M3 4.5h14.25M3 9h9.75M3 13.5h5.25m5.25-.75L17.25 9m0 0L21 12.75M17.25 9v12"}),
    ],
    "baseball": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M2 12A10 10 0 0 0 12 2"}),
        (_Path, {"d": "M22 12a10 10 0 0 0-10 10"}),
        (_Path, {"d": "m11.5 8.5-2-2"}),
        (_Path, {"d": "m14.5 17.5-2-2"}),
        (_Path, {"d": "m17.5 14.5-2-2"}),
        (_Path, {"d": "m8.5 11.5-2-2"}),
    ],
    "baseline": [
        (_Path, {"d": "M4 20h16"}),
        (_Path, {"d": "m6 16 6-12 6 12"}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "basketball": [
        (_Path, {"d": "M19 4.9 5 19.1"}),
        (_Path, {"d": "M2 12A10 10 0 0 0 12 2"}),
        (_Path, {"d": "M22 12a10 10 0 0 0-10 10"}),
        (_Path, {"d": "m5 4.9 14 14.2"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "bath": [
        (_Path, {"d": "M10 4 8 6"}),
        (_Path, {"d": "M17 19v2"}),
        (_Path, {"d": "M2 12h20"}),
        (_Path, {"d": "M7 19v2"}),
        (_Path, {"d": "M9 5 7.621 3.621A2.121 2.121 0 0 0 4 5v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-5"}),
    ],
    "battery": [
        (_Path, {"d": "M22 14v-4"}),
        (_Rect, {"x": 2, "y": 6, "width": 16, "height": 12, "rx": 2}),
    ],
    "battery-0": [
        (_Path, {"d": "M21 10.5h.375c.621 0 1.125.504 1.125 1.125v2.25c0 .621-.504 1.125-1.125 1.125H21M3.75 18h15A2.25 2.25 0 0 0 21 15.75v-6a2.25 2.25 0 0 0-2.25-2.25h-15A2.25 2.25 0 0 0 1.5 9.75v6A2.25 2.25 0 0 0 3.75 18Z"}),
    ],
    "battery-100": [
        (_Path, {"d": "M21 10.5h.375c.621 0 1.125.504 1.125 1.125v2.25c0 .621-.504 1.125-1.125 1.125H21M4.5 10.5H18V15H4.5v-4.5ZM3.75 18h15A2.25 2.25 0 0 0 21 15.75v-6a2.25 2.25 0 0 0-2.25-2.25h-15A2.25 2.25 0 0 0 1.5 9.75v6A2.25 2.25 0 0 0 3.75 18Z"}),
    ],
    "battery-50": [
        (_Path, {"d": "M21 10.5h.375c.621 0 1.125.504 1.125 1.125v2.25c0 .621-.504 1.125-1.125 1.125H21M4.5 10.5h6.75V15H4.5v-4.5ZM3.75 18h15A2.25 2.25 0 0 0 21 15.75v-6a2.25 2.25 0 0 0-2.25-2.25h-15A2.25 2.25 0 0 0 1.5 9.75v6A2.25 2.25 0 0 0 3.75 18Z"}),
    ],
    "battery-charging": [
        (_Path, {"d": "m11 7-3 5h4l-3 5"}),
        (_Path, {"d": "M14.856 6H16a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2.935"}),
        (_Path, {"d": "M22 14v-4"}),
        (_Path, {"d": "M5.14 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h2.936"}),
    ],
    "battery-exclamation-point": [
        (_Path, {"d": "M10 16h.01"}),
        (_Path, {"d": "M10 8v4"}),
        (_Path, {"d": "M14 6h2a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M22 14v-4"}),
        (_Path, {"d": "M6 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h2"}),
    ],
    "battery-full": [
        (_Path, {"d": "M10 10v4"}),
        (_Path, {"d": "M14 10v4"}),
        (_Path, {"d": "M22 14v-4"}),
        (_Path, {"d": "M6 10v4"}),
        (_Rect, {"x": 2, "y": 6, "width": 16, "height": 12, "rx": 2}),
    ],
    "battery-low": [
        (_Path, {"d": "M22 14v-4"}),
        (_Path, {"d": "M6 14v-4"}),
        (_Rect, {"x": 2, "y": 6, "width": 16, "height": 12, "rx": 2}),
    ],
    "battery-medium": [
        (_Path, {"d": "M10 14v-4"}),
        (_Path, {"d": "M22 14v-4"}),
        (_Path, {"d": "M6 14v-4"}),
        (_Rect, {"x": 2, "y": 6, "width": 16, "height": 12, "rx": 2}),
    ],
    "battery-plus": [
        (_Path, {"d": "M10 9v6"}),
        (_Path, {"d": "M12.543 6H16a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-3.605"}),
        (_Path, {"d": "M22 14v-4"}),
        (_Path, {"d": "M7 12h6"}),
        (_Path, {"d": "M7.606 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h3.606"}),
    ],
    "battery-warning": [
        (_Path, {"d": "M10 16h.01"}),
        (_Path, {"d": "M10 8v4"}),
        (_Path, {"d": "M14 6h2a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M22 14v-4"}),
        (_Path, {"d": "M6 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h2"}),
    ],
    "beach-ball": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M19.07 4.93A10 4 135 0 0 4.93 19.07 10 4 135 0 0 19.07 4.93"}),
    ],
    "beaker": [
        (_Path, {"d": "M4.5 3h15"}),
        (_Path, {"d": "M6 3v16a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V3"}),
        (_Path, {"d": "M6 14h12"}),
    ],
    "bean": [
        (_Path, {"d": "M10.165 6.598C9.954 7.478 9.64 8.36 9 9s-1.521.954-2.402 1.165A6 6 0 0 0 8 22c7.732 0 14-6.268 14-14a6 6 0 0 0-11.835-1.402"}),
        (_Path, {"d": "M5.341 10.62a4 4 0 1 0 5.279-5.28"}),
    ],
    "bean-off": [
        (_Path, {"d": "M9 9c-.64.64-1.521.954-2.402 1.165A6 6 0 0 0 8 22a13.96 13.96 0 0 0 9.9-4.1"}),
        (_Path, {"d": "M10.75 5.093A6 6 0 0 1 22 8c0 2.411-.61 4.68-1.683 6.66"}),
        (_Path, {"d": "M5.341 10.62a4 4 0 0 0 6.487 1.208M10.62 5.341a4 4 0 0 1 2.039 2.04"}),
        (_Line, {"x1": 2, "x2": 22, "y1": 2, "y2": 22}),
    ],
    "bed": [
        (_Path, {"d": "M2 4v16"}),
        (_Path, {"d": "M2 8h18a2 2 0 0 1 2 2v10"}),
        (_Path, {"d": "M2 17h20"}),
        (_Path, {"d": "M6 8v9"}),
    ],
    "bed-double": [
        (_Path, {"d": "M2 20v-8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v8"}),
        (_Path, {"d": "M4 10V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v4"}),
        (_Path, {"d": "M12 4v6"}),
        (_Path, {"d": "M2 18h20"}),
    ],
    "bed-single": [
        (_Path, {"d": "M3 20v-8a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v8"}),
        (_Path, {"d": "M5 10V6a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v4"}),
        (_Path, {"d": "M3 18h18"}),
    ],
    "beef": [
        (_Path, {"d": "M16.4 13.7A6.5 6.5 0 1 0 6.28 6.6c-1.1 3.13-.78 3.9-3.18 6.08A3 3 0 0 0 5 18c4 0 8.4-1.8 11.4-4.3"}),
        (_Path, {"d": "m18.5 6 1.754 3.5a6.48 6.48 0 0 1-1.854 8.2C15.4 20.2 11 22 7 22a3 3 0 0 1-2.68-1.66L2.4 16.5"}),
        (_Circle, {"cx": 12.5, "cy": 8.5, "r": 2.5}),
    ],
    "beef-off": [
        (_Path, {"d": "M11.771 6.109a2.5 2.5 0 0 1 3.12 3.12"}),
        (_Path, {"d": "M17.852 12.185a6.5 6.5 0 0 0-9.035-9.04"}),
        (_Path, {"d": "M18.013 18.013C15.029 20.349 10.831 22 7 22a3 3 0 0 1-2.68-1.66L2.4 16.5"}),
        (_Path, {"d": "m18.5 6 2.19 4.5a6.48 6.48 0 0 1-.139 4.393"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M6.355 6.37a7 7 0 0 0-.075.23c-1.1 3.13-.78 3.9-3.18 6.08A3 3 0 0 0 5 18c3.356 0 6.993-1.267 9.85-3.151"}),
    ],
    "beer": [
        (_Path, {"d": "M17 11h1a3 3 0 0 1 0 6h-1"}),
        (_Path, {"d": "M9 12v6"}),
        (_Path, {"d": "M13 12v6"}),
        (_Path, {"d": "M14 7.5c-1 0-1.44.5-3 .5s-2-.5-3-.5-1.72.5-2.5.5a2.5 2.5 0 0 1 0-5c.78 0 1.57.5 2.5.5S9.44 2 11 2s2 1.5 3 1.5 1.72-.5 2.5-.5a2.5 2.5 0 0 1 0 5c-.78 0-1.5-.5-2.5-.5"}),
        (_Path, {"d": "M5 8v12a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V8"}),
    ],
    "beer-off": [
        (_Path, {"d": "M13 13v5"}),
        (_Path, {"d": "M17 11.47V8"}),
        (_Path, {"d": "M17 11h1a3 3 0 0 1 2.745 4.211"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M5 8v12a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2v-3"}),
        (_Path, {"d": "M7.536 7.535C6.766 7.649 6.154 8 5.5 8a2.5 2.5 0 0 1-1.768-4.268"}),
        (_Path, {"d": "M8.727 3.204C9.306 2.767 9.885 2 11 2c1.56 0 2 1.5 3 1.5s1.72-.5 2.5-.5a1 1 0 1 1 0 5c-.78 0-1.5-.5-2.5-.5a3.2 3.2 0 0 0-.842.12"}),
        (_Path, {"d": "M9 14.6V18"}),
    ],
    "belarusian-ruble": [
        (_Path, {"d": "M3 16h10"}),
        (_Path, {"d": "M6 12h9a4 4 0 0 1 0 8H7a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h7"}),
    ],
    "bell": [
        (_Path, {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (_Path, {"d": "M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673C19.41 13.956 18 12.499 18 8A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"}),
    ],
    "bell-alert": [
        (_Path, {"d": "M14.857 17.082a23.848 23.848 0 0 0 5.454-1.31A8.967 8.967 0 0 1 18 9.75V9A6 6 0 0 0 6 9v.75a8.967 8.967 0 0 1-2.312 6.022c1.733.64 3.56 1.085 5.455 1.31m5.714 0a24.255 24.255 0 0 1-5.714 0m5.714 0a3 3 0 1 1-5.714 0M3.124 7.5A8.969 8.969 0 0 1 5.292 3m13.416 0a8.969 8.969 0 0 1 2.168 4.5"}),
    ],
    "bell-check": [
        (_Path, {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (_Path, {"d": "m15 8 2 2 4-4"}),
        (_Path, {"d": "M16.86 4.482A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"}),
        (_Path, {"d": "M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673c-.531-.548-1.075-1.109-1.537-1.873"}),
    ],
    "bell-dot": [
        (_Path, {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (_Path, {"d": "M11.68 2.009A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673c-.824-.85-1.678-1.731-2.21-3.348"}),
        (_Circle, {"cx": 18, "cy": 5, "r": 3}),
    ],
    "bell-electric": [
        (_Path, {"d": "M18.518 17.347A7 7 0 0 1 14 19"}),
        (_Path, {"d": "M18.8 4A11 11 0 0 1 20 9"}),
        (_Path, {"d": "M9 9h.01"}),
        (_Circle, {"cx": 20, "cy": 16, "r": 2}),
        (_Circle, {"cx": 9, "cy": 9, "r": 7}),
        (_Rect, {"x": 4, "y": 16, "width": 10, "height": 6, "rx": 2}),
    ],
    "bell-minus": [
        (_Path, {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (_Path, {"d": "M15 8h6"}),
        (_Path, {"d": "M16.243 3.757A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673A9.4 9.4 0 0 1 18.667 12"}),
    ],
    "bell-off": [
        (_Path, {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (_Path, {"d": "M17 17H4a1 1 0 0 1-.74-1.673C4.59 13.956 6 12.499 6 8a6 6 0 0 1 .258-1.742"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8.668 3.01A6 6 0 0 1 18 8c0 2.687.77 4.653 1.707 6.05"}),
    ],
    "bell-plus": [
        (_Path, {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (_Path, {"d": "M15 8h6"}),
        (_Path, {"d": "M18 5v6"}),
        (_Path, {"d": "M20.002 14.464a9 9 0 0 0 .738.863A1 1 0 0 1 20 17H4a1 1 0 0 1-.74-1.673C4.59 13.956 6 12.499 6 8a6 6 0 0 1 8.75-5.332"}),
    ],
    "bell-ring": [
        (_Path, {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (_Path, {"d": "M22 8c0-2.3-.8-4.3-2-6"}),
        (_Path, {"d": "M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673C19.41 13.956 18 12.499 18 8A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"}),
        (_Path, {"d": "M4 2C2.8 3.7 2 5.7 2 8"}),
    ],
    "bell-slash": [
        (_Path, {"d": "M9.143 17.082a24.248 24.248 0 0 0 3.844.148m-3.844-.148a23.856 23.856 0 0 1-5.455-1.31 8.964 8.964 0 0 0 2.3-5.542m3.155 6.852a3 3 0 0 0 5.667 1.97m1.965-2.277L21 21m-4.225-4.225a23.81 23.81 0 0 0 3.536-1.003A8.967 8.967 0 0 1 18 9.75V9A6 6 0 0 0 6.53 6.53m10.245 10.245L6.53 6.53M3 3l3.53 3.53"}),
    ],
    "bell-snooze": [
        (_Path, {"d": "M14.857 17.082a23.848 23.848 0 0 0 5.454-1.31A8.967 8.967 0 0 1 18 9.75V9A6 6 0 0 0 6 9v.75a8.967 8.967 0 0 1-2.312 6.022c1.733.64 3.56 1.085 5.455 1.31m5.714 0a24.255 24.255 0 0 1-5.714 0m5.714 0a3 3 0 1 1-5.714 0M10.5 8.25h3l-3 4.5h3"}),
    ],
    "between-horizonal-end": [
        (_Rect, {"width": 13, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Path, {"d": "m22 15-3-3 3-3"}),
        (_Rect, {"width": 13, "height": 7, "x": 3, "y": 14, "rx": 1}),
    ],
    "between-horizonal-start": [
        (_Rect, {"width": 13, "height": 7, "x": 8, "y": 3, "rx": 1}),
        (_Path, {"d": "m2 9 3 3-3 3"}),
        (_Rect, {"width": 13, "height": 7, "x": 8, "y": 14, "rx": 1}),
    ],
    "between-horizontal-end": [
        (_Rect, {"width": 13, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Path, {"d": "m22 15-3-3 3-3"}),
        (_Rect, {"width": 13, "height": 7, "x": 3, "y": 14, "rx": 1}),
    ],
    "between-horizontal-start": [
        (_Rect, {"width": 13, "height": 7, "x": 8, "y": 3, "rx": 1}),
        (_Path, {"d": "m2 9 3 3-3 3"}),
        (_Rect, {"width": 13, "height": 7, "x": 8, "y": 14, "rx": 1}),
    ],
    "between-vertical-end": [
        (_Rect, {"width": 7, "height": 13, "x": 3, "y": 3, "rx": 1}),
        (_Path, {"d": "m9 22 3-3 3 3"}),
        (_Rect, {"width": 7, "height": 13, "x": 14, "y": 3, "rx": 1}),
    ],
    "between-vertical-start": [
        (_Rect, {"width": 7, "height": 13, "x": 3, "y": 8, "rx": 1}),
        (_Path, {"d": "m15 2-3 3-3-3"}),
        (_Rect, {"width": 7, "height": 13, "x": 14, "y": 8, "rx": 1}),
    ],
    "biceps-flexed": [
        (_Path, {"d": "M12.409 13.017A5 5 0 0 1 22 15c0 3.866-4 7-9 7-4.077 0-8.153-.82-10.371-2.462-.426-.316-.631-.832-.62-1.362C2.118 12.723 2.627 2 10 2a3 3 0 0 1 3 3 2 2 0 0 1-2 2c-1.105 0-1.64-.444-2-1"}),
        (_Path, {"d": "M15 14a5 5 0 0 0-7.584 2"}),
        (_Path, {"d": "M9.964 6.825C8.019 7.977 9.5 13 8 15"}),
    ],
    "big-wave": [
        (_Path, {"d": "M2 14c.6.5 1.2 1 2.5 1 .633 0 1.106-.128 1.5-.32"}),
        (_Path, {"d": "M2 20c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "M2 7.383C4.583 5.313 6.397 3 10 3c1.984 0 3.63 1.083 3.946 2.504.06.27-.17.496-.446.496a1 1 0 1 0 0 9c3 0 3-2 6-2 1.3 0 1.9.5 2.5 1"}),
    ],
    "bike": [
        (_Path, {"d": "M12 17.5v-2.672a2 2 0 0 0-.586-1.414l-2.006-2.006a.5.5 0 0 1 .053-.754l3.116-2.337a.5.5 0 0 1 .716.123l1.113 1.67a2 2 0 0 0 1.664.89H17"}),
        (_Circle, {"cx": 16, "cy": 5, "r": 1, "fill": "currentColor"}),
        (_Circle, {"cx": 18.5, "cy": 17.5, "r": 3.5}),
        (_Circle, {"cx": 5.5, "cy": 17.5, "r": 3.5}),
    ],
    "binary": [
        (_Rect, {"x": 14, "y": 14, "width": 4, "height": 6, "rx": 2}),
        (_Rect, {"x": 6, "y": 4, "width": 4, "height": 6, "rx": 2}),
        (_Path, {"d": "M6 20h4"}),
        (_Path, {"d": "M14 10h4"}),
        (_Path, {"d": "M6 14h2v6"}),
        (_Path, {"d": "M14 4h2v6"}),
    ],
    "binoculars": [
        (_Path, {"d": "M10 10h4"}),
        (_Path, {"d": "M19 7V4a1 1 0 0 0-1-1h-2a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M20 21a2 2 0 0 0 2-2v-3.851c0-1.39-2-2.962-2-4.829V8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v11a2 2 0 0 0 2 2z"}),
        (_Path, {"d": "M22 16H2"}),
        (_Path, {"d": "M4 21a2 2 0 0 1-2-2v-3.851c0-1.39 2-2.962 2-4.829V8a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v11a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M9 7V4a1 1 0 0 0-1-1H6a1 1 0 0 0-1 1v3"}),
    ],
    "biohazard": [
        (_Circle, {"cx": 12, "cy": 11.9, "r": 2}),
        (_Path, {"d": "M6.7 3.4c-.9 2.5 0 5.2 2.2 6.7C6.5 9 3.7 9.6 2 11.6"}),
        (_Path, {"d": "m8.9 10.1 1.4.8"}),
        (_Path, {"d": "M17.3 3.4c.9 2.5 0 5.2-2.2 6.7 2.4-1.2 5.2-.6 6.9 1.5"}),
        (_Path, {"d": "m15.1 10.1-1.4.8"}),
        (_Path, {"d": "M16.7 20.8c-2.6-.4-4.6-2.6-4.7-5.3-.2 2.6-2.1 4.8-4.7 5.2"}),
        (_Path, {"d": "M12 13.9v1.6"}),
        (_Path, {"d": "M13.5 5.4q-1.5-.3-3 0"}),
        (_Path, {"d": "M17 16.4c.7-.7 1.2-1.6 1.5-2.5"}),
        (_Path, {"d": "M5.5 13.9c.3.9.8 1.8 1.5 2.5"}),
    ],
    "bird": [
        (_Path, {"d": "M16 7h.01"}),
        (_Path, {"d": "M3.4 18H12a8 8 0 0 0 8-8V7a4 4 0 0 0-7.28-2.3L2 20"}),
        (_Path, {"d": "m20 7 2 .5-2 .5"}),
        (_Path, {"d": "M10 18v3"}),
        (_Path, {"d": "M14 17.75V21"}),
        (_Path, {"d": "M7 18a6 6 0 0 0 3.84-10.61"}),
    ],
    "birdhouse": [
        (_Path, {"d": "M12 18v4"}),
        (_Path, {"d": "m17 18 1.956-11.468"}),
        (_Path, {"d": "m3 8 7.82-5.615a2 2 0 0 1 2.36 0L21 8"}),
        (_Path, {"d": "M4 18h16"}),
        (_Path, {"d": "M7 18 5.044 6.532"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 2}),
    ],
    "bitcoin": [
        (_Path, {"d": "M11.767 19.089c4.924.868 6.14-6.025 1.216-6.894m-1.216 6.894L5.86 18.047m5.908 1.042-.347 1.97m1.563-8.864c4.924.869 6.14-6.025 1.215-6.893m-1.215 6.893-3.94-.694m5.155-6.2L8.29 4.26m5.908 1.042.348-1.97M7.48 20.364l3.126-17.727"}),
    ],
    "blend": [
        (_Circle, {"cx": 15, "cy": 9, "r": 7}),
        (_Circle, {"cx": 9, "cy": 15, "r": 7}),
    ],
    "blender": [
        (_Path, {"d": "M8 14a2 2 0 0 0-1.963 1.615l-1.018 5.193A1 1 0 0 0 6 22h12a1 1 0 0 0 .981-1.192l-1.018-5.193A2 2 0 0 0 16 14z"}),
        (_Path, {"d": "m17 2-1 12"}),
        (_Path, {"d": "M8.006 14 7 2"}),
        (_Path, {"d": "M7.565 8.787A5 5 0 0 0 12 8a5 5 0 0 1 4.56-.75"}),
        (_Path, {"d": "M19 2H5a2 2 0 0 0-2 2v5a2 2 0 0 0 .688 1.5"}),
        (_Path, {"d": "M12 18h.01"}),
    ],
    "blinds": [
        (_Path, {"d": "M3 3h18"}),
        (_Path, {"d": "M20 7H8"}),
        (_Path, {"d": "M20 11H8"}),
        (_Path, {"d": "M10 19h10"}),
        (_Path, {"d": "M8 15h12"}),
        (_Path, {"d": "M4 3v14"}),
        (_Circle, {"cx": 4, "cy": 19, "r": 2}),
    ],
    "blocks": [
        (_Path, {"d": "M10 22V7a1 1 0 0 0-1-1H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-5a1 1 0 0 0-1-1H2"}),
        (_Rect, {"x": 14, "y": 2, "width": 8, "height": 8, "rx": 1}),
    ],
    "bluetooth": [
        (_Path, {"d": "m7 7 10 10-5 5V2l5 5L7 17"}),
    ],
    "bluetooth-connected": [
        (_Path, {"d": "m7 7 10 10-5 5V2l5 5L7 17"}),
        (_Line, {"x1": 18, "x2": 21, "y1": 12, "y2": 12}),
        (_Line, {"x1": 3, "x2": 6, "y1": 12, "y2": 12}),
    ],
    "bluetooth-off": [
        (_Path, {"d": "m17 17-5 5V12l-5 5"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M14.5 9.5 17 7l-5-5v4.5"}),
    ],
    "bluetooth-searching": [
        (_Path, {"d": "m7 7 10 10-5 5V2l5 5L7 17"}),
        (_Path, {"d": "M20.83 14.83a4 4 0 0 0 0-5.66"}),
        (_Path, {"d": "M18 12h.01"}),
    ],
    "bold": [
        (_Path, {"d": "M6 12h9a4 4 0 0 1 0 8H7a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h7a4 4 0 0 1 0 8"}),
    ],
    "bolt": [
        (_Path, {"d": "M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
    ],
    "bolt-slash": [
        (_Path, {"d": "M11.412 15.655 9.75 21.75l3.745-4.012M9.257 13.5H3.75l2.659-2.849m2.048-2.194L14.25 2.25 12 10.5h8.25l-4.707 5.043M8.457 8.457 3 3m5.457 5.457 7.086 7.086m0 0L21 21"}),
    ],
    "bomb": [
        (_Circle, {"cx": 11, "cy": 13, "r": 9}),
        (_Path, {"d": "M14.35 4.65 16.3 2.7a2.41 2.41 0 0 1 3.4 0l1.6 1.6a2.4 2.4 0 0 1 0 3.4l-1.95 1.95"}),
        (_Path, {"d": "m22 2-1.5 1.5"}),
    ],
    "bone": [
        (_Path, {"d": "M17 10c.7-.7 1.69 0 2.5 0a2.5 2.5 0 1 0 0-5 .5.5 0 0 1-.5-.5 2.5 2.5 0 1 0-5 0c0 .81.7 1.8 0 2.5l-7 7c-.7.7-1.69 0-2.5 0a2.5 2.5 0 0 0 0 5c.28 0 .5.22.5.5a2.5 2.5 0 1 0 5 0c0-.81-.7-1.8 0-2.5Z"}),
    ],
    "bone-fracture": [
        (_Path, {"d": "M14 4.5a1 1 0 0 1 5 0 .5.5 0 0 0 .5.5 1 1 0 0 1 0 5c-.81 0-1.8-.7-2.5 0l-1.958 1.957a.15.15 0 0 1-.252-.072l-.493-2.07a.15.15 0 0 0-.111-.112l-2.072-.494a.15.15 0 0 1-.072-.252L14 7c.7-.7 0-1.69 0-2.5"}),
        (_Path, {"d": "m16 20-1-2"}),
        (_Path, {"d": "m20 16-2-1"}),
        (_Path, {"d": "m4 8 2 1"}),
        (_Path, {"d": "m8 4 1 2"}),
        (_Path, {"d": "M9.698 14.19a.15.15 0 0 0 .112.112l2.074.489a.15.15 0 0 1 .072.252L10 17c-.7.7 0 1.69 0 2.5a1 1 0 0 1-5 0 .495.495 0 0 0-.5-.5 1 1 0 0 1 0-5c.81 0 1.8.7 2.5 0l1.956-1.957a.15.15 0 0 1 .252.072z"}),
    ],
    "book": [
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
    ],
    "book-a": [
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "m8 13 4-7 4 7"}),
        (_Path, {"d": "M9.1 11h5.7"}),
    ],
    "book-alert": [
        (_Path, {"d": "M12 13h.01"}),
        (_Path, {"d": "M12 6v3"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
    ],
    "book-audio": [
        (_Path, {"d": "M12 6v7"}),
        (_Path, {"d": "M16 8v3"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "M8 8v3"}),
    ],
    "book-bookmark": [
        (_Path, {"d": "M10 2v7.751a.25.25 0 0 0 .407.195l2.28-1.834a.5.5 0 0 1 .627 0l2.28 1.834A.25.25 0 0 0 16 9.751V2"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
    ],
    "book-check": [
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "m9 9.5 2 2 4-4"}),
    ],
    "book-copy": [
        (_Path, {"d": "M5 7a2 2 0 0 0-2 2v11"}),
        (_Path, {"d": "M5.803 18H5a2 2 0 0 0 0 4h9.5a.5.5 0 0 0 .5-.5V21"}),
        (_Path, {"d": "M9 15V4a2 2 0 0 1 2-2h9.5a.5.5 0 0 1 .5.5v14a.5.5 0 0 1-.5.5H11a2 2 0 0 1 0-4h10"}),
    ],
    "book-dashed": [
        (_Path, {"d": "M12 17h1.5"}),
        (_Path, {"d": "M12 22h1.5"}),
        (_Path, {"d": "M12 2h1.5"}),
        (_Path, {"d": "M17.5 22H19a1 1 0 0 0 1-1"}),
        (_Path, {"d": "M17.5 2H19a1 1 0 0 1 1 1v1.5"}),
        (_Path, {"d": "M20 14v3h-2.5"}),
        (_Path, {"d": "M20 8.5V10"}),
        (_Path, {"d": "M4 10V8.5"}),
        (_Path, {"d": "M4 19.5V14"}),
        (_Path, {"d": "M4 4.5A2.5 2.5 0 0 1 6.5 2H8"}),
        (_Path, {"d": "M8 22H6.5a1 1 0 0 1 0-5H8"}),
    ],
    "book-down": [
        (_Path, {"d": "M12 13V7"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "m9 10 3 3 3-3"}),
    ],
    "book-exclamation-point": [
        (_Path, {"d": "M12 13h.01"}),
        (_Path, {"d": "M12 6v3"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
    ],
    "book-headphones": [
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "M8 12v-2a4 4 0 0 1 8 0v2"}),
        (_Circle, {"cx": 15, "cy": 12, "r": 1}),
        (_Circle, {"cx": 9, "cy": 12, "r": 1}),
    ],
    "book-heart": [
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "M8.62 9.8A2.25 2.25 0 1 1 12 6.836a2.25 2.25 0 1 1 3.38 2.966l-2.626 2.856a.998.998 0 0 1-1.507 0z"}),
    ],
    "book-image": [
        (_Path, {"d": "m20 13.7-2.1-2.1a2 2 0 0 0-2.8 0L9.7 17"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 2}),
    ],
    "book-key": [
        (_Path, {"d": "M13 2H6.5A2.5 2.5 0 0 0 4 4.5v15"}),
        (_Path, {"d": "M17 2v6"}),
        (_Path, {"d": "M17 4h2"}),
        (_Path, {"d": "M20 15.2V21a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Circle, {"cx": 17, "cy": 10, "r": 2}),
    ],
    "book-lock": [
        (_Path, {"d": "M18 6V4a2 2 0 1 0-4 0v2"}),
        (_Path, {"d": "M20 15v6a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H10"}),
        (_Rect, {"x": 12, "y": 6, "width": 8, "height": 5, "rx": 1}),
    ],
    "book-marked": [
        (_Path, {"d": "M10 2v7.751a.25.25 0 0 0 .407.195l2.28-1.834a.5.5 0 0 1 .627 0l2.28 1.834A.25.25 0 0 0 16 9.751V2"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
    ],
    "book-minus": [
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "M9 10h6"}),
    ],
    "book-open": [
        (_Path, {"d": "M12 5v16"}),
        (_Path, {"d": "M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z"}),
    ],
    "book-open-check": [
        (_Path, {"d": "M12 5v16"}),
        (_Path, {"d": "m16 12 2 2 4-4"}),
        (_Path, {"d": "M22 6V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2h4.001A2 2 0 0 0 22 17v-1.344"}),
    ],
    "book-open-text": [
        (_Path, {"d": "M12 5v16"}),
        (_Path, {"d": "M16 13h2"}),
        (_Path, {"d": "M16 9h2"}),
        (_Path, {"d": "M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z"}),
        (_Path, {"d": "M6 13h2"}),
        (_Path, {"d": "M6 9h2"}),
    ],
    "book-plus": [
        (_Path, {"d": "M12 7v6"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "M9 10h6"}),
    ],
    "book-search": [
        (_Path, {"d": "M11 22H5.5a1 1 0 0 1 0-5h4.501"}),
        (_Path, {"d": "m21 22-1.879-1.878"}),
        (_Path, {"d": "M3 19.5v-15A2.5 2.5 0 0 1 5.5 2H18a1 1 0 0 1 1 1v8"}),
        (_Circle, {"cx": 17, "cy": 18, "r": 3}),
    ],
    "book-template": [
        (_Path, {"d": "M12 17h1.5"}),
        (_Path, {"d": "M12 22h1.5"}),
        (_Path, {"d": "M12 2h1.5"}),
        (_Path, {"d": "M17.5 22H19a1 1 0 0 0 1-1"}),
        (_Path, {"d": "M17.5 2H19a1 1 0 0 1 1 1v1.5"}),
        (_Path, {"d": "M20 14v3h-2.5"}),
        (_Path, {"d": "M20 8.5V10"}),
        (_Path, {"d": "M4 10V8.5"}),
        (_Path, {"d": "M4 19.5V14"}),
        (_Path, {"d": "M4 4.5A2.5 2.5 0 0 1 6.5 2H8"}),
        (_Path, {"d": "M8 22H6.5a1 1 0 0 1 0-5H8"}),
    ],
    "book-text": [
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "M8 11h8"}),
        (_Path, {"d": "M8 7h6"}),
    ],
    "book-type": [
        (_Path, {"d": "M10 13h4"}),
        (_Path, {"d": "M12 6v7"}),
        (_Path, {"d": "M16 8V6H8v2"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
    ],
    "book-up": [
        (_Path, {"d": "M12 13V7"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "m9 10 3-3 3 3"}),
    ],
    "book-up-2": [
        (_Path, {"d": "M12 13V7"}),
        (_Path, {"d": "M18 2h1a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2"}),
        (_Path, {"d": "m9 10 3-3 3 3"}),
        (_Path, {"d": "m9 5 3-3 3 3"}),
    ],
    "book-user": [
        (_Path, {"d": "M15 13a3 3 0 1 0-6 0"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Circle, {"cx": 12, "cy": 8, "r": 2}),
    ],
    "book-x": [
        (_Path, {"d": "m14.5 7.5-5 5"}),
        (_Path, {"d": "M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"}),
        (_Path, {"d": "m9.5 7.5 5 5"}),
    ],
    "bookmark": [
        (_Path, {"d": "M17 3a2 2 0 0 1 2 2v15a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5a2 2 0 0 1 2-2z"}),
    ],
    "bookmark-check": [
        (_Path, {"d": "M17 3a2 2 0 0 1 2 2v15a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5a2 2 0 0 1 2-2z"}),
        (_Path, {"d": "m9 10 2 2 4-4"}),
    ],
    "bookmark-minus": [
        (_Path, {"d": "M15 10H9"}),
        (_Path, {"d": "M17 3a2 2 0 0 1 2 2v15a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5a2 2 0 0 1 2-2z"}),
    ],
    "bookmark-off": [
        (_Path, {"d": "M19 19v1a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8.656 3H17a2 2 0 0 1 2 2v8.344"}),
    ],
    "bookmark-plus": [
        (_Path, {"d": "M12 7v6"}),
        (_Path, {"d": "M15 10H9"}),
        (_Path, {"d": "M17 3a2 2 0 0 1 2 2v15a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5a2 2 0 0 1 2-2z"}),
    ],
    "bookmark-slash": [
        (_Path, {"d": "m3 3 1.664 1.664M21 21l-1.5-1.5m-5.485-1.242L12 17.25 4.5 21V8.742m.164-4.078a2.15 2.15 0 0 1 1.743-1.342 48.507 48.507 0 0 1 11.186 0c1.1.128 1.907 1.077 1.907 2.185V19.5M4.664 4.664 19.5 19.5"}),
    ],
    "bookmark-square": [
        (_Path, {"d": "M16.5 3.75V16.5L12 14.25 7.5 16.5V3.75m9 0H18A2.25 2.25 0 0 1 20.25 6v12A2.25 2.25 0 0 1 18 20.25H6A2.25 2.25 0 0 1 3.75 18V6A2.25 2.25 0 0 1 6 3.75h1.5m9 0h-9"}),
    ],
    "bookmark-x": [
        (_Path, {"d": "m14.5 7.5-5 5"}),
        (_Path, {"d": "M17 3a2 2 0 0 1 2 2v15a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5a2 2 0 0 1 2-2z"}),
        (_Path, {"d": "m9.5 7.5 5 5"}),
    ],
    "boom-box": [
        (_Path, {"d": "M4 9V5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v4"}),
        (_Path, {"d": "M8 8v1"}),
        (_Path, {"d": "M12 8v1"}),
        (_Path, {"d": "M16 8v1"}),
        (_Rect, {"width": 20, "height": 12, "x": 2, "y": 9, "rx": 2}),
        (_Circle, {"cx": 8, "cy": 15, "r": 2}),
        (_Circle, {"cx": 16, "cy": 15, "r": 2}),
    ],
    "bot": [
        (_Path, {"d": "M12 8V4H8"}),
        (_Rect, {"width": 16, "height": 12, "x": 4, "y": 8, "rx": 2}),
        (_Path, {"d": "M2 14h2"}),
        (_Path, {"d": "M20 14h2"}),
        (_Path, {"d": "M15 13v2"}),
        (_Path, {"d": "M9 13v2"}),
    ],
    "bot-check": [
        (_Path, {"d": "M12 8V4H8"}),
        (_Path, {"d": "M15 13v2"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
        (_Path, {"d": "M2 14h2"}),
        (_Path, {"d": "M20 13.5V10a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h6"}),
        (_Path, {"d": "M9 13v2"}),
    ],
    "bot-message-square": [
        (_Path, {"d": "M12 6V2H8"}),
        (_Path, {"d": "M15 11v2"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M20 12h2"}),
        (_Path, {"d": "M20 16a2 2 0 0 1-2 2H8.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 4 20.286V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M9 11v2"}),
    ],
    "bot-minus": [
        (_Path, {"d": "M12 8V4H8"}),
        (_Path, {"d": "M15 13v2"}),
        (_Path, {"d": "M2 14h2"}),
        (_Path, {"d": "M20 15v-5a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h6"}),
        (_Path, {"d": "M22 19h-6"}),
        (_Path, {"d": "M9 13v2"}),
    ],
    "bot-off": [
        (_Path, {"d": "M13.67 8H18a2 2 0 0 1 2 2v4.33"}),
        (_Path, {"d": "M2 14h2"}),
        (_Path, {"d": "M20 14h2"}),
        (_Path, {"d": "M22 22 2 2"}),
        (_Path, {"d": "M8 8H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h12a2 2 0 0 0 1.414-.586"}),
        (_Path, {"d": "M9 13v2"}),
        (_Path, {"d": "M9.67 4H12v2.33"}),
    ],
    "bot-plus": [
        (_Path, {"d": "M12 8V4H8"}),
        (_Path, {"d": "M15 13v2"}),
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M2 14h2"}),
        (_Path, {"d": "M20 12v-2a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h6"}),
        (_Path, {"d": "M22 19h-6"}),
        (_Path, {"d": "M9 13v2"}),
    ],
    "bot-x": [
        (_Path, {"d": "M12 8V4H8"}),
        (_Path, {"d": "M15 13v1.5"}),
        (_Path, {"d": "m18 17 4 4"}),
        (_Path, {"d": "M2 14h2"}),
        (_Path, {"d": "M20 13.5V10a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h8"}),
        (_Path, {"d": "m22 17-4 4"}),
        (_Path, {"d": "M9 13v2"}),
    ],
    "bottle-wine": [
        (_Path, {"d": "M10 3a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v2a6 6 0 0 0 1.2 3.6l.6.8A6 6 0 0 1 17 13v8a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1v-8a6 6 0 0 1 1.2-3.6l.6-.8A6 6 0 0 0 10 5z"}),
        (_Path, {"d": "M17 13h-4a1 1 0 0 0-1 1v3a1 1 0 0 0 1 1h4"}),
    ],
    "bow-arrow": [
        (_Path, {"d": "M17 3h4v4"}),
        (_Path, {"d": "M18.575 11.082a13 13 0 0 1 1.048 9.027 1.17 1.17 0 0 1-1.914.597L14 17"}),
        (_Path, {"d": "M7 10 3.29 6.29a1.17 1.17 0 0 1 .6-1.91 13 13 0 0 1 9.03 1.05"}),
        (_Path, {"d": "M7 14a1.7 1.7 0 0 0-1.207.5l-2.646 2.646A.5.5 0 0 0 3.5 18H5a1 1 0 0 1 1 1v1.5a.5.5 0 0 0 .854.354L9.5 18.207A1.7 1.7 0 0 0 10 17v-2a1 1 0 0 0-1-1z"}),
        (_Path, {"d": "M9.707 14.293 21 3"}),
    ],
    "bowl-chopsticks": [
        (_Path, {"d": "m14 12 4-9"}),
        (_Path, {"d": "m22 5-4 7"}),
        (_Path, {"d": "M4 12a1 1 0 0 0-.99 1.133A9 9 0 0 0 12 21a9 9 0 0 0 8.99-7.867A1 1 0 0 0 20 12z"}),
        (_Path, {"d": "M5 11.95a3.5 3.5 0 1 1 5 0"}),
        (_Path, {"d": "M7 21h10"}),
    ],
    "bowling": [
        (_Path, {"d": "M10 14h.01"}),
        (_Path, {"d": "M11.09 6.07a8 8 0 1 0 .32 15.81"}),
        (_Path, {"d": "M15 5c0 1.5 1 2 1 4s-2 4-2 7c0 3.057 1.11 4.945 1.633 5.666a.85.85 0 0 0 .696.334h3.257a.85.85 0 0 0 .68-.315C20.812 20.98 22 19.084 22 16c0-3-2-5-2-7s1-2.5 1-4a3 3 0 0 0-6 0"}),
        (_Path, {"d": "M16 9h4"}),
        (_Path, {"d": "M6 13h.01"}),
        (_Path, {"d": "M9 10h.01"}),
    ],
    "box": [
        (_Path, {"d": "M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"}),
        (_Path, {"d": "m3.3 7 8.7 5 8.7-5"}),
        (_Path, {"d": "M12 22V12"}),
    ],
    "box-dashed": [
        (_Path, {"d": "M12 12v3"}),
        (_Path, {"d": "M12 22v-3"}),
        (_Path, {"d": "m18.268 18.732 1.732-1a2 2 0 0 0 1-1.733V14"}),
        (_Path, {"d": "M20.7 7 18 8.552"}),
        (_Path, {"d": "M21 10V8a2 2 0 0 0-1-1.73l-1.732-1"}),
        (_Path, {"d": "M3 10V8a2 2 0 0 1 1-1.73l1.732-1"}),
        (_Path, {"d": "M3.3 7 6 8.552"}),
        (_Path, {"d": "m5.732 18.732-1.732-1A2 2 0 0 1 3 16v-2"}),
        (_Path, {"d": "m9.268 20.732 1.732 1a2 2 0 0 0 2-.002l1.732-.998"}),
        (_Path, {"d": "m9.268 3.27 1.732-1a2 2 0 0 1 2 0l1.732 1"}),
        (_Path, {"d": "m9.468 10.54 2.533 1.462 2.533-1.463"}),
    ],
    "box-select": [
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M9 3h1"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M21 14v1"}),
    ],
    "boxes": [
        (_Path, {"d": "M2.97 12.92A2 2 0 0 0 2 14.63v3.24a2 2 0 0 0 .97 1.71l3 1.8a2 2 0 0 0 2.06 0L12 19v-5.5l-5-3z"}),
        (_Path, {"d": "m7 16.5-4.74-2.85"}),
        (_Path, {"d": "m7 16.5 5-3"}),
        (_Path, {"d": "M7 16.5v5.17"}),
        (_Path, {"d": "M12 13.5V19l3.97 2.38a2 2 0 0 0 2.06 0l3-1.8a2 2 0 0 0 .97-1.71v-3.24a2 2 0 0 0-.97-1.71L17 10.5z"}),
        (_Path, {"d": "m17 16.5-5-3"}),
        (_Path, {"d": "m17 16.5 4.74-2.85"}),
        (_Path, {"d": "M17 16.5v5.17"}),
        (_Path, {"d": "M7.97 4.42A2 2 0 0 0 7 6.13v4.37l5 3 5-3V6.13a2 2 0 0 0-.97-1.71l-3-1.8a2 2 0 0 0-2.06 0z"}),
        (_Path, {"d": "M12 8 7.26 5.15"}),
        (_Path, {"d": "m12 8 4.74-2.85"}),
        (_Path, {"d": "M12 13.5V8"}),
    ],
    "boxes-linked": [
        (_Path, {"d": "M14 6h2a2 2 0 0 1 2 2v5"}),
        (_Path, {"d": "M14.21 15.202 18 17.4V22"}),
        (_Path, {"d": "M14.796 14.611A1.6 1.6 0 0 0 14 15.995v3.013a1.6 1.6 0 0 0 .797 1.384l2.4 1.392a1.6 1.6 0 0 0 1.606 0l2.4-1.392A1.6 1.6 0 0 0 22 19.008v-3.013a1.6 1.6 0 0 0-.796-1.384l-2.4-1.394a1.6 1.6 0 0 0-1.514-.051z"}),
        (_Path, {"d": "m18 17.4 3.79-2.198"}),
        (_Path, {"d": "M2.21 4.202 6 6.4V16a2 2 0 0 0 2 2h2"}),
        (_Path, {"d": "M2.796 3.611A1.6 1.6 0 0 0 2 4.995v3.013a1.6 1.6 0 0 0 .797 1.384l2.4 1.392a1.6 1.6 0 0 0 1.606 0l2.4-1.392A1.6 1.6 0 0 0 10 8.008V4.995a1.6 1.6 0 0 0-.796-1.384l-2.4-1.394a1.6 1.6 0 0 0-1.514-.052z"}),
        (_Path, {"d": "m6 6.4 3.79-2.198"}),
    ],
    "boxing-glove": [
        (_Path, {"d": "M12 17h3"}),
        (_Path, {"d": "M5 7a2 2 0 0 0-2 2v2.5a5.5 5.5 0 0 0 4.1 5.32c.501.132.9.554.9 1.072V20a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2v-2a1 1 0 0 1 .293-.707C20.293 16.293 21 14 21 12V7a5 5 0 0 0-5-5h-4a5 5 0 0 0-5 5z"}),
        (_Path, {"d": "M7 7v4"}),
    ],
    "braces": [
        (_Path, {"d": "M8 3H7a2 2 0 0 0-2 2v5a2 2 0 0 1-2 2 2 2 0 0 1 2 2v5c0 1.1.9 2 2 2h1"}),
        (_Path, {"d": "M16 21h1a2 2 0 0 0 2-2v-5c0-1.1.9-2 2-2a2 2 0 0 1-2-2V5a2 2 0 0 0-2-2h-1"}),
    ],
    "braces-sigma": [
        (_Path, {"d": "M15 9a1 1 0 0 0-.999-1H9.499a.5.5 0 0 0-.416.777l1.774 2.67a1 1 0 0 1 0 1.107l-1.774 2.67a.5.5 0 0 0 .416.776h4.602a.9.9 0 0 0 .9-.9"}),
        (_Path, {"d": "M17 21h1a2 2 0 0 0 2-2v-5a2 2 0 0 1 2-2 2 2 0 0 1-2-2V5a2 2 0 0 0-2-2h-1"}),
        (_Path, {"d": "M7 3H6a2 2 0 0 0-2 2v5a2 2 0 0 1-2 2 2 2 0 0 1 2 2v5a2 2 0 0 0 2 2h1"}),
    ],
    "brackets": [
        (_Path, {"d": "M16 3h3a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1h-3"}),
        (_Path, {"d": "M8 21H5a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h3"}),
    ],
    "brain": [
        (_Path, {"d": "M12 18V5"}),
        (_Path, {"d": "M15 13a4.17 4.17 0 0 1-3-4 4.17 4.17 0 0 1-3 4"}),
        (_Path, {"d": "M17.707 6.294A3 3 0 1 0 12 5a3 3 0 1 0-5.707 1.294"}),
        (_Path, {"d": "M17.996 5.125a4 4 0 0 1 2.526 5.77"}),
        (_Path, {"d": "M18 18a4 4 0 0 0 2-7.465"}),
        (_Path, {"d": "M19.967 17.482a4 4 0 1 1-7.967.517 4 4 0 1 1-7.967-.517"}),
        (_Path, {"d": "M6 18a4 4 0 0 1-2-7.465"}),
        (_Path, {"d": "M6.004 5.125a4 4 0 0 0-2.526 5.77"}),
    ],
    "brain-circuit": [
        (_Path, {"d": "M12 13h4"}),
        (_Path, {"d": "M12 18h6a2 2 0 0 1 2 2v1"}),
        (_Path, {"d": "M12 8h8"}),
        (_Path, {"d": "M12 9a4.17 4.17 0 0 1-3 4"}),
        (_Path, {"d": "M16 8V5a2 2 0 0 1 2-2"}),
        (_Path, {"d": "M6 18a4 4 0 0 1-2-7.465"}),
        (_Path, {"d": "M6.004 5.125a4 4 0 0 0-2.526 5.77"}),
        (_Path, {"d": "M6.294 6.294A3 3 0 1 1 12 5v13a4 4 0 1 1-7.967-.518"}),
        (_Circle, {"cx": 16, "cy": 13, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 18, "cy": 3, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 20, "cy": 21, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 20, "cy": 8, "r": 0.5, "fill": "currentColor"}),
    ],
    "brain-cog": [
        (_Path, {"d": "m10.852 14.772-.383.923"}),
        (_Path, {"d": "m10.852 9.228-.383-.923"}),
        (_Path, {"d": "m13.148 14.772.382.924"}),
        (_Path, {"d": "m13.53 8.305-.382.923"}),
        (_Path, {"d": "m14.772 10.852.923-.383"}),
        (_Path, {"d": "m14.772 13.148.923.383"}),
        (_Path, {"d": "M17.997 5.125a4 4 0 0 1 2.526 5.77"}),
        (_Path, {"d": "M18 18a4 4 0 0 0 2-7.464"}),
        (_Path, {"d": "M4.033 17.483A4 4 0 0 0 11.46 20c.184-.31.896-.31 1.076 0a4 4 0 0 0 7.43-2.517"}),
        (_Path, {"d": "M6 18a4 4 0 0 1-2-7.464"}),
        (_Path, {"d": "M6.002 5.125a4 4 0 0 0-2.525 5.77"}),
        (_Path, {"d": "M6.293 6.294a3 3 0 0 1-.287-1.098l-.004-.07a3 3 0 0 1 5.968-.543c.05.02.057.01.059 0a3 3 0 0 1 5.968.542l-.004.071a3 3 0 0 1-.287 1.098"}),
        (_Path, {"d": "m9.228 10.852-.923-.383"}),
        (_Path, {"d": "m9.228 13.148-.923.383"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
    ],
    "brain-off": [
        (_Path, {"d": "M12 18v-6"}),
        (_Path, {"d": "M12 5v1.344"}),
        (_Path, {"d": "M17.707 6.293A3 3 0 1 0 12 5a3 3 0 0 0-4.124-2.781"}),
        (_Path, {"d": "M17.997 5.125a4 4 0 0 1 2.526 5.77"}),
        (_Path, {"d": "M19.644 19.644A4 4 0 0 1 12 18a4 4 0 1 1-7.967-.517"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20 10.536a4 4 0 0 1 1.533 5.34"}),
        (_Path, {"d": "M3.477 10.895a4 4 0 0 1 1.876-5.542"}),
        (_Path, {"d": "M6 18a4 4 0 0 1-2-7.464"}),
        (_Path, {"d": "M9 13a4.17 4.17 0 0 0 2.166-1.5 4 4 0 0 0 .138-.196"}),
    ],
    "brick-wall": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 9v6"}),
        (_Path, {"d": "M16 15v6"}),
        (_Path, {"d": "M16 3v6"}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 15v6"}),
        (_Path, {"d": "M8 3v6"}),
    ],
    "brick-wall-fire": [
        (_Path, {"d": "M16 3v2.107"}),
        (_Path, {"d": "M17 9c1 3 2.5 3.5 3.5 4.5A5 5 0 0 1 22 17a5 5 0 0 1-10 0c0-.3 0-.6.1-.9a2 2 0 1 0 3.3-2C13 11.5 16 9 17 9"}),
        (_Path, {"d": "M21 8.274V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3.938"}),
        (_Path, {"d": "M3 15h5.253"}),
        (_Path, {"d": "M3 9h8.228"}),
        (_Path, {"d": "M8 15v6"}),
        (_Path, {"d": "M8 3v6"}),
    ],
    "brick-wall-shield": [
        (_Path, {"d": "M12 9v1.258"}),
        (_Path, {"d": "M16 3v5.46"}),
        (_Path, {"d": "M21 9.118V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h5.75"}),
        (_Path, {"d": "M22 17.5c0 2.499-1.75 3.749-3.83 4.474a.5.5 0 0 1-.335-.005c-2.085-.72-3.835-1.97-3.835-4.47V14a.5.5 0 0 1 .5-.499c1 0 2.25-.6 3.12-1.36a.6.6 0 0 1 .76-.001c.875.765 2.12 1.36 3.12 1.36a.5.5 0 0 1 .5.5z"}),
        (_Path, {"d": "M3 15h7"}),
        (_Path, {"d": "M3 9h12.142"}),
        (_Path, {"d": "M8 15v6"}),
        (_Path, {"d": "M8 3v6"}),
    ],
    "bridge": [
        (_Path, {"d": "M10 9.728V16"}),
        (_Path, {"d": "M14 9.728V16"}),
        (_Path, {"d": "M18 20V4"}),
        (_Path, {"d": "m22 11-4-4A7.5 7.5 0 0 1 6 7l-4 4"}),
        (_Path, {"d": "M22 16H2"}),
        (_Path, {"d": "M6 20V4"}),
    ],
    "briefcase": [
        (_Path, {"d": "M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 6, "rx": 2}),
    ],
    "briefcase-business": [
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M16 6V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"}),
        (_Path, {"d": "M22 13a18.15 18.15 0 0 1-20 0"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 6, "rx": 2}),
    ],
    "briefcase-conveyor-belt": [
        (_Path, {"d": "M10 20v2"}),
        (_Path, {"d": "M14 20v2"}),
        (_Path, {"d": "M18 20v2"}),
        (_Path, {"d": "M21 20H3"}),
        (_Path, {"d": "M6 20v2"}),
        (_Path, {"d": "M8 16V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v12"}),
        (_Rect, {"x": 4, "y": 6, "width": 16, "height": 10, "rx": 2}),
    ],
    "briefcase-medical": [
        (_Path, {"d": "M12 11v4"}),
        (_Path, {"d": "M14 13h-4"}),
        (_Path, {"d": "M16 6V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"}),
        (_Path, {"d": "M18 6v14"}),
        (_Path, {"d": "M6 6v14"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 6, "rx": 2}),
    ],
    "briefcase-plus": [
        (_Path, {"d": "M13.354 20H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v3.354"}),
        (_Path, {"d": "M16 11.354V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M19 14v6"}),
    ],
    "bring-to-front": [
        (_Rect, {"x": 8, "y": 8, "width": 8, "height": 8, "rx": 2}),
        (_Path, {"d": "M4 10a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M14 20a2 2 0 0 0 2 2h4a2 2 0 0 0 2-2v-4a2 2 0 0 0-2-2"}),
    ],
    "broccoli": [
        (_Path, {"d": "M10 13a3 3 0 0 1-2.121-5.121"}),
        (_Path, {"d": "M15.606 14.204c-3.5 1.5-5.899 4.503-8.899 7.503A1 1 0 0 1 6 22c-2 0-4-2-4-4a1 1 0 0 1 .293-.707c1.911-1.911 3.823-3.578 5.347-5.441"}),
        (_Path, {"d": "M16.573 14.737A4 4 0 0 1 14 11"}),
        (_Path, {"d": "M7.14 10.907a4 4 0 1 1 2.756-7.43A4 4 0 0 1 16.7 4.48a2 2 0 0 1 2.82 2.82 4 4 0 0 1 1.002 6.805 4 4 0 1 1-7.51 1.59"}),
    ],
    "broom": [
        (_Path, {"d": "M13.5 10.5 22 2"}),
        (_Path, {"d": "M14.734 13.841a2 2 0 0 0-.314-2.42L12.58 9.58a2 2 0 0 0-2.421-.314l-7.657 4.461A1 1 0 0 0 2.3 15.3l6.403 6.403a1 1 0 0 0 1.571-.204z"}),
        (_Path, {"d": "m5 18 2-2"}),
        (_Path, {"d": "m7.699 10.7 5.602 5.601"}),
    ],
    "broom-sparkles": [
        (_Path, {"d": "M11 2v2"}),
        (_Path, {"d": "M12 3h-2"}),
        (_Path, {"d": "M13.5 10.5 22 2"}),
        (_Path, {"d": "M14.734 13.841a2 2 0 0 0-.314-2.42L12.58 9.58a2 2 0 0 0-2.421-.314l-7.657 4.461A1 1 0 0 0 2.3 15.3l6.403 6.403a1 1 0 0 0 1.571-.204z"}),
        (_Path, {"d": "M20 15v4"}),
        (_Path, {"d": "M22 17h-4"}),
        (_Path, {"d": "M4 4v4"}),
        (_Path, {"d": "m5 18 2-2"}),
        (_Path, {"d": "M6 6H2"}),
        (_Path, {"d": "m7.699 10.7 5.602 5.601"}),
    ],
    "brush": [
        (_Path, {"d": "m11 10 3 3"}),
        (_Path, {"d": "M6.5 21A3.5 3.5 0 1 0 3 17.5a2.62 2.62 0 0 1-.708 1.792A1 1 0 0 0 3 21z"}),
        (_Path, {"d": "M9.969 17.031 21.378 5.624a1 1 0 0 0-3.002-3.002L6.967 14.031"}),
    ],
    "brush-cleaning": [
        (_Path, {"d": "m16 22-1-4"}),
        (_Path, {"d": "M19 14a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2h-3a1 1 0 0 1-1-1V4a2 2 0 0 0-4 0v5a1 1 0 0 1-1 1H6a2 2 0 0 0-2 2v1a1 1 0 0 0 1 1"}),
        (_Path, {"d": "M19 14H5l-1.973 6.767A1 1 0 0 0 4 22h16a1 1 0 0 0 .973-1.233z"}),
        (_Path, {"d": "m8 22 1-4"}),
    ],
    "bubbles": [
        (_Path, {"d": "M7.001 15.085A1.5 1.5 0 0 1 9 16.5"}),
        (_Circle, {"cx": 18.5, "cy": 8.5, "r": 3.5}),
        (_Circle, {"cx": 7.5, "cy": 16.5, "r": 5.5}),
        (_Circle, {"cx": 7.5, "cy": 4.5, "r": 2.5}),
    ],
    "bug": [
        (_Path, {"d": "M12 20v-9"}),
        (_Path, {"d": "M14 7a4 4 0 0 1 4 4v3a6 6 0 0 1-12 0v-3a4 4 0 0 1 4-4z"}),
        (_Path, {"d": "M14.12 3.88 16 2"}),
        (_Path, {"d": "M21 21a4 4 0 0 0-3.81-4"}),
        (_Path, {"d": "M21 5a4 4 0 0 1-3.55 3.97"}),
        (_Path, {"d": "M22 13h-4"}),
        (_Path, {"d": "M3 21a4 4 0 0 1 3.81-4"}),
        (_Path, {"d": "M3 5a4 4 0 0 0 3.55 3.97"}),
        (_Path, {"d": "M6 13H2"}),
        (_Path, {"d": "m8 2 1.88 1.88"}),
        (_Path, {"d": "M9 7.13V6a3 3 0 1 1 6 0v1.13"}),
    ],
    "bug-ant": [
        (_Path, {"d": "M12 12.75c1.148 0 2.278.08 3.383.237 1.037.146 1.866.966 1.866 2.013 0 3.728-2.35 6.75-5.25 6.75S6.75 18.728 6.75 15c0-1.046.83-1.867 1.866-2.013A24.204 24.204 0 0 1 12 12.75Zm0 0c2.883 0 5.647.508 8.207 1.44a23.91 23.91 0 0 1-1.152 6.06M12 12.75c-2.883 0-5.647.508-8.208 1.44.125 2.104.52 4.136 1.153 6.06M12 12.75a2.25 2.25 0 0 0 2.248-2.354M12 12.75a2.25 2.25 0 0 1-2.248-2.354M12 8.25c.995 0 1.971-.08 2.922-.236.403-.066.74-.358.795-.762a3.778 3.778 0 0 0-.399-2.25M12 8.25c-.995 0-1.97-.08-2.922-.236-.402-.066-.74-.358-.795-.762a3.734 3.734 0 0 1 .4-2.253M12 8.25a2.25 2.25 0 0 0-2.248 2.146M12 8.25a2.25 2.25 0 0 1 2.248 2.146M8.683 5a6.032 6.032 0 0 1-1.155-1.002c.07-.63.27-1.222.574-1.747m.581 2.749A3.75 3.75 0 0 1 15.318 5m0 0c.427-.283.815-.62 1.155-.999a4.471 4.471 0 0 0-.575-1.752M4.921 6a24.048 24.048 0 0 0-.392 3.314c1.668.546 3.416.914 5.223 1.082M19.08 6c.205 1.08.337 2.187.392 3.314a23.882 23.882 0 0 1-5.223 1.082"}),
    ],
    "bug-off": [
        (_Path, {"d": "M12 20v-8"}),
        (_Path, {"d": "M12.656 7H14a4 4 0 0 1 4 4v1.344"}),
        (_Path, {"d": "M14.12 3.88 16 2"}),
        (_Path, {"d": "M17.123 17.123A6 6 0 0 1 6 14v-3a4 4 0 0 1 1.72-3.287"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21 5a4 4 0 0 1-3.55 3.97"}),
        (_Path, {"d": "M22 13h-3.344"}),
        (_Path, {"d": "M3 21a4 4 0 0 1 3.81-4"}),
        (_Path, {"d": "M3 5a4 4 0 0 0 3.55 3.97"}),
        (_Path, {"d": "M6 13H2"}),
        (_Path, {"d": "m8 2 1.88 1.88"}),
        (_Path, {"d": "M9.712 4.06A3 3 0 0 1 15 6v1.13"}),
    ],
    "bug-play": [
        (_Path, {"d": "M14.12 3.88 16 2"}),
        (_Path, {"d": "M18 11.204V11a4 4 0 0 0-4-4h-4a4 4 0 0 0-4 4v3a6 6 0 0 0 6 6v-9"}),
        (_Path, {"d": "M21 5a4 4 0 0 1-3.55 3.97"}),
        (_Path, {"d": "M21.033 17.44a.65.65 0 0 1 0 1.12l-4.065 2.352a.65.65 0 0 1-.968-.56v-4.704a.65.65 0 0 1 .967-.56z"}),
        (_Path, {"d": "M3 21a4 4 0 0 1 3.81-4"}),
        (_Path, {"d": "M3 5a4 4 0 0 0 3.55 3.97"}),
        (_Path, {"d": "M6 13H2"}),
        (_Path, {"d": "m8 2 1.88 1.88"}),
        (_Path, {"d": "M9 7.13V6a3 3 0 0 1 6 0v1.13"}),
    ],
    "bug-stop": [
        (_Path, {"d": "M14.12 3.88 16 2"}),
        (_Path, {"d": "M18 11a4 4 0 0 0-4-4h-4a4 4 0 0 0-4 4v3a6 6 0 0 0 6 6v-9"}),
        (_Path, {"d": "M21 5a4 4 0 0 1-3.55 3.97"}),
        (_Path, {"d": "M3 21a4 4 0 0 1 3.81-4"}),
        (_Path, {"d": "M3 5a4 4 0 0 0 3.55 3.97"}),
        (_Path, {"d": "M6 13H2"}),
        (_Path, {"d": "m8 2 1.88 1.88"}),
        (_Path, {"d": "M9 7.13V6a3 3 0 0 1 6 0v1.13"}),
        (_Rect, {"x": 16, "y": 15, "width": 6, "height": 6, "rx": 1}),
    ],
    "bug-x": [
        (_Path, {"d": "M12 11v9a6 6 0 0 1-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v1.537"}),
        (_Path, {"d": "M14.12 3.88 16 2"}),
        (_Path, {"d": "m16 21 5-5"}),
        (_Path, {"d": "m21 21-5-5"}),
        (_Path, {"d": "M21 5a4 4 0 0 1-3.55 3.97"}),
        (_Path, {"d": "M3 21a4 4 0 0 1 3.81-4"}),
        (_Path, {"d": "M3 5a4 4 0 0 0 3.55 3.97"}),
        (_Path, {"d": "M6 13H2"}),
        (_Path, {"d": "m8 2 1.88 1.88"}),
        (_Path, {"d": "M9 7.13V6a3 3 0 0 1 6 0v1.13"}),
    ],
    "building": [
        (_Path, {"d": "M12 10h.01"}),
        (_Path, {"d": "M12 14h.01"}),
        (_Path, {"d": "M12 6h.01"}),
        (_Path, {"d": "M16 10h.01"}),
        (_Path, {"d": "M16 14h.01"}),
        (_Path, {"d": "M16 6h.01"}),
        (_Path, {"d": "M8 10h.01"}),
        (_Path, {"d": "M8 14h.01"}),
        (_Path, {"d": "M8 6h.01"}),
        (_Path, {"d": "M9 22v-3a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v3"}),
        (_Rect, {"x": 4, "y": 2, "width": 16, "height": 20, "rx": 2}),
    ],
    "building-2": [
        (_Path, {"d": "M10 12h4"}),
        (_Path, {"d": "M10 8h4"}),
        (_Path, {"d": "M14 21v-3a2 2 0 0 0-4 0v3"}),
        (_Path, {"d": "M6 10H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-2"}),
        (_Path, {"d": "M6 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16"}),
    ],
    "building-complex": [
        (_Path, {"d": "M10 12h4"}),
        (_Path, {"d": "M10 8h4"}),
        (_Path, {"d": "M14 21v-3a2 2 0 0 0-4 0v3"}),
        (_Path, {"d": "M6 10H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-2"}),
        (_Path, {"d": "M6 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16"}),
    ],
    "building-complex-plus": [
        (_Path, {"d": "M10 12h4"}),
        (_Path, {"d": "M10 21v-3a2 2 0 0 1 3.05-1.702"}),
        (_Path, {"d": "M10 8h4"}),
        (_Path, {"d": "M16 19h6"}),
        (_Path, {"d": "M18 7h2a2 2 0 0 1 2 2v4.355"}),
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M6 10H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h8.535"}),
        (_Path, {"d": "M6 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v7.126"}),
    ],
    "building-library": [
        (_Path, {"d": "M12 21v-8.25M15.75 21v-8.25M8.25 21v-8.25M3 9l9-6 9 6m-1.5 12V10.332A48.36 48.36 0 0 0 12 9.75c-2.551 0-5.056.2-7.5.582V21M3 21h18M12 6.75h.008v.008H12V6.75Z"}),
    ],
    "building-office": [
        (_Path, {"d": "M3.75 21h16.5M4.5 3h15M5.25 3v18m13.5-18v18M9 6.75h1.5m-1.5 3h1.5m-1.5 3h1.5m3-6H15m-1.5 3H15m-1.5 3H15M9 21v-3.375c0-.621.504-1.125 1.125-1.125h3.75c.621 0 1.125.504 1.125 1.125V21"}),
    ],
    "building-office-2": [
        (_Path, {"d": "M2.25 21h19.5m-18-18v18m10.5-18v18m6-13.5V21M6.75 6.75h.75m-.75 3h.75m-.75 3h.75m3-6h.75m-.75 3h.75m-.75 3h.75M6.75 21v-3.375c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125V21M3 3h12m-.75 4.5H21m-3.75 3.75h.008v.008h-.008v-.008Zm0 3h.008v.008h-.008v-.008Zm0 3h.008v.008h-.008v-.008Z"}),
    ],
    "building-storefront": [
        (_Path, {"d": "M13.5 21v-7.5a.75.75 0 0 1 .75-.75h3a.75.75 0 0 1 .75.75V21m-4.5 0H2.36m11.14 0H18m0 0h3.64m-1.39 0V9.349M3.75 21V9.349m0 0a3.001 3.001 0 0 0 3.75-.615A2.993 2.993 0 0 0 9.75 9.75c.896 0 1.7-.393 2.25-1.016a2.993 2.993 0 0 0 2.25 1.016c.896 0 1.7-.393 2.25-1.015a3.001 3.001 0 0 0 3.75.614m-16.5 0a3.004 3.004 0 0 1-.621-4.72l1.189-1.19A1.5 1.5 0 0 1 5.378 3h13.243a1.5 1.5 0 0 1 1.06.44l1.19 1.189a3 3 0 0 1-.621 4.72M6.75 18h3.75a.75.75 0 0 0 .75-.75V13.5a.75.75 0 0 0-.75-.75H6.75a.75.75 0 0 0-.75.75v3.75c0 .414.336.75.75.75Z"}),
    ],
    "bus": [
        (_Path, {"d": "M8 6v6"}),
        (_Path, {"d": "M15 6v6"}),
        (_Path, {"d": "M2 12h19.6"}),
        (_Path, {"d": "M18 18h3s.5-1.7.8-2.8c.1-.4.2-.8.2-1.2s-.1-.8-.2-1.2l-1.4-5C20.1 6.8 19.1 6 18 6H4a2 2 0 0 0-2 2v10h3"}),
        (_Circle, {"cx": 7, "cy": 18, "r": 2}),
        (_Path, {"d": "M9 18h5"}),
        (_Circle, {"cx": 16, "cy": 18, "r": 2}),
    ],
    "bus-front": [
        (_Path, {"d": "M4 6 2 7"}),
        (_Path, {"d": "M10 6h4"}),
        (_Path, {"d": "m22 7-2-1"}),
        (_Rect, {"width": 16, "height": 16, "x": 4, "y": 3, "rx": 2}),
        (_Path, {"d": "M4 11h16"}),
        (_Path, {"d": "M8 15h.01"}),
        (_Path, {"d": "M16 15h.01"}),
        (_Path, {"d": "M6 19v2"}),
        (_Path, {"d": "M18 21v-2"}),
    ],
    "cable": [
        (_Path, {"d": "M17 19a1 1 0 0 1-1-1v-2a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2a1 1 0 0 1-1 1z"}),
        (_Path, {"d": "M17 21v-2"}),
        (_Path, {"d": "M19 14V6.5a1 1 0 0 0-7 0v11a1 1 0 0 1-7 0V10"}),
        (_Path, {"d": "M21 21v-2"}),
        (_Path, {"d": "M3 5V3"}),
        (_Path, {"d": "M4 10a2 2 0 0 1-2-2V6a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M7 5V3"}),
    ],
    "cable-car": [
        (_Path, {"d": "M10 3h.01"}),
        (_Path, {"d": "M14 2h.01"}),
        (_Path, {"d": "m2 9 20-5"}),
        (_Path, {"d": "M12 12V6.5"}),
        (_Rect, {"width": 16, "height": 10, "x": 4, "y": 12, "rx": 3}),
        (_Path, {"d": "M9 12v5"}),
        (_Path, {"d": "M15 12v5"}),
        (_Path, {"d": "M4 17h16"}),
    ],
    "cake": [
        (_Path, {"d": "M20 21v-8a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8"}),
        (_Path, {"d": "M4 16s.5-1 2-1 2.5 2 4 2 2.5-2 4-2 2.5 2 4 2 2-1 2-1"}),
        (_Path, {"d": "M2 21h20"}),
        (_Path, {"d": "M7 8v3"}),
        (_Path, {"d": "M12 8v3"}),
        (_Path, {"d": "M17 8v3"}),
        (_Path, {"d": "M7 4h.01"}),
        (_Path, {"d": "M12 4h.01"}),
        (_Path, {"d": "M17 4h.01"}),
    ],
    "cake-slice": [
        (_Path, {"d": "M16 13H3"}),
        (_Path, {"d": "M16 17H3"}),
        (_Path, {"d": "m7.2 7.9-3.388 2.5A2 2 0 0 0 3 12.01V20a1 1 0 0 0 1 1h16a1 1 0 0 0 1-1v-8.654c0-2-2.44-6.026-6.44-8.026a1 1 0 0 0-1.082.057L10.4 5.6"}),
        (_Circle, {"cx": 9, "cy": 7, "r": 2}),
    ],
    "calculator": [
        (_Rect, {"width": 16, "height": 20, "x": 4, "y": 2, "rx": 2}),
        (_Line, {"x1": 8, "x2": 16, "y1": 6, "y2": 6}),
        (_Line, {"x1": 16, "x2": 16, "y1": 14, "y2": 18}),
        (_Path, {"d": "M16 10h.01"}),
        (_Path, {"d": "M12 10h.01"}),
        (_Path, {"d": "M8 10h.01"}),
        (_Path, {"d": "M12 14h.01"}),
        (_Path, {"d": "M8 14h.01"}),
        (_Path, {"d": "M12 18h.01"}),
        (_Path, {"d": "M8 18h.01"}),
    ],
    "calendar": [
        (_Path, {"d": "M8 2v3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
    ],
    "calendar-1": [
        (_Path, {"d": "M11 13h1v4"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "calendar-arrow-down": [
        (_Path, {"d": "m15 18 3 3v-6"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "m18 21 3-3"}),
        (_Path, {"d": "M21 12.343V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7.37"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-arrow-left": [
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M21 9H3"}),
        (_Path, {"d": "M3 12.34V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-7.35"}),
        (_Path, {"d": "M3 18h6"}),
        (_Path, {"d": "m6 21-3-3 3-3"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-arrow-right": [
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "m18 21 3-3h-6"}),
        (_Path, {"d": "M21 12.34V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7.35"}),
        (_Path, {"d": "m21 18-3-3"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-arrow-up": [
        (_Path, {"d": "m15 18 3-3 3 3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M18 21v-6"}),
        (_Path, {"d": "M21 12.343V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-check": [
        (_Path, {"d": "M8 2v3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "m9 15 2 2 4-4"}),
    ],
    "calendar-check-2": [
        (_Path, {"d": "M19 3H5"}),
        (_Path, {"d": "M21 13V5"}),
        (_Path, {"d": "M21 5a2 2 0 0 0-2-2"}),
        (_Path, {"d": "M3 19a2 2 0 0 0 2 2"}),
        (_Path, {"d": "M3 5v14"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M5 21h7.5"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-chevrons-left": [
        (_Path, {"d": "m11 21-3-3 3-3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M21 9H3"}),
        (_Path, {"d": "M3 11.5V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"}),
        (_Path, {"d": "m5 21-3-3 3-3"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-chevrons-right": [
        (_Path, {"d": "m13 21 3-3-3-3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "m19 21 3-3-3-3"}),
        (_Path, {"d": "M21 11.5V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h4"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-clock": [
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M17 15.5v1.7l1 .625"}),
        (_Path, {"d": "M21 8.936V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3.935"}),
        (_Path, {"d": "M3 9h9.873"}),
        (_Path, {"d": "M8 2v3"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 5}),
    ],
    "calendar-cog": [
        (_Path, {"d": "m15.228 16.852-.923-.383"}),
        (_Path, {"d": "m15.228 19.148-.923.383"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "m16.47 14.305.382.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "m20.773 16.852.924-.383"}),
        (_Path, {"d": "m20.773 19.148.924.383"}),
        (_Path, {"d": "M21 10.5V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h5.5"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "calendar-date-range": [
        (_Path, {"d": "M6.75 2.994v2.25m10.5-2.25v2.25m-14.252 13.5V7.491a2.25 2.25 0 0 1 2.25-2.25h13.5a2.25 2.25 0 0 1 2.25 2.25v11.251m-18 0a2.25 2.25 0 0 0 2.25 2.25h13.5a2.25 2.25 0 0 0 2.25-2.25m-18 0v-7.5a2.25 2.25 0 0 1 2.25-2.25h13.5a2.25 2.25 0 0 1 2.25 2.25v7.5m-6.75-6h2.25m-9 2.25h4.5m.002-2.25h.005v.006H12v-.006Zm-.001 4.5h.006v.006h-.006v-.005Zm-2.25.001h.005v.006H9.75v-.006Zm-2.25 0h.005v.005h-.006v-.005Zm6.75-2.247h.005v.005h-.005v-.005Zm0 2.247h.006v.006h-.006v-.006Zm2.25-2.248h.006V15H16.5v-.005Z"}),
    ],
    "calendar-days": [
        (_Path, {"d": "M8 2v3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 13h.01"}),
        (_Path, {"d": "M12 13h.01"}),
        (_Path, {"d": "M16 13h.01"}),
        (_Path, {"d": "M8 17h.01"}),
        (_Path, {"d": "M12 17h.01"}),
        (_Path, {"d": "M16 17h.01"}),
    ],
    "calendar-fold": [
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M21 15V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10v-5a1 1 0 0 1 1-1za2.4 2.4 0 0 1-.706 1.706l-3.588 3.588A2.4 2.4 0 0 1 15 21"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-heart": [
        (_Path, {"d": "M12.127 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.125"}),
        (_Path, {"d": "M14.62 17.8A2.25 2.25 0 1 1 18 14.836a2.25 2.25 0 1 1 3.38 2.966l-2.626 2.856a.998.998 0 0 1-1.507 0z"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-minus": [
        (_Path, {"d": "M16 18h6"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M21 14V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h8.3"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-minus-2": [
        (_Path, {"d": "M8 2v3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M10 15h4"}),
    ],
    "calendar-off": [
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21 9h-5.5"}),
        (_Path, {"d": "M3 9h6"}),
        (_Path, {"d": "M3.586 3.586A2 2 0 0 0 3 5v14a2 2 0 0 0 2 2h14a2 2 0 0 0 1.414-.586"}),
        (_Path, {"d": "M8.656 3H19a2 2 0 0 1 2 2v10.344"}),
    ],
    "calendar-plus": [
        (_Path, {"d": "M16 18h6"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M19 15v6"}),
        (_Path, {"d": "M21 11.5V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h8.3"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-plus-2": [
        (_Path, {"d": "M8 2v3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M10 15h4"}),
        (_Path, {"d": "M12 13v4"}),
    ],
    "calendar-range": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
        (_Path, {"d": "M17 13h-6"}),
        (_Path, {"d": "M13 17H7"}),
        (_Path, {"d": "M7 13h.01"}),
        (_Path, {"d": "M17 17h.01"}),
    ],
    "calendar-rss": [
        (_Path, {"d": "M13 13a8 8 0 0 1 8 8"}),
        (_Path, {"d": "M13 17a4 4 0 0 1 4 4"}),
        (_Path, {"d": "M13 21h.01"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M21 12.05V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h4"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-search": [
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "M21 10.69V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7.25"}),
        (_Path, {"d": "m22 21-1.875-1.875"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
        (_Circle, {"cx": 18, "cy": 17, "r": 3}),
    ],
    "calendar-sync": [
        (_Path, {"d": "M11 10v4h4"}),
        (_Path, {"d": "m11 14 1.535-1.605a5 5 0 0 1 8 1.5"}),
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "m21 18-1.535 1.605a5 5 0 0 1-8-1.5"}),
        (_Path, {"d": "M21 22v-4h-4"}),
        (_Path, {"d": "M21 8.517V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3.517"}),
        (_Path, {"d": "M3 9h4"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendar-x": [
        (_Path, {"d": "M8 2v3"}),
        (_Path, {"d": "M16 2v3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "m14 13-4 4"}),
        (_Path, {"d": "m10 13 4 4"}),
    ],
    "calendar-x-2": [
        (_Path, {"d": "M16 2v3"}),
        (_Path, {"d": "m17 16 5 5"}),
        (_Path, {"d": "m17 21 5-5"}),
        (_Path, {"d": "M21 12V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h8"}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M8 2v3"}),
    ],
    "calendars": [
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M15.726 21.01A2 2 0 0 1 14 22H4a2 2 0 0 1-2-2V10a2 2 0 0 1 2-2"}),
        (_Path, {"d": "M18 2v2"}),
        (_Path, {"d": "M2 13h2"}),
        (_Path, {"d": "M8 8h14"}),
        (_Rect, {"x": 8, "y": 3, "width": 14, "height": 14, "rx": 2}),
    ],
    "camcorder": [
        (_Path, {"d": "M12 14.472V18a2 2 0 0 1-2 2H5.914a2 2 0 0 1-2-2v-3.606"}),
        (_Path, {"d": "M12 16h8a2 2 0 0 0 2-2v-4a2 2 0 0 0-2-2h-6.341"}),
        (_Circle, {"cx": 8, "cy": 10, "r": 2}),
        (_Circle, {"cx": 8, "cy": 10, "r": 6}),
    ],
    "camcorder-off": [
        (_Path, {"d": "M10 10a2 2 0 1 1-2-2"}),
        (_Path, {"d": "M10.002 4.344A6 6 0 0 1 13.659 8H20a2 2 0 0 1 2 2v4a2 2 0 0 1-.767 1.575"}),
        (_Path, {"d": "M12 14.472V18a2 2 0 0 1-2 2H5.914a2 2 0 0 1-2-2v-3.606"}),
        (_Path, {"d": "M12 16h4"}),
        (_Path, {"d": "M13.123 13.123a6 6 0 1 1-8.246-8.246"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "camera": [
        (_Path, {"d": "M13.997 4a2 2 0 0 1 1.76 1.05l.486.9A2 2 0 0 0 18.003 7H20a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h1.997a2 2 0 0 0 1.759-1.048l.489-.904A2 2 0 0 1 10.004 4z"}),
        (_Circle, {"cx": 12, "cy": 13, "r": 3}),
    ],
    "camera-off": [
        (_Path, {"d": "M14.564 14.558a3 3 0 1 1-4.122-4.121"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20 20H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h1.997a2 2 0 0 0 .819-.175"}),
        (_Path, {"d": "M9.695 4.024A2 2 0 0 1 10.004 4h3.993a2 2 0 0 1 1.76 1.05l.486.9A2 2 0 0 0 18.003 7H20a2 2 0 0 1 2 2v7.344"}),
    ],
    "can": [
        (_Path, {"d": "M21 10.5a9 2.5 0 0 1-18 0v8a9 2.5 0 0 0 18 0z"}),
        (_Path, {"d": "M21 10.5A9 2.5 25.32 0 0 4.59 3.47 9 2.5 25.32 0 0 21 10.5"}),
        (_Path, {"d": "M3 10.5a9 2.5 0 0 1 6.527-2.405"}),
        (_Path, {"d": "M9 16.858a31 31 0 0 0 6 0"}),
    ],
    "can-soda": [
        (_Path, {"d": "m17 22 1.664-2.496a2 2 0 0 0 .336-1.11V5.606a2 2 0 0 0-.336-1.11L17 2"}),
        (_Path, {"d": "M18 22H6"}),
        (_Path, {"d": "M18 2H6"}),
        (_Path, {"d": "M5 17h14"}),
        (_Path, {"d": "M5 7h14"}),
        (_Path, {"d": "m7 22-1.664-2.496A2 2 0 0 1 5 18.394V5.606a2 2 0 0 1 .336-1.11L7 2"}),
    ],
    "candlestick-chart": [
        (_Path, {"d": "M9 5v4"}),
        (_Rect, {"width": 4, "height": 6, "x": 7, "y": 9, "rx": 1}),
        (_Path, {"d": "M9 15v2"}),
        (_Path, {"d": "M17 3v2"}),
        (_Rect, {"width": 4, "height": 8, "x": 15, "y": 5, "rx": 1}),
        (_Path, {"d": "M17 13v3"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
    ],
    "candy": [
        (_Path, {"d": "M10 7v10.9"}),
        (_Path, {"d": "M14 6.1V17"}),
        (_Path, {"d": "M16 7V3a1 1 0 0 1 1.707-.707 2.5 2.5 0 0 0 2.152.717 1 1 0 0 1 1.131 1.131 2.5 2.5 0 0 0 .717 2.152A1 1 0 0 1 21 8h-4"}),
        (_Path, {"d": "M16.536 7.465a5 5 0 0 0-7.072 0l-2 2a5 5 0 0 0 0 7.07 5 5 0 0 0 7.072 0l2-2a5 5 0 0 0 0-7.07"}),
        (_Path, {"d": "M8 17v4a1 1 0 0 1-1.707.707 2.5 2.5 0 0 0-2.152-.717 1 1 0 0 1-1.131-1.131 2.5 2.5 0 0 0-.717-2.152A1 1 0 0 1 3 16h4"}),
    ],
    "candy-cane": [
        (_Path, {"d": "m10.8 5 2.111 4.223"}),
        (_Path, {"d": "M17.75 7 15 2.1"}),
        (_Path, {"d": "m4.874 14.647 2.12 4.24"}),
        (_Path, {"d": "M5.7 21a2 2 0 0 1-3.5-2l8.6-14a6 6 0 0 1 10.4 6 2 2 0 1 1-3.464-2 2 2 0 1 0-3.464-2z"}),
        (_Path, {"d": "m7.906 9.712 2.005 4.411"}),
    ],
    "candy-off": [
        (_Path, {"d": "M10 10v7.9"}),
        (_Path, {"d": "M11.802 6.145a5 5 0 0 1 6.053 6.053"}),
        (_Path, {"d": "M14 6.1v2.243"}),
        (_Path, {"d": "m15.5 15.571-.964.964a5 5 0 0 1-7.071 0 5 5 0 0 1 0-7.07l.964-.965"}),
        (_Path, {"d": "M16 7V3a1 1 0 0 1 1.707-.707 2.5 2.5 0 0 0 2.152.717 1 1 0 0 1 1.131 1.131 2.5 2.5 0 0 0 .717 2.152A1 1 0 0 1 21 8h-4"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8 17v4a1 1 0 0 1-1.707.707 2.5 2.5 0 0 0-2.152-.717 1 1 0 0 1-1.131-1.131 2.5 2.5 0 0 0-.717-2.152A1 1 0 0 1 3 16h4"}),
    ],
    "cannabis": [
        (_Path, {"d": "M12 22v-4"}),
        (_Path, {"d": "M7 12c-1.5 0-4.5 1.5-5 3 3.5 1.5 6 1 6 1-1.5 1.5-2 3.5-2 5 2.5 0 4.5-1.5 6-3 1.5 1.5 3.5 3 6 3 0-1.5-.5-3.5-2-5 0 0 2.5.5 6-1-.5-1.5-3.5-3-5-3 1.5-1 4-4 4-6-2.5 0-5.5 1.5-7 3 0-2.5-.5-5-2-7-1.5 2-2 4.5-2 7-1.5-1.5-4.5-3-7-3 0 2 2.5 5 4 6"}),
    ],
    "cannabis-off": [
        (_Path, {"d": "M12 22v-4c1.5 1.5 3.5 3 6 3 0-1.5-.5-3.5-2-5"}),
        (_Path, {"d": "M13.988 8.327C13.902 6.054 13.365 3.82 12 2a9.3 9.3 0 0 0-1.445 2.9"}),
        (_Path, {"d": "M17.375 11.725C18.882 10.53 21 7.841 21 6c-2.324 0-5.08 1.296-6.662 2.684"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21.024 15.378A15 15 0 0 0 22 15c-.426-1.279-2.67-2.557-4.25-2.907"}),
        (_Path, {"d": "M6.995 6.992C5.714 6.4 4.29 6 3 6c0 2 2.5 5 4 6-1.5 0-4.5 1.5-5 3 3.5 1.5 6 1 6 1-1.5 1.5-2 3.5-2 5 2.5 0 4.5-1.5 6-3"}),
    ],
    "cap": [
        (_Path, {"d": "M11.04 4.017a12 12 0 0 0-2.631 11.101"}),
        (_Path, {"d": "M5 16c3.298 0 6-3 10-3a8 8 0 0 1 6.81 3.799 1.33 1.33 0 0 1 .19.701.5.5 0 0 1-.5.5c-.732.001-2.04-1.004-3.5-1-3.005.008-5.197 2.982-8 3-2.761 0-5-1.79-5-4-1.5 0-2.543-.664-2.713-1.3A8.5 8.5 0 1 1 19 12.5a8.6 8.6 0 0 1-.131 1.496"}),
    ],
    "captions": [
        (_Rect, {"width": 18, "height": 14, "x": 3, "y": 5, "rx": 2, "ry": 2}),
        (_Path, {"d": "M7 15h4m4 0h2M7 11h2m4 0h4"}),
    ],
    "captions-off": [
        (_Path, {"d": "M10.5 5H19a2 2 0 0 1 2 2v8.5"}),
        (_Path, {"d": "M17 11h-.5"}),
        (_Path, {"d": "M19 19H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M7 11h4"}),
        (_Path, {"d": "M7 15h2.5"}),
    ],
    "car": [
        (_Path, {"d": "M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"}),
        (_Circle, {"cx": 7, "cy": 17, "r": 2}),
        (_Path, {"d": "M9 17h6"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 2}),
    ],
    "car-battery": [
        (_Path, {"d": "M14 13h4"}),
        (_Path, {"d": "M16 15v-4"}),
        (_Path, {"d": "M18 5v2"}),
        (_Path, {"d": "M6 13h4"}),
        (_Path, {"d": "M6 5v2"}),
        (_Rect, {"x": 2, "y": 7, "width": 20, "height": 12, "rx": 2}),
    ],
    "car-front": [
        (_Path, {"d": "m21 8-2 2-1.5-3.7A2 2 0 0 0 15.646 5H8.4a2 2 0 0 0-1.903 1.257L5 10 3 8"}),
        (_Path, {"d": "M7 14h.01"}),
        (_Path, {"d": "M17 14h.01"}),
        (_Rect, {"width": 18, "height": 8, "x": 3, "y": 10, "rx": 2}),
        (_Path, {"d": "M5 18v2"}),
        (_Path, {"d": "M19 18v2"}),
    ],
    "car-taxi-front": [
        (_Path, {"d": "M10 2h4"}),
        (_Path, {"d": "m21 8-2 2-1.5-3.7A2 2 0 0 0 15.646 5H8.4a2 2 0 0 0-1.903 1.257L5 10 3 8"}),
        (_Path, {"d": "M7 14h.01"}),
        (_Path, {"d": "M17 14h.01"}),
        (_Rect, {"width": 18, "height": 8, "x": 3, "y": 10, "rx": 2}),
        (_Path, {"d": "M5 18v2"}),
        (_Path, {"d": "M19 18v2"}),
    ],
    "caravan": [
        (_Path, {"d": "M18 19V9a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v8a2 2 0 0 0 2 2h2"}),
        (_Path, {"d": "M2 9h3a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H2"}),
        (_Path, {"d": "M22 17v1a1 1 0 0 1-1 1H10v-9a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v9"}),
        (_Circle, {"cx": 8, "cy": 19, "r": 2}),
    ],
    "card-sim": [
        (_Path, {"d": "M12 14v4"}),
        (_Path, {"d": "M14.172 2a2 2 0 0 1 1.414.586l3.828 3.828A2 2 0 0 1 20 7.828V20a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2z"}),
        (_Path, {"d": "M8 14h8"}),
        (_Rect, {"x": 8, "y": 10, "width": 8, "height": 8, "rx": 2}),
    ],
    "carets-from-axis-dashed-horizontal": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
        (_Path, {"d": "M7.298 17.712A1 1 0 0 1 8 16h8a1 1 0 0 1 .703 1.712l-3.991 3.99a1 1 0 0 1-1.424.001z"}),
        (_Path, {"d": "M7.298 6.288A1 1 0 0 0 8 8h8a1 1 0 0 0 .703-1.712l-3.991-3.99a1 1 0 0 0-1.424-.001z"}),
    ],
    "carets-from-axis-dashed-vertical": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "M17.712 16.703A1 1 0 0 1 15.999 16V8a1 1 0 0 1 1.713-.703l3.99 3.991a1 1 0 0 1 .001 1.424z"}),
        (_Path, {"d": "M6.288 16.703A1 1 0 0 0 8.001 16V8a1 1 0 0 0-1.713-.703l-3.99 3.991a1 1 0 0 0-.001 1.424z"}),
    ],
    "carets-from-axis-horizontal": [
        (_Path, {"d": "M16.703 6.288A1 1 0 0 1 16 8H8a1 1 0 0 1-.703-1.712l3.991-3.99a1 1 0 0 1 1.425-.001z"}),
        (_Path, {"d": "M22 12H2"}),
        (_Path, {"d": "M7.298 17.712A1 1 0 0 1 8 16h8a1 1 0 0 1 .703 1.712l-3.991 3.99a1 1 0 0 1-1.424.001z"}),
    ],
    "carets-from-axis-vertical": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "M17.712 16.703A1 1 0 0 1 15.999 16V8a1 1 0 0 1 1.713-.703l3.99 3.991a1 1 0 0 1 .001 1.424z"}),
        (_Path, {"d": "M6.288 16.703A1 1 0 0 0 8.001 16V8a1 1 0 0 0-1.713-.703l-3.99 3.991a1 1 0 0 0-.001 1.424z"}),
    ],
    "carets-to-axis-dashed-horizontal": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
        (_Path, {"d": "M7.298 20.288A1 1 0 0 0 8 22h8a1 1 0 0 0 .703-1.712l-3.991-3.99a1 1 0 0 0-1.424-.001z"}),
        (_Path, {"d": "M7.298 3.712A1 1 0 0 1 8 2h8a1 1 0 0 1 .703 1.712l-3.991 3.99a1 1 0 0 1-1.424.001z"}),
    ],
    "carets-to-axis-dashed-vertical": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "M20.288 16.703A1 1 0 0 0 22 16V8a1 1 0 0 0-1.712-.703l-3.99 3.991a1 1 0 0 0-.001 1.424z"}),
        (_Path, {"d": "M3.712 16.703A1 1 0 0 1 2 16V8a1 1 0 0 1 1.712-.703l3.99 3.991a1 1 0 0 1 .001 1.424z"}),
    ],
    "carets-to-axis-horizontal": [
        (_Path, {"d": "M22 12H2"}),
        (_Path, {"d": "M7.298 20.288A1 1 0 0 0 8 22h8a1 1 0 0 0 .703-1.712l-3.991-3.99a1 1 0 0 0-1.424-.001z"}),
        (_Path, {"d": "M7.298 3.712A1 1 0 0 1 8 2h8a1 1 0 0 1 .703 1.712l-3.991 3.99a1 1 0 0 1-1.424.001z"}),
    ],
    "carets-to-axis-vertical": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "M20.288 16.703A1 1 0 0 0 22 16V8a1 1 0 0 0-1.712-.703l-3.99 3.991a1 1 0 0 0-.001 1.424z"}),
        (_Path, {"d": "M3.712 16.703A1 1 0 0 1 2 16V8a1 1 0 0 1 1.712-.703l3.99 3.991a1 1 0 0 1 .001 1.424z"}),
    ],
    "carrot": [
        (_Path, {"d": "M15 16a1 1 0 0 0-7-7q-4 4-5.987 12.385a.5.5 0 0 0 .602.602Q11 20 15 16l-3-3"}),
        (_Path, {"d": "M15 9q4 4 7 0-3-4-7 0 4-4 0-7-4 3 0 7"}),
        (_Path, {"d": "m8 15-2.58-2.58"}),
    ],
    "carton": [
        (_Path, {"d": "M13 22V10a2 2 0 0 1 .539-1.367L16 6H8L5.539 8.633A2 2 0 0 0 5 10v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V10a2 2 0 0 0-.539-1.367L16 6V3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M5 10h8"}),
    ],
    "carton-off": [
        (_Path, {"d": "M10 10H5v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-1"}),
        (_Path, {"d": "M13 22v-9"}),
        (_Path, {"d": "M13.902 8.245 16 6h-4.343"}),
        (_Path, {"d": "M19 13.343V10a2 2 0 0 0-.539-1.367L16 6V3a1 1 0 0 0-1-1H9a1 1 0 0 0-.857.486"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M7.034 7.034 5.539 8.633A2 2 0 0 0 5 10"}),
    ],
    "case-lower": [
        (_Path, {"d": "M10 9v7"}),
        (_Path, {"d": "M14 6v10"}),
        (_Circle, {"cx": 17.5, "cy": 12.5, "r": 3.5}),
        (_Circle, {"cx": 6.5, "cy": 12.5, "r": 3.5}),
    ],
    "case-sensitive": [
        (_Path, {"d": "m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16"}),
        (_Path, {"d": "M22 9v7"}),
        (_Path, {"d": "M3.304 13h6.392"}),
        (_Circle, {"cx": 18.5, "cy": 12.5, "r": 3.5}),
    ],
    "case-upper": [
        (_Path, {"d": "M15 11h4.5a1 1 0 0 1 0 5h-4a.5.5 0 0 1-.5-.5v-9a.5.5 0 0 1 .5-.5h3a1 1 0 0 1 0 5"}),
        (_Path, {"d": "m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16"}),
        (_Path, {"d": "M3.304 13h6.392"}),
    ],
    "cassette-tape": [
        (_Rect, {"width": 20, "height": 16, "x": 2, "y": 4, "rx": 2}),
        (_Circle, {"cx": 8, "cy": 10, "r": 2}),
        (_Path, {"d": "M8 12h8"}),
        (_Circle, {"cx": 16, "cy": 10, "r": 2}),
        (_Path, {"d": "m6 20 .7-2.9A1.4 1.4 0 0 1 8.1 16h7.8a1.4 1.4 0 0 1 1.4 1l.7 3"}),
    ],
    "cast": [
        (_Path, {"d": "M2 8V6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-6"}),
        (_Path, {"d": "M2 12a9 9 0 0 1 8 8"}),
        (_Path, {"d": "M2 16a5 5 0 0 1 4 4"}),
        (_Line, {"x1": 2, "x2": 2.01, "y1": 20, "y2": 20}),
    ],
    "castle": [
        (_Path, {"d": "M10 5V3"}),
        (_Path, {"d": "M14 5V3"}),
        (_Path, {"d": "M15 21v-3a3 3 0 0 0-6 0v3"}),
        (_Path, {"d": "M18 3v8"}),
        (_Path, {"d": "M18 5H6"}),
        (_Path, {"d": "M22 11H2"}),
        (_Path, {"d": "M22 9v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9"}),
        (_Path, {"d": "M6 3v8"}),
    ],
    "cat": [
        (_Path, {"d": "M12 5c.67 0 1.35.09 2 .26 1.78-2 5.03-2.84 6.42-2.26 1.4.58-.42 7-.42 7 .57 1.07 1 2.24 1 3.44C21 17.9 16.97 21 12 21s-9-3-9-7.56c0-1.25.5-2.4 1-3.44 0 0-1.89-6.42-.5-7s4.72.23 6.5 2.23A9 9 0 0 1 12 5"}),
        (_Path, {"d": "M8 14v.5"}),
        (_Path, {"d": "M16 14v.5"}),
        (_Path, {"d": "M11.25 16.25h1.5L12 17z"}),
    ],
    "cctv": [
        (_Path, {"d": "M16.75 12h3.632a1 1 0 0 1 .894 1.447l-2.034 4.069a1 1 0 0 1-1.708.134l-2.124-2.97"}),
        (_Path, {"d": "M17.106 9.053a1 1 0 0 1 .447 1.341l-3.106 6.211a1 1 0 0 1-1.342.447L3.61 12.3a2.92 2.92 0 0 1-1.3-3.91L3.69 5.6a2.92 2.92 0 0 1 3.92-1.3z"}),
        (_Path, {"d": "M2 19h3.76a2 2 0 0 0 1.8-1.1L9 15"}),
        (_Path, {"d": "M2 21v-4"}),
        (_Path, {"d": "M7 9h.01"}),
    ],
    "cctv-off": [
        (_Path, {"d": "m12.309 6.652 4.797 2.401a1 1 0 0 1 .447 1.341l-.501 1.001.605.605h2.725a1 1 0 0 1 .894 1.447l-.724 1.448"}),
        (_Path, {"d": "m15.166 15.166-.719 1.439a1 1 0 0 1-1.342.447L3.61 12.3a2.92 2.92 0 0 1-1.3-3.91L3.69 5.6a2.9 2.9 0 0 1 .873-1.037"}),
        (_Path, {"d": "M2 19h3.76a2 2 0 0 0 1.8-1.1l1.441-2.902"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M2 21v-4"}),
        (_Path, {"d": "M7 9h.01"}),
    ],
    "certificate": [
        (_Path, {"d": "M12 10H6"}),
        (_Path, {"d": "m20.69 15.479 1.29 4.88a.5.5 0 0 1-.698.591l-1.843-.849a1 1 0 0 0-.879.001l-1.846.85a.5.5 0 0 1-.692-.593l1.29-4.88"}),
        (_Path, {"d": "M22 6.675V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h8"}),
        (_Path, {"d": "M6 14h4"}),
        (_Circle, {"cx": 19, "cy": 13, "r": 3}),
    ],
    "chart-area": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 11.207a.5.5 0 0 1 .146-.353l2-2a.5.5 0 0 1 .708 0l3.292 3.292a.5.5 0 0 0 .708 0l4.292-4.292a.5.5 0 0 1 .854.353V16a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1z"}),
    ],
    "chart-bar": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 16h8"}),
        (_Path, {"d": "M7 11h12"}),
        (_Path, {"d": "M7 6h3"}),
    ],
    "chart-bar-big": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Rect, {"x": 7, "y": 13, "width": 9, "height": 4, "rx": 1}),
        (_Rect, {"x": 7, "y": 5, "width": 12, "height": 4, "rx": 1}),
    ],
    "chart-bar-decreasing": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 11h8"}),
        (_Path, {"d": "M7 16h3"}),
        (_Path, {"d": "M7 6h12"}),
    ],
    "chart-bar-increasing": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 11h8"}),
        (_Path, {"d": "M7 16h12"}),
        (_Path, {"d": "M7 6h3"}),
    ],
    "chart-bar-square": [
        (_Path, {"d": "M7.5 14.25v2.25m3-4.5v4.5m3-6.75v6.75m3-9v9M6 20.25h12A2.25 2.25 0 0 0 20.25 18V6A2.25 2.25 0 0 0 18 3.75H6A2.25 2.25 0 0 0 3.75 6v12A2.25 2.25 0 0 0 6 20.25Z"}),
    ],
    "chart-bar-stacked": [
        (_Path, {"d": "M11 13v4"}),
        (_Path, {"d": "M15 5v4"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Rect, {"x": 7, "y": 13, "width": 9, "height": 4, "rx": 1}),
        (_Rect, {"x": 7, "y": 5, "width": 12, "height": 4, "rx": 1}),
    ],
    "chart-bell-curve": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 16c3.5 0 2.5-10 6-10s2.5 10 6 10"}),
    ],
    "chart-candlestick": [
        (_Path, {"d": "M9 5v4"}),
        (_Rect, {"width": 4, "height": 6, "x": 7, "y": 9, "rx": 1}),
        (_Path, {"d": "M9 15v2"}),
        (_Path, {"d": "M17 3v2"}),
        (_Rect, {"width": 4, "height": 8, "x": 15, "y": 5, "rx": 1}),
        (_Path, {"d": "M17 13v3"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
    ],
    "chart-column": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M18 17V9"}),
        (_Path, {"d": "M13 17V5"}),
        (_Path, {"d": "M8 17v-3"}),
    ],
    "chart-column-big": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Rect, {"x": 15, "y": 5, "width": 4, "height": 12, "rx": 1}),
        (_Rect, {"x": 7, "y": 8, "width": 4, "height": 9, "rx": 1}),
    ],
    "chart-column-decreasing": [
        (_Path, {"d": "M13 17V9"}),
        (_Path, {"d": "M18 17v-3"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M8 17V5"}),
    ],
    "chart-column-increasing": [
        (_Path, {"d": "M13 17V9"}),
        (_Path, {"d": "M18 17V5"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M8 17v-3"}),
    ],
    "chart-column-stacked": [
        (_Path, {"d": "M11 13H7"}),
        (_Path, {"d": "M19 9h-4"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Rect, {"x": 15, "y": 5, "width": 4, "height": 12, "rx": 1}),
        (_Rect, {"x": 7, "y": 8, "width": 4, "height": 9, "rx": 1}),
    ],
    "chart-gantt": [
        (_Path, {"d": "M10 6h8"}),
        (_Path, {"d": "M12 16h6"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M8 11h7"}),
    ],
    "chart-line": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "m19 9-5 5-4-4-3 3"}),
    ],
    "chart-network": [
        (_Path, {"d": "m13.11 7.664 1.78 2.672"}),
        (_Path, {"d": "m14.162 12.788-3.324 1.424"}),
        (_Path, {"d": "m20 4-6.06 1.515"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Circle, {"cx": 12, "cy": 6, "r": 2}),
        (_Circle, {"cx": 16, "cy": 12, "r": 2}),
        (_Circle, {"cx": 9, "cy": 15, "r": 2}),
    ],
    "chart-no-axes-column": [
        (_Path, {"d": "M5 21v-6"}),
        (_Path, {"d": "M12 21V3"}),
        (_Path, {"d": "M19 21V9"}),
    ],
    "chart-no-axes-column-decreasing": [
        (_Path, {"d": "M5 21V3"}),
        (_Path, {"d": "M12 21V9"}),
        (_Path, {"d": "M19 21v-6"}),
    ],
    "chart-no-axes-column-increasing": [
        (_Path, {"d": "M5 21v-6"}),
        (_Path, {"d": "M12 21V9"}),
        (_Path, {"d": "M19 21V3"}),
    ],
    "chart-no-axes-combined": [
        (_Path, {"d": "M12 16v5"}),
        (_Path, {"d": "M16 14.639V21"}),
        (_Path, {"d": "M20 10.656V21"}),
        (_Path, {"d": "m22 3-8.646 8.646a.5.5 0 0 1-.708 0L9.354 8.354a.5.5 0 0 0-.707 0L2 15"}),
        (_Path, {"d": "M4 18.463V21"}),
        (_Path, {"d": "M8 14.656V21"}),
    ],
    "chart-no-axes-gantt": [
        (_Path, {"d": "M6 5h12"}),
        (_Path, {"d": "M4 12h10"}),
        (_Path, {"d": "M12 19h8"}),
    ],
    "chart-pie": [
        (_Path, {"d": "M21 12c.552 0 1.005-.449.95-.998a10 10 0 0 0-8.953-8.951c-.55-.055-.998.398-.998.95v8a1 1 0 0 0 1 1z"}),
        (_Path, {"d": "M21.21 15.89A10 10 0 1 1 8 2.83"}),
    ],
    "chart-quadrant": [
        (_Path, {"d": "M13 3v18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Circle, {"cx": 17.5, "cy": 5.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 19.5, "cy": 16.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 7.5, "cy": 16.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 7.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
    ],
    "chart-radar": [
        (_Path, {"d": "M12 2v10"}),
        (_Path, {"d": "m16 18 3.085-8.125L12 4.103 3.473 9.442l3.196 10.554z"}),
        (_Path, {"d": "m2 9 10 3 6 9"}),
        (_Path, {"d": "m6 21 6-9 10-3"}),
    ],
    "chart-scatter": [
        (_Circle, {"cx": 7.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 18.5, "cy": 5.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 11.5, "cy": 11.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 7.5, "cy": 16.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 17.5, "cy": 14.5, "r": 0.5, "fill": "currentColor"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
    ],
    "chart-spline": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 16c.5-2 1.5-7 4-7 2 0 2 3 4 3 2.5 0 4.5-5 5-7"}),
    ],
    "chat-bubble-bottom-center": [
        (_Path, {"d": "M2.25 12.76c0 1.6 1.123 2.994 2.707 3.227 1.068.157 2.148.279 3.238.364.466.037.893.281 1.153.671L12 21l2.652-3.978c.26-.39.687-.634 1.153-.67 1.09-.086 2.17-.208 3.238-.365 1.584-.233 2.707-1.626 2.707-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018Z"}),
    ],
    "chat-bubble-bottom-center-text": [
        (_Path, {"d": "M7.5 8.25h9m-9 3H12m-9.75 1.51c0 1.6 1.123 2.994 2.707 3.227 1.129.166 2.27.293 3.423.379.35.026.67.21.865.501L12 21l2.755-4.133a1.14 1.14 0 0 1 .865-.501 48.172 48.172 0 0 0 3.423-.379c1.584-.233 2.707-1.626 2.707-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018Z"}),
    ],
    "chat-bubble-left": [
        (_Path, {"d": "M2.25 12.76c0 1.6 1.123 2.994 2.707 3.227 1.087.16 2.185.283 3.293.369V21l4.076-4.076a1.526 1.526 0 0 1 1.037-.443 48.282 48.282 0 0 0 5.68-.494c1.584-.233 2.707-1.626 2.707-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018Z"}),
    ],
    "chat-bubble-left-ellipsis": [
        (_Path, {"d": "M8.625 9.75a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H8.25m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H12m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0h-.375m-13.5 3.01c0 1.6 1.123 2.994 2.707 3.227 1.087.16 2.185.283 3.293.369V21l4.184-4.183a1.14 1.14 0 0 1 .778-.332 48.294 48.294 0 0 0 5.83-.498c1.585-.233 2.708-1.626 2.708-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018Z"}),
    ],
    "chat-bubble-left-right": [
        (_Path, {"d": "M20.25 8.511c.884.284 1.5 1.128 1.5 2.097v4.286c0 1.136-.847 2.1-1.98 2.193-.34.027-.68.052-1.02.072v3.091l-3-3c-1.354 0-2.694-.055-4.02-.163a2.115 2.115 0 0 1-.825-.242m9.345-8.334a2.126 2.126 0 0 0-.476-.095 48.64 48.64 0 0 0-8.048 0c-1.131.094-1.976 1.057-1.976 2.192v4.286c0 .837.46 1.58 1.155 1.951m9.345-8.334V6.637c0-1.621-1.152-3.026-2.76-3.235A48.455 48.455 0 0 0 11.25 3c-2.115 0-4.198.137-6.24.402-1.608.209-2.76 1.614-2.76 3.235v6.226c0 1.621 1.152 3.026 2.76 3.235.577.075 1.157.14 1.74.194V21l4.155-4.155"}),
    ],
    "chat-bubble-oval-left": [
        (_Path, {"d": "M12 20.25c4.97 0 9-3.694 9-8.25s-4.03-8.25-9-8.25S3 7.444 3 12c0 2.104.859 4.023 2.273 5.48.432.447.74 1.04.586 1.641a4.483 4.483 0 0 1-.923 1.785A5.969 5.969 0 0 0 6 21c1.282 0 2.47-.402 3.445-1.087.81.22 1.668.337 2.555.337Z"}),
    ],
    "chat-bubble-oval-left-ellipsis": [
        (_Path, {"d": "M8.625 12a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H8.25m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H12m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0h-.375M21 12c0 4.556-4.03 8.25-9 8.25a9.764 9.764 0 0 1-2.555-.337A5.972 5.972 0 0 1 5.41 20.97a5.969 5.969 0 0 1-.474-.065 4.48 4.48 0 0 0 .978-2.025c.09-.457-.133-.901-.467-1.226C3.93 16.178 3 14.189 3 12c0-4.556 4.03-8.25 9-8.25s9 3.694 9 8.25Z"}),
    ],
    "check": [
        (_Path, {"d": "M20 6 9 17l-5-5"}),
    ],
    "check-badge": [
        (_Path, {"d": "M9 12.75 11.25 15 15 9.75M21 12c0 1.268-.63 2.39-1.593 3.068a3.745 3.745 0 0 1-1.043 3.296 3.745 3.745 0 0 1-3.296 1.043A3.745 3.745 0 0 1 12 21c-1.268 0-2.39-.63-3.068-1.593a3.746 3.746 0 0 1-3.296-1.043 3.745 3.745 0 0 1-1.043-3.296A3.745 3.745 0 0 1 3 12c0-1.268.63-2.39 1.593-3.068a3.745 3.745 0 0 1 1.043-3.296 3.746 3.746 0 0 1 3.296-1.043A3.746 3.746 0 0 1 12 3c1.268 0 2.39.63 3.068 1.593a3.746 3.746 0 0 1 3.296 1.043 3.746 3.746 0 0 1 1.043 3.296A3.745 3.745 0 0 1 21 12Z"}),
    ],
    "check-check": [
        (_Path, {"d": "M18 6 7 17l-5-5"}),
        (_Path, {"d": "m22 10-7.5 7.5L13 16"}),
    ],
    "check-circle": [
        (_Path, {"d": "M21.801 10A10 10 0 1 1 17 3.335"}),
        (_Path, {"d": "m9 11 3 3L22 4"}),
    ],
    "check-circle-2": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
    ],
    "check-line": [
        (_Path, {"d": "M20 4 9 15"}),
        (_Path, {"d": "M21 19H3"}),
        (_Path, {"d": "m9 15-5-5"}),
    ],
    "check-square": [
        (_Path, {"d": "M21 10.656V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h12.344"}),
        (_Path, {"d": "m9 11 3 3L22 4"}),
    ],
    "check-square-2": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
    ],
    "cheese": [
        (_Path, {"d": "M14 11a3 3 0 0 1-6 0 5 5 0 0 1 6 0"}),
        (_Path, {"d": "M14.292 2.436a1.55 1.55 0 0 1 1.463-.088l.278.13A10.33 10.33 0 0 1 22 11v8a2 2 0 0 1-2 2h-1.75a.28.28 0 0 1-.265-.25 2 2 0 0 0-3.97 0 .28.28 0 0 1-.265.25H4a2 2 0 0 1-2-2v-.75a.28.28 0 0 1 .25-.265 2 2 0 0 0-.046-3.975.21.21 0 0 1-.204-.214v-2.678a2 2 0 0 1 .952-1.703l6.062-3.732a.3.3 0 0 1 .27-.002A2.5 2.5 0 0 0 13 3.5l-.002-.104a.3.3 0 0 1 .122-.24z"}),
        (_Path, {"d": "M22 11h-8"}),
        (_Path, {"d": "M8 11H2"}),
    ],
    "chef-hat": [
        (_Path, {"d": "M10 11v5"}),
        (_Path, {"d": "M14 11v5"}),
        (_Path, {"d": "M6 12.65c0-.457-.316-.844-.727-1.041A4 4 0 0 1 7.52 4.034a1.53 1.53 0 0 0 1.367-.547 4 4 0 0 1 6.225 0 1.53 1.53 0 0 0 1.367.547 4 4 0 0 1 2.248 7.575c-.411.197-.727.584-.727 1.04V19a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2z"}),
        (_Path, {"d": "M6 16h12"}),
    ],
    "cherry": [
        (_Path, {"d": "M2 17a5 5 0 0 0 10 0c0-2.76-2.5-5-5-3-2.5-2-5 .24-5 3"}),
        (_Path, {"d": "M12 17a5 5 0 0 0 10 0c0-2.76-2.5-5-5-3-2.5-2-5 .24-5 3"}),
        (_Path, {"d": "M7 14c3.22-2.91 4.29-8.75 5-12 1.66 2.38 4.94 9 5 12"}),
        (_Path, {"d": "M22 9c-4.29 0-7.14-2.33-10-7 5.71 0 10 4.67 10 7"}),
    ],
    "chess-bishop": [
        (_Path, {"d": "M5 20a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M15 18c1.5-.615 3-2.461 3-4.923C18 8.769 14.5 4.462 12 2 9.5 4.462 6 8.77 6 13.077 6 15.539 7.5 17.385 9 18"}),
        (_Path, {"d": "m16 7-2.5 2.5"}),
        (_Path, {"d": "M9 2h6"}),
    ],
    "chess-king": [
        (_Path, {"d": "M4 20a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "m6.7 18-1-1C4.35 15.682 3 14.09 3 12a5 5 0 0 1 4.95-5c1.584 0 2.7.455 4.05 1.818C13.35 7.455 14.466 7 16.05 7A5 5 0 0 1 21 12c0 2.082-1.359 3.673-2.7 5l-1 1"}),
        (_Path, {"d": "M10 4h4"}),
        (_Path, {"d": "M12 2v6.818"}),
    ],
    "chess-knight": [
        (_Path, {"d": "M5 20a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M16.5 18c1-2 2.5-5 2.5-9a7 7 0 0 0-7-7H6.635a1 1 0 0 0-.768 1.64L7 5l-2.32 5.802a2 2 0 0 0 .95 2.526l2.87 1.456"}),
        (_Path, {"d": "m15 5 1.425-1.425"}),
        (_Path, {"d": "m17 8 1.53-1.53"}),
        (_Path, {"d": "M9.713 12.185 7 18"}),
    ],
    "chess-pawn": [
        (_Path, {"d": "M5 20a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "m14.5 10 1.5 8"}),
        (_Path, {"d": "M7 10h10"}),
        (_Path, {"d": "m8 18 1.5-8"}),
        (_Circle, {"cx": 12, "cy": 6, "r": 4}),
    ],
    "chess-queen": [
        (_Path, {"d": "m10.68 5.499-.996 4.982a.65.65 0 0 1-1.131.295L5.885 7.663"}),
        (_Path, {"d": "m13.32 5.5.995 4.98a.65.65 0 0 0 1.131.296l2.668-3.113"}),
        (_Path, {"d": "M20.428 8.952 17.5 18"}),
        (_Path, {"d": "M4 20a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M6.5 18 3.571 8.952"}),
        (_Circle, {"cx": 12, "cy": 4, "r": 2}),
        (_Circle, {"cx": 20, "cy": 7, "r": 2}),
        (_Circle, {"cx": 4, "cy": 7, "r": 2}),
    ],
    "chess-rook": [
        (_Path, {"d": "M5 20a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M10 2v2"}),
        (_Path, {"d": "M14 2v2"}),
        (_Path, {"d": "m17 18-1-9"}),
        (_Path, {"d": "M6 2v5a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V2"}),
        (_Path, {"d": "M6 4h12"}),
        (_Path, {"d": "m7 18 1-9"}),
    ],
    "chevron-double-down": [
        (_Path, {"d": "m4.5 5.25 7.5 7.5 7.5-7.5m-15 6 7.5 7.5 7.5-7.5"}),
    ],
    "chevron-double-left": [
        (_Path, {"d": "m18.75 4.5-7.5 7.5 7.5 7.5m-6-15L5.25 12l7.5 7.5"}),
    ],
    "chevron-double-right": [
        (_Path, {"d": "m5.25 4.5 7.5 7.5-7.5 7.5m6-15 7.5 7.5-7.5 7.5"}),
    ],
    "chevron-double-up": [
        (_Path, {"d": "m4.5 18.75 7.5-7.5 7.5 7.5"}),
        (_Path, {"d": "m4.5 12.75 7.5-7.5 7.5 7.5"}),
    ],
    "chevron-down": [
        (_Path, {"d": "m6 9 6 6 6-6"}),
    ],
    "chevron-down-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m16 10-4 4-4-4"}),
    ],
    "chevron-down-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m16 10-4 4-4-4"}),
    ],
    "chevron-first": [
        (_Path, {"d": "m17 18-6-6 6-6"}),
        (_Path, {"d": "M7 6v12"}),
    ],
    "chevron-last": [
        (_Path, {"d": "m7 18 6-6-6-6"}),
        (_Path, {"d": "M17 6v12"}),
    ],
    "chevron-left": [
        (_Path, {"d": "m15 18-6-6 6-6"}),
    ],
    "chevron-left-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m14 16-4-4 4-4"}),
    ],
    "chevron-left-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m14 16-4-4 4-4"}),
    ],
    "chevron-right": [
        (_Path, {"d": "m9 18 6-6-6-6"}),
    ],
    "chevron-right-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m10 8 4 4-4 4"}),
    ],
    "chevron-right-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m10 8 4 4-4 4"}),
    ],
    "chevron-up": [
        (_Path, {"d": "m18 15-6-6-6 6"}),
    ],
    "chevron-up-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m8 14 4-4 4 4"}),
    ],
    "chevron-up-down": [
        (_Path, {"d": "M8.25 15 12 18.75 15.75 15m-7.5-6L12 5.25 15.75 9"}),
    ],
    "chevron-up-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m8 14 4-4 4 4"}),
    ],
    "chevrons-down": [
        (_Path, {"d": "m7 6 5 5 5-5"}),
        (_Path, {"d": "m7 13 5 5 5-5"}),
    ],
    "chevrons-down-up": [
        (_Path, {"d": "m7 20 5-5 5 5"}),
        (_Path, {"d": "m7 4 5 5 5-5"}),
    ],
    "chevrons-down-up-offset": [
        (_Path, {"d": "m11 17 5-5 5 5"}),
        (_Path, {"d": "m3 7 5 5 5-5"}),
    ],
    "chevrons-from-axis-dashed-horizontal": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
        (_Path, {"d": "m8 17 4 4 4-4"}),
        (_Path, {"d": "m8 7 4-4 4 4"}),
    ],
    "chevrons-from-axis-dashed-vertical": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "m17 8 4 4-4 4"}),
        (_Path, {"d": "m7 8-4 4 4 4"}),
    ],
    "chevrons-from-axis-horizontal": [
        (_Path, {"d": "M22 12H2"}),
        (_Path, {"d": "m8 17 4 4 4-4"}),
        (_Path, {"d": "m8 7 4-4 4 4"}),
    ],
    "chevrons-from-axis-vertical": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "m17 8 4 4-4 4"}),
        (_Path, {"d": "m7 8-4 4 4 4"}),
    ],
    "chevrons-left": [
        (_Path, {"d": "m11 17-5-5 5-5"}),
        (_Path, {"d": "m18 17-5-5 5-5"}),
    ],
    "chevrons-left-right": [
        (_Path, {"d": "m9 7-5 5 5 5"}),
        (_Path, {"d": "m15 7 5 5-5 5"}),
    ],
    "chevrons-left-right-ellipsis": [
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M16 12h.01"}),
        (_Path, {"d": "m17 7 5 5-5 5"}),
        (_Path, {"d": "m7 7-5 5 5 5"}),
        (_Path, {"d": "M8 12h.01"}),
    ],
    "chevrons-right": [
        (_Path, {"d": "m6 17 5-5-5-5"}),
        (_Path, {"d": "m13 17 5-5-5-5"}),
    ],
    "chevrons-right-left": [
        (_Path, {"d": "m20 17-5-5 5-5"}),
        (_Path, {"d": "m4 17 5-5-5-5"}),
    ],
    "chevrons-right-left-offset": [
        (_Path, {"d": "m17 13-5-5 5-5"}),
        (_Path, {"d": "m7 21 5-5-5-5"}),
    ],
    "chevrons-to-axis-dashed-horizontal": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "m16 21-4-4-4 4"}),
        (_Path, {"d": "m16 3-4 4-4-4"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
    ],
    "chevrons-to-axis-dashed-vertical": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "m21 8-4 4 4 4"}),
        (_Path, {"d": "m3 8 4 4-4 4"}),
    ],
    "chevrons-to-axis-horizontal": [
        (_Path, {"d": "m16 21-4-4-4 4"}),
        (_Path, {"d": "m16 3-4 4-4-4"}),
        (_Path, {"d": "M22 12H2"}),
    ],
    "chevrons-to-axis-vertical": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "m21 8-4 4 4 4"}),
        (_Path, {"d": "m3 8 4 4-4 4"}),
    ],
    "chevrons-up": [
        (_Path, {"d": "m17 11-5-5-5 5"}),
        (_Path, {"d": "m17 18-5-5-5 5"}),
    ],
    "chevrons-up-down": [
        (_Path, {"d": "m7 15 5 5 5-5"}),
        (_Path, {"d": "m7 9 5-5 5 5"}),
    ],
    "chocolate-bar": [
        (_Path, {"d": "M12 2v10"}),
        (_Path, {"d": "M17 12V4.4a.4.4 0 0 0-.4-.4A1.6 1.6 0 0 1 15 2.4a.4.4 0 0 0-.4-.4H9a2 2 0 0 0-2 2v8"}),
        (_Path, {"d": "M5 14a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v2a1 1 0 0 1-1 1 2 2 0 0 1-.9-.203l-1.2-.594a2 2 0 0 0-1.8 0l-1.2.594a2 2 0 0 1-1.8 0l-1.2-.594a2 2 0 0 0-1.8 0l-1.2.594a2 2 0 0 1-.9.198A1 1 0 0 1 5 16z"}),
        (_Path, {"d": "M7 16.748V20a2 2 0 0 0 2 2h6a2 2 0 0 0 2-2v-3.252"}),
        (_Path, {"d": "M7 7h10"}),
    ],
    "church": [
        (_Path, {"d": "M10 9h4"}),
        (_Path, {"d": "M12 7v5"}),
        (_Path, {"d": "M14 21v-3a2 2 0 0 0-4 0v3"}),
        (_Path, {"d": "m18 9 3.52 2.147a1 1 0 0 1 .48.854V19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-6.999a1 1 0 0 1 .48-.854L6 9"}),
        (_Path, {"d": "M6 21V7a1 1 0 0 1 .376-.782l5-3.999a1 1 0 0 1 1.249.001l5 4A1 1 0 0 1 18 7v14"}),
    ],
    "cigarette": [
        (_Path, {"d": "M17 12H3a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h14"}),
        (_Path, {"d": "M18 8c0-2.5-2-2.5-2-5"}),
        (_Path, {"d": "M21 16a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"}),
        (_Path, {"d": "M22 8c0-2.5-2-2.5-2-5"}),
        (_Path, {"d": "M7 12v4"}),
    ],
    "cigarette-off": [
        (_Path, {"d": "M12 12H3a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h13"}),
        (_Path, {"d": "M18 8c0-2.5-2-2.5-2-5"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21 12a1 1 0 0 1 1 1v2a1 1 0 0 1-.5.866"}),
        (_Path, {"d": "M22 8c0-2.5-2-2.5-2-5"}),
        (_Path, {"d": "M7 12v4"}),
    ],
    "cinema": [
        (_Path, {"d": "M14 22a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M15.03 8.44a.65.65 0 0 1 0 1.12l-4.06 2.35a.64.64 0 0 1-.97-.56v-4.7a.647.647 0 0 1 .96-.56z"}),
        (_Path, {"d": "M2 22a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2"}),
        (_Rect, {"x": 2, "y": 2, "width": 20, "height": 14, "rx": 2}),
    ],
    "circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-alert": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12.01, "y1": 16, "y2": 16}),
    ],
    "circle-arrow-down": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 8v8"}),
        (_Path, {"d": "m8 12 4 4 4-4"}),
    ],
    "circle-arrow-down-left-exit": [
        (_Path, {"d": "M2 12a10 10 0 1 1 10 10"}),
        (_Path, {"d": "m2 22 10-10"}),
        (_Path, {"d": "M8 22H2v-6"}),
    ],
    "circle-arrow-down-right-exit": [
        (_Path, {"d": "M12 22a10 10 0 1 1 10-10"}),
        (_Path, {"d": "M22 22 12 12"}),
        (_Path, {"d": "M22 16v6h-6"}),
    ],
    "circle-arrow-left": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m12 8-4 4 4 4"}),
        (_Path, {"d": "M16 12H8"}),
    ],
    "circle-arrow-out-down-left": [
        (_Path, {"d": "M2 12a10 10 0 1 1 10 10"}),
        (_Path, {"d": "m2 22 10-10"}),
        (_Path, {"d": "M8 22H2v-6"}),
    ],
    "circle-arrow-out-down-right": [
        (_Path, {"d": "M12 22a10 10 0 1 1 10-10"}),
        (_Path, {"d": "M22 22 12 12"}),
        (_Path, {"d": "M22 16v6h-6"}),
    ],
    "circle-arrow-out-up-left": [
        (_Path, {"d": "M2 8V2h6"}),
        (_Path, {"d": "m2 2 10 10"}),
        (_Path, {"d": "M12 2A10 10 0 1 1 2 12"}),
    ],
    "circle-arrow-out-up-right": [
        (_Path, {"d": "M22 12A10 10 0 1 1 12 2"}),
        (_Path, {"d": "M22 2 12 12"}),
        (_Path, {"d": "M16 2h6v6"}),
    ],
    "circle-arrow-right": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m12 16 4-4-4-4"}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "circle-arrow-up": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m16 12-4-4-4 4"}),
        (_Path, {"d": "M12 16V8"}),
    ],
    "circle-arrow-up-left-exit": [
        (_Path, {"d": "M2 8V2h6"}),
        (_Path, {"d": "m2 2 10 10"}),
        (_Path, {"d": "M12 2A10 10 0 1 1 2 12"}),
    ],
    "circle-arrow-up-right-exit": [
        (_Path, {"d": "M22 12A10 10 0 1 1 12 2"}),
        (_Path, {"d": "M22 2 12 12"}),
        (_Path, {"d": "M16 2h6v6"}),
    ],
    "circle-bounce": [
        (_Path, {"d": "M2 13c2.5.5 5 4 5 8 0-2.16 1.813-7.536 6-11.293"}),
        (_Circle, {"cx": 19, "cy": 6, "r": 3}),
    ],
    "circle-check": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
    ],
    "circle-check-big": [
        (_Path, {"d": "M21.801 10A10 10 0 1 1 17 3.335"}),
        (_Path, {"d": "m9 11 3 3L22 4"}),
    ],
    "circle-chevron-down": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m16 10-4 4-4-4"}),
    ],
    "circle-chevron-left": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m14 16-4-4 4-4"}),
    ],
    "circle-chevron-right": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m10 8 4 4-4 4"}),
    ],
    "circle-chevron-up": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m8 14 4-4 4 4"}),
    ],
    "circle-chevrons-down": [
        (_Path, {"d": "m9 14 3 3 3-3"}),
        (_Path, {"d": "m9 8 3 3 3-3"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-chevrons-left": [
        (_Path, {"d": "m10 9-3 3 3 3"}),
        (_Path, {"d": "m16 9-3 3 3 3"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-chevrons-right": [
        (_Path, {"d": "m14 15 3-3-3-3"}),
        (_Path, {"d": "m8 15 3-3-3-3"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-chevrons-up": [
        (_Path, {"d": "m15 10-3-3-3 3"}),
        (_Path, {"d": "m15 16-3-3-3 3"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-dashed": [
        (_Path, {"d": "M10.1 2.182a10 10 0 0 1 3.8 0"}),
        (_Path, {"d": "M13.9 21.818a10 10 0 0 1-3.8 0"}),
        (_Path, {"d": "M17.609 3.721a10 10 0 0 1 2.69 2.7"}),
        (_Path, {"d": "M2.182 13.9a10 10 0 0 1 0-3.8"}),
        (_Path, {"d": "M20.279 17.609a10 10 0 0 1-2.7 2.69"}),
        (_Path, {"d": "M21.818 10.1a10 10 0 0 1 0 3.8"}),
        (_Path, {"d": "M3.721 6.391a10 10 0 0 1 2.7-2.69"}),
        (_Path, {"d": "M6.391 20.279a10 10 0 0 1-2.69-2.7"}),
    ],
    "circle-dashed-check": [
        (_Path, {"d": "M10.1 2.182a10 10 0 0 1 3.8 0"}),
        (_Path, {"d": "M13.9 21.818a10 10 0 0 1-3.8 0"}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
        (_Path, {"d": "M17.609 3.721a10 10 0 0 1 2.69 2.7"}),
        (_Path, {"d": "M2.182 13.9a10 10 0 0 1 0-3.8"}),
        (_Path, {"d": "M20.279 17.609a10 10 0 0 1-2.7 2.69"}),
        (_Path, {"d": "M21.818 10.1a10 10 0 0 1 0 3.8"}),
        (_Path, {"d": "M3.721 6.391a10 10 0 0 1 2.7-2.69"}),
        (_Path, {"d": "M6.391 20.279a10 10 0 0 1-2.69-2.7"}),
    ],
    "circle-divide": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 8, "x2": 16, "y1": 12, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12, "y1": 16, "y2": 16}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 8}),
    ],
    "circle-dollar-sign": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8"}),
        (_Path, {"d": "M12 18V6"}),
    ],
    "circle-dot": [
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-dot-dashed": [
        (_Path, {"d": "M10.1 2.18a9.9 9.9 0 0 1 3.8 0"}),
        (_Path, {"d": "M17.6 3.71a10 10 0 0 1 2.69 2.7"}),
        (_Path, {"d": "M21.82 10.1a9.9 9.9 0 0 1 0 3.8"}),
        (_Path, {"d": "M20.29 17.6a10 10 0 0 1-2.7 2.69"}),
        (_Path, {"d": "M13.9 21.82a9.9 9.9 0 0 1-3.8 0"}),
        (_Path, {"d": "M6.4 20.29a10 10 0 0 1-2.69-2.7"}),
        (_Path, {"d": "M2.18 13.9a9.9 9.9 0 0 1 0-3.8"}),
        (_Path, {"d": "M3.71 6.4a10 10 0 0 1 2.7-2.69"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
    ],
    "circle-ellipsis": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M17 12h.01"}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M7 12h.01"}),
    ],
    "circle-equal": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M7 10h10"}),
        (_Path, {"d": "M7 14h10"}),
    ],
    "circle-euro": [
        (_Path, {"d": "M15 9.4a4 4 0 1 0 0 5.2"}),
        (_Path, {"d": "M7 12h5"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-exclamation-point": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12.01, "y1": 16, "y2": 16}),
    ],
    "circle-fading-arrow-up": [
        (_Path, {"d": "M12 2a10 10 0 0 1 7.38 16.75"}),
        (_Path, {"d": "m16 12-4-4-4 4"}),
        (_Path, {"d": "M12 16V8"}),
        (_Path, {"d": "M2.5 8.875a10 10 0 0 0-.5 3"}),
        (_Path, {"d": "M2.83 16a10 10 0 0 0 2.43 3.4"}),
        (_Path, {"d": "M4.636 5.235a10 10 0 0 1 .891-.857"}),
        (_Path, {"d": "M8.644 21.42a10 10 0 0 0 7.631-.38"}),
    ],
    "circle-fading-check": [
        (_Path, {"d": "M12 2a10 10 0 0 1 7.38 16.75"}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
        (_Path, {"d": "M2.5 8.875a10 10 0 0 0-.5 3"}),
        (_Path, {"d": "M2.83 16a10 10 0 0 0 2.43 3.4"}),
        (_Path, {"d": "M4.636 5.235a10 10 0 0 1 .891-.857"}),
        (_Path, {"d": "M8.644 21.42a10 10 0 0 0 7.631-.38"}),
    ],
    "circle-fading-play": [
        (_Path, {"d": "M12 2a10 10 0 0 1 7.38 16.75"}),
        (_Path, {"d": "M9 9.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997A1 1 0 0 1 9 14.996z"}),
        (_Path, {"d": "M2.5 8.875a10 10 0 0 0-.5 3"}),
        (_Path, {"d": "M2.83 16a10 10 0 0 0 2.43 3.4"}),
        (_Path, {"d": "M4.636 5.235a10 10 0 0 1 .891-.857"}),
        (_Path, {"d": "M8.644 21.42a10 10 0 0 0 7.631-.38"}),
    ],
    "circle-fading-plus": [
        (_Path, {"d": "M12 2a10 10 0 0 1 7.38 16.75"}),
        (_Path, {"d": "M12 8v8"}),
        (_Path, {"d": "M16 12H8"}),
        (_Path, {"d": "M2.5 8.875a10 10 0 0 0-.5 3"}),
        (_Path, {"d": "M2.83 16a10 10 0 0 0 2.43 3.4"}),
        (_Path, {"d": "M4.636 5.235a10 10 0 0 1 .891-.857"}),
        (_Path, {"d": "M8.644 21.42a10 10 0 0 0 7.631-.38"}),
    ],
    "circle-gauge": [
        (_Path, {"d": "M15.6 2.7a10 10 0 1 0 5.7 5.7"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
        (_Path, {"d": "M13.4 10.6 19 5"}),
    ],
    "circle-help": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "circle-letter-a": [
        (_Path, {"d": "M15 14H9"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m8 16 3.453-7.648a.6.6 0 0 1 1.094 0L16 16"}),
    ],
    "circle-letter-b": [
        (_Path, {"d": "M9 12h4.846a2.24 2.24 0 0 1 1.523.586 2 2 0 0 1 .001 2.828 2.24 2.24 0 0 1-1.524.586H9.5a.5.5 0 0 1-.5-.5v-7a.5.5 0 0 1 .5-.5H13a2 2 0 0 1 0 4"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-c": [
        (_Path, {"d": "M15 9.354a4 4 0 1 0 0 5.292"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-d": [
        (_Path, {"d": "M12 8a4 4 0 0 1 0 8H9.412A.41.41 0 0 1 9 15.588V8.412A.41.41 0 0 1 9.412 8z"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-e": [
        (_Path, {"d": "M15 8H9.5a.5.5 0 0 0-.5.5v7a.5.5 0 0 0 .5.5H15"}),
        (_Path, {"d": "M9 12h4"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-f": [
        (_Path, {"d": "M9 16V8.5a.5.5 0 0 1 .5-.5H15"}),
        (_Path, {"d": "M9 12h4"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-g": [
        (_Path, {"d": "M12.5 12H15v2.268a.88.88 0 0 1-.263.65A4 4 0 1 1 12 8h2.5"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-h": [
        (_Path, {"d": "M9 16V8"}),
        (_Path, {"d": "M15 16V8"}),
        (_Path, {"d": "M9 12h6"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-i": [
        (_Path, {"d": "M12 16V8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-j": [
        (_Path, {"d": "M14 8v5.5a1 1 0 0 1-5 0V13"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-k": [
        (_Path, {"d": "M9 16V8"}),
        (_Path, {"d": "m11 12 4 4"}),
        (_Path, {"d": "m15 8-6 6"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-l": [
        (_Path, {"d": "M9 8v7.5a.5.5 0 0 0 .5.5H15"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-m": [
        (_Path, {"d": "M8 16.001v-7.5a.5.5 0 0 1 .9-.3l2.7 3.599a.5.5 0 0 0 .8 0l2.7-3.6a.5.5 0 0 1 .9.3v7.501"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-n": [
        (_Path, {"d": "M9 16V8.576a.496.496 0 0 1 .937-.243l4.126 7.43A.496.496 0 0 0 15 15.52V8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-o": [
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-p": [
        (_Path, {"d": "M9 12h4a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V16"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-p-off": [
        (_Path, {"d": "M12 12h1a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V9"}),
        (_Path, {"d": "M15.652 21.31A10 10 0 0 1 2.691 8.348"}),
        (_Path, {"d": "M22 22 2 2"}),
        (_Path, {"d": "M4.929 4.929a10 10 0 0 1 16.729 4.483 10 10 0 0 1-2.588 9.658"}),
        (_Path, {"d": "M9 14.657V16"}),
    ],
    "circle-letter-q": [
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Path, {"d": "m16 16-2.5-2.5"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-r": [
        (_Path, {"d": "m11 12 4 4"}),
        (_Path, {"d": "M9 12h4a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V16"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-s": [
        (_Path, {"d": "M14.5 8H11a2 2 0 1 0 0 4h2a2 2 0 1 1 0 4H9"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-t": [
        (_Path, {"d": "M12 16V8"}),
        (_Path, {"d": "M9 8h6"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-u": [
        (_Path, {"d": "M15 8v5a3 3 0 1 1-6 0V8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-v": [
        (_Path, {"d": "m9 8 2.525 7.66a.5.5 0 0 0 .95 0L15 8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-w": [
        (_Path, {"d": "m16 8-1.591 7.598a.497.497 0 0 1-.97.038l-.96-3.276a.5.5 0 0 0-.959 0l-.96 3.276a.496.496 0 0 1-.969-.038L8 8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-x": [
        (_Path, {"d": "m9 16 6-8"}),
        (_Path, {"d": "m9 8 6 8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-y": [
        (_Path, {"d": "m9 8 3 4 3-4"}),
        (_Path, {"d": "M12 12v4"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-letter-z": [
        (_Path, {"d": "M9 8h5.501a.5.5 0 0 1 .37.836L9.13 15.164A.5.5 0 0 0 9.5 16H15"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-list": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 12h4"}),
        (_Path, {"d": "M12 16h4"}),
        (_Path, {"d": "M12 8h4"}),
        (_Path, {"d": "M8 12h.01"}),
        (_Path, {"d": "M8 16h.01"}),
        (_Path, {"d": "M8 8h.01"}),
    ],
    "circle-minus": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "circle-off": [
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8.35 2.69A10 10 0 0 1 21.3 15.65"}),
        (_Path, {"d": "M19.08 19.08A10 10 0 1 1 4.92 4.92"}),
    ],
    "circle-parking": [
        (_Path, {"d": "M9 12h4a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V16"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-parking-off": [
        (_Path, {"d": "M12 12h1a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V9"}),
        (_Path, {"d": "M15.652 21.31A10 10 0 0 1 2.691 8.348"}),
        (_Path, {"d": "M22 22 2 2"}),
        (_Path, {"d": "M4.929 4.929a10 10 0 0 1 16.729 4.483 10 10 0 0 1-2.588 9.658"}),
        (_Path, {"d": "M9 14.657V16"}),
    ],
    "circle-pause": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 10, "x2": 10, "y1": 15, "y2": 9}),
        (_Line, {"x1": 14, "x2": 14, "y1": 15, "y2": 9}),
    ],
    "circle-percent": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "M9 9h.01"}),
        (_Path, {"d": "M15 15h.01"}),
    ],
    "circle-person-arms-spread": [
        (_Path, {"d": "m15 17-3-3"}),
        (_Path, {"d": "M8 10s2 1 4 1 4-1 4-1"}),
        (_Path, {"d": "m9 17 3-3v-3"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Circle, {"cx": 12, "cy": 7, "r": 0.5, "fill": "currentColor"}),
    ],
    "circle-pile": [
        (_Circle, {"cx": 12, "cy": 19, "r": 2}),
        (_Circle, {"cx": 12, "cy": 5, "r": 2}),
        (_Circle, {"cx": 16, "cy": 12, "r": 2}),
        (_Circle, {"cx": 20, "cy": 19, "r": 2}),
        (_Circle, {"cx": 4, "cy": 19, "r": 2}),
        (_Circle, {"cx": 8, "cy": 12, "r": 2}),
    ],
    "circle-play": [
        (_Path, {"d": "M9 9.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997A1 1 0 0 1 9 14.996z"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-plus": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "M12 8v8"}),
    ],
    "circle-pound-sterling": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M10 16V9.5a1 1 0 0 1 5 0"}),
        (_Path, {"d": "M8 12h4"}),
        (_Path, {"d": "M8 16h7"}),
    ],
    "circle-power": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M7.998 9.003a5 5 0 1 0 8-.005"}),
    ],
    "circle-question-mark": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "circle-slash": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 9, "x2": 15, "y1": 15, "y2": 9}),
    ],
    "circle-slash-2": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M22 2 2 22"}),
    ],
    "circle-slashed": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M22 2 2 22"}),
    ],
    "circle-small": [
        (_Circle, {"cx": 12, "cy": 12, "r": 6}),
    ],
    "circle-speed-lines": [
        (_Path, {"d": "M6 12H2"}),
        (_Path, {"d": "M7.338 17H4"}),
        (_Path, {"d": "M7.338 7H3.5"}),
        (_Circle, {"cx": 16, "cy": 12, "r": 6}),
    ],
    "circle-stack": [
        (_Path, {"d": "M20.25 6.375c0 2.278-3.694 4.125-8.25 4.125S3.75 8.653 3.75 6.375m16.5 0c0-2.278-3.694-4.125-8.25-4.125S3.75 4.097 3.75 6.375m16.5 0v11.25c0 2.278-3.694 4.125-8.25 4.125s-8.25-1.847-8.25-4.125V6.375m16.5 0v3.75m-16.5-3.75v3.75m16.5 0v3.75C20.25 16.153 16.556 18 12 18s-8.25-1.847-8.25-4.125v-3.75m16.5 0c0 2.278-3.694 4.125-8.25 4.125s-8.25-1.847-8.25-4.125"}),
    ],
    "circle-star": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M11.051 7.616a1 1 0 0 1 1.909.024l.737 1.452a1 1 0 0 0 .737.535l1.634.256a1 1 0 0 1 .588 1.806l-1.172 1.168a1 1 0 0 0-.282.866l.259 1.613a1 1 0 0 1-1.541 1.134l-1.465-.75a1 1 0 0 0-.912 0l-1.465.75a1 1 0 0 1-1.539-1.133l.258-1.613a1 1 0 0 0-.282-.867l-1.156-1.152a1 1 0 0 1 .572-1.822l1.633-.256a1 1 0 0 0 .737-.535z"}),
    ],
    "circle-stop": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
    ],
    "circle-user": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "M7 20.662V19a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v1.662"}),
    ],
    "circle-user-round": [
        (_Path, {"d": "M17.925 20.056a6 6 0 0 0-11.851.001"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 4}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "circle-x": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "circuit-board": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M11 9h4a2 2 0 0 0 2-2V3"}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
        (_Path, {"d": "M7 21v-4a2 2 0 0 1 2-2h4"}),
        (_Circle, {"cx": 15, "cy": 15, "r": 2}),
    ],
    "citrus": [
        (_Path, {"d": "M21.66 17.67a1.08 1.08 0 0 1-.04 1.6A12 12 0 0 1 4.73 2.38a1.1 1.1 0 0 1 1.61-.04z"}),
        (_Path, {"d": "M19.65 15.66A8 8 0 0 1 8.35 4.34"}),
        (_Path, {"d": "m14 10-5.5 5.5"}),
        (_Path, {"d": "M14 17.85V10H6.15"}),
    ],
    "clapperboard": [
        (_Path, {"d": "m12.296 3.464 3.02 3.956"}),
        (_Path, {"d": "M20.2 6 3 11l-.9-2.4c-.3-1.1.3-2.2 1.3-2.5l13.5-4c1.1-.3 2.2.3 2.5 1.3z"}),
        (_Path, {"d": "M3 11h18v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"}),
        (_Path, {"d": "m6.18 5.276 3.1 3.899"}),
    ],
    "clef-alto": [
        (_Path, {"d": "M10 4v16"}),
        (_Path, {"d": "M14 4.764a3 3 0 1 1-.152 4.327A4 4 0 0 1 10 12a4 4 0 0 1 3.848 2.909A3 3 0 1 1 14 19.236"}),
        (_Path, {"d": "M6 4v16"}),
    ],
    "clef-bass": [
        (_Path, {"d": "M19 11h.01"}),
        (_Path, {"d": "M19 6h.01"}),
        (_Path, {"d": "M5 8c0-4 4-4 4-4 6 0 6 6 6 6 0 7-10 11-10 11"}),
        (_Circle, {"cx": 7, "cy": 8, "r": 2}),
    ],
    "clef-treble": [
        (_Path, {"d": "M10.586 21.414a2 2 0 0 0 3.378-1.791L11.036 4.377a2 2 0 1 1 3.378 1.037C12.414 7.414 7 8 7 13a5 5 0 0 0 5 5 5 4 0 0 0 5-4 3 3 0 0 0-3-3 3 2 0 0 0-3 2"}),
    ],
    "clipboard": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1, "ry": 1}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
    ],
    "clipboard-check": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1, "ry": 1}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "m9 14 2 2 4-4"}),
    ],
    "clipboard-clock": [
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v2.512"}),
        (_Path, {"d": "M17 15.5v1.7l1 .625"}),
        (_Path, {"d": "M8 4H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3.516"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 5}),
        (_Rect, {"x": 8, "y": 2, "width": 8, "height": 4, "rx": 1}),
    ],
    "clipboard-copy": [
        (_Path, {"d": "m15 11-3 3 3 3"}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v4"}),
        (_Path, {"d": "M20 14h-8"}),
        (_Path, {"d": "M8 4H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"}),
        (_Rect, {"x": 8, "y": 2, "width": 8, "height": 4, "rx": 1}),
    ],
    "clipboard-document": [
        (_Path, {"d": "M8.25 7.5V6.108c0-1.135.845-2.098 1.976-2.192.373-.03.748-.057 1.123-.08M15.75 18H18a2.25 2.25 0 0 0 2.25-2.25V6.108c0-1.135-.845-2.098-1.976-2.192a48.424 48.424 0 0 0-1.123-.08M15.75 18.75v-1.875a3.375 3.375 0 0 0-3.375-3.375h-1.5a1.125 1.125 0 0 1-1.125-1.125v-1.5A3.375 3.375 0 0 0 6.375 7.5H5.25m11.9-3.664A2.251 2.251 0 0 0 15 2.25h-1.5a2.251 2.251 0 0 0-2.15 1.586m5.8 0c.065.21.1.433.1.664v.75h-6V4.5c0-.231.035-.454.1-.664M6.75 7.5H4.875c-.621 0-1.125.504-1.125 1.125v12c0 .621.504 1.125 1.125 1.125h9.75c.621 0 1.125-.504 1.125-1.125V16.5a9 9 0 0 0-9-9Z"}),
    ],
    "clipboard-document-check": [
        (_Path, {"d": "M11.35 3.836c-.065.21-.1.433-.1.664 0 .414.336.75.75.75h4.5a.75.75 0 0 0 .75-.75 2.25 2.25 0 0 0-.1-.664m-5.8 0A2.251 2.251 0 0 1 13.5 2.25H15c1.012 0 1.867.668 2.15 1.586m-5.8 0c-.376.023-.75.05-1.124.08C9.095 4.01 8.25 4.973 8.25 6.108V8.25m8.9-4.414c.376.023.75.05 1.124.08 1.131.094 1.976 1.057 1.976 2.192V16.5A2.25 2.25 0 0 1 18 18.75h-2.25m-7.5-10.5H4.875c-.621 0-1.125.504-1.125 1.125v11.25c0 .621.504 1.125 1.125 1.125h9.75c.621 0 1.125-.504 1.125-1.125V18.75m-7.5-10.5h6.375c.621 0 1.125.504 1.125 1.125v9.375m-8.25-3 1.5 1.5 3-3.75"}),
    ],
    "clipboard-document-list": [
        (_Path, {"d": "M9 12h3.75M9 15h3.75M9 18h3.75m3 .75H18a2.25 2.25 0 0 0 2.25-2.25V6.108c0-1.135-.845-2.098-1.976-2.192a48.424 48.424 0 0 0-1.123-.08m-5.801 0c-.065.21-.1.433-.1.664 0 .414.336.75.75.75h4.5a.75.75 0 0 0 .75-.75 2.25 2.25 0 0 0-.1-.664m-5.8 0A2.251 2.251 0 0 1 13.5 2.25H15c1.012 0 1.867.668 2.15 1.586m-5.8 0c-.376.023-.75.05-1.124.08C9.095 4.01 8.25 4.973 8.25 6.108V8.25m0 0H4.875c-.621 0-1.125.504-1.125 1.125v11.25c0 .621.504 1.125 1.125 1.125h9.75c.621 0 1.125-.504 1.125-1.125V9.375c0-.621-.504-1.125-1.125-1.125H8.25ZM6.75 12h.008v.008H6.75V12Zm0 3h.008v.008H6.75V15Zm0 3h.008v.008H6.75V18Z"}),
    ],
    "clipboard-edit": [
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21.34 15.664a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
        (_Path, {"d": "M8 22H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
        (_Rect, {"x": 8, "y": 2, "width": 8, "height": 4, "rx": 1}),
    ],
    "clipboard-list": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1, "ry": 1}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M12 11h4"}),
        (_Path, {"d": "M12 16h4"}),
        (_Path, {"d": "M8 11h.01"}),
        (_Path, {"d": "M8 16h.01"}),
    ],
    "clipboard-minus": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1, "ry": 1}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M9 14h6"}),
    ],
    "clipboard-paste": [
        (_Path, {"d": "M12 14h8"}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v2.37"}),
        (_Path, {"d": "m17 17 3-3-3-3"}),
        (_Path, {"d": "M8 4H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-.37"}),
        (_Rect, {"x": 8, "y": 2, "width": 8, "height": 4, "rx": 1}),
    ],
    "clipboard-pen": [
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21.34 15.664a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
        (_Path, {"d": "M8 22H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
        (_Rect, {"x": 8, "y": 2, "width": 8, "height": 4, "rx": 1}),
    ],
    "clipboard-pen-line": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1}),
        (_Path, {"d": "M8 4H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-.5"}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 1.73 1"}),
        (_Path, {"d": "M8 18h1"}),
        (_Path, {"d": "M21.378 12.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
    ],
    "clipboard-plus": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1, "ry": 1}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M9 14h6"}),
        (_Path, {"d": "M12 17v-6"}),
    ],
    "clipboard-signature": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1}),
        (_Path, {"d": "M8 4H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-.5"}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 1.73 1"}),
        (_Path, {"d": "M8 18h1"}),
        (_Path, {"d": "M21.378 12.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
    ],
    "clipboard-type": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1, "ry": 1}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M9 12v-1h6v1"}),
        (_Path, {"d": "M11 17h2"}),
        (_Path, {"d": "M12 11v6"}),
    ],
    "clipboard-x": [
        (_Rect, {"width": 8, "height": 4, "x": 8, "y": 2, "rx": 1, "ry": 1}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "m14.5 11.5-5 5"}),
        (_Path, {"d": "m9.5 11.5 5 5"}),
    ],
    "clock": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l4 2"}),
    ],
    "clock-1": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l2-4"}),
    ],
    "clock-10": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l-4-2"}),
    ],
    "clock-11": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l-2-4"}),
    ],
    "clock-12": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6"}),
    ],
    "clock-2": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l4-2"}),
    ],
    "clock-3": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6h4"}),
    ],
    "clock-4": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l4 2"}),
    ],
    "clock-5": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l2 4"}),
    ],
    "clock-6": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v10"}),
    ],
    "clock-7": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l-2 4"}),
    ],
    "clock-8": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6l-4 2"}),
    ],
    "clock-9": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 6v6H8"}),
    ],
    "clock-alert": [
        (_Path, {"d": "M12 6v6l4 2"}),
        (_Path, {"d": "M20 12v5"}),
        (_Path, {"d": "M20 21h.01"}),
        (_Path, {"d": "M21.25 8.2A10 10 0 1 0 16 21.16"}),
    ],
    "clock-arrow-down": [
        (_Path, {"d": "M12 6v6l2.422 1.211"}),
        (_Path, {"d": "m18 21-3-3"}),
        (_Path, {"d": "m21 18-3 3v-6"}),
        (_Path, {"d": "M21.83 13.849a10 10 0 1 0-8.565 8.073"}),
    ],
    "clock-arrow-left": [
        (_Path, {"d": "M12 6v6l2.229 1.114"}),
        (_Path, {"d": "M13.265 21.92a10 10 0 1 1 8.565-8.073"}),
        (_Path, {"d": "M15 18h6"}),
        (_Path, {"d": "m18 15-3 3 3 3"}),
    ],
    "clock-arrow-right": [
        (_Path, {"d": "M12 6v6l2.422 1.211"}),
        (_Path, {"d": "M13.85 21.83a10 10 0 1 1 8.07-8.566"}),
        (_Path, {"d": "m18 15 3 3-3 3"}),
        (_Path, {"d": "M21 18h-6"}),
    ],
    "clock-arrow-up": [
        (_Path, {"d": "M12 6v6l2.229 1.114"}),
        (_Path, {"d": "M18 15v6"}),
        (_Path, {"d": "m21 18-3-3-3 3"}),
        (_Path, {"d": "M21.92 13.265a10 10 0 1 0-8.073 8.565"}),
    ],
    "clock-check": [
        (_Path, {"d": "M21.95 13a10 10 0 1 0-8.685 8.92"}),
        (_Path, {"d": "M12 6v6l4 2"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
    ],
    "clock-exclamation-point": [
        (_Path, {"d": "M12 6v6l4 2"}),
        (_Path, {"d": "M20 12v5"}),
        (_Path, {"d": "M20 21h.01"}),
        (_Path, {"d": "M21.25 8.2A10 10 0 1 0 16 21.16"}),
    ],
    "clock-fading": [
        (_Path, {"d": "M12 2a10 10 0 0 1 7.38 16.75"}),
        (_Path, {"d": "M12 6v6l4 2"}),
        (_Path, {"d": "M2.5 8.875a10 10 0 0 0-.5 3"}),
        (_Path, {"d": "M2.83 16a10 10 0 0 0 2.43 3.4"}),
        (_Path, {"d": "M4.636 5.235a10 10 0 0 1 .891-.857"}),
        (_Path, {"d": "M8.644 21.42a10 10 0 0 0 7.631-.38"}),
    ],
    "clock-plus": [
        (_Path, {"d": "M12 6v6l3.644 1.822"}),
        (_Path, {"d": "M16 19h6"}),
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M21.92 13.267a10 10 0 1 0-8.653 8.653"}),
    ],
    "closed-caption": [
        (_Path, {"d": "M10 9.17a3 3 0 1 0 0 5.66"}),
        (_Path, {"d": "M17 9.17a3 3 0 1 0 0 5.66"}),
        (_Rect, {"x": 2, "y": 5, "width": 20, "height": 14, "rx": 2}),
    ],
    "cloud": [
        (_Path, {"d": "M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9"}),
    ],
    "cloud-alert": [
        (_Path, {"d": "M12 12v4"}),
        (_Path, {"d": "M12 20h.01"}),
        (_Path, {"d": "M8.128 16.949A7 7 0 1 1 15.71 8h1.79a1 1 0 0 1 0 9h-1.642"}),
    ],
    "cloud-arrow-down": [
        (_Path, {"d": "M12 9.75v6.75m0 0-3-3m3 3 3-3m-8.25 6a4.5 4.5 0 0 1-1.41-8.775 5.25 5.25 0 0 1 10.233-2.33 3 3 0 0 1 3.758 3.848A3.752 3.752 0 0 1 18 19.5H6.75Z"}),
    ],
    "cloud-arrow-up": [
        (_Path, {"d": "M12 16.5V9.75m0 0 3 3m-3-3-3 3M6.75 19.5a4.5 4.5 0 0 1-1.41-8.775 5.25 5.25 0 0 1 10.233-2.33 3 3 0 0 1 3.758 3.848A3.752 3.752 0 0 1 18 19.5H6.75Z"}),
    ],
    "cloud-backup": [
        (_Path, {"d": "M21 15.251A4.5 4.5 0 0 0 17.5 8h-1.79A7 7 0 1 0 3 13.607"}),
        (_Path, {"d": "M7 11v4h4"}),
        (_Path, {"d": "M8 19a5 5 0 0 0 9-3 4.5 4.5 0 0 0-4.5-4.5 4.82 4.82 0 0 0-3.41 1.41L7 15"}),
    ],
    "cloud-check": [
        (_Path, {"d": "m17 15-5.5 5.5L9 18"}),
        (_Path, {"d": "M5.516 16.07A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 3.501 7.327"}),
    ],
    "cloud-cog": [
        (_Path, {"d": "m10.852 19.772-.383.924"}),
        (_Path, {"d": "m13.148 14.228.383-.923"}),
        (_Path, {"d": "M13.148 19.772a3 3 0 1 0-2.296-5.544l-.383-.923"}),
        (_Path, {"d": "m13.53 20.696-.382-.924a3 3 0 1 1-2.296-5.544"}),
        (_Path, {"d": "m14.772 15.852.923-.383"}),
        (_Path, {"d": "m14.772 18.148.923.383"}),
        (_Path, {"d": "M4.2 15.1a7 7 0 1 1 9.93-9.858A7 7 0 0 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.2"}),
        (_Path, {"d": "m9.228 15.852-.923-.383"}),
        (_Path, {"d": "m9.228 18.148-.923.383"}),
    ],
    "cloud-download": [
        (_Path, {"d": "M12 21v-8"}),
        (_Path, {"d": "M5 16.748A7 7 0 1 1 15.71 9h1.79a4.5 4.5 0 0 1 1.5 8.742"}),
        (_Path, {"d": "m9 18 3 3 3-3"}),
    ],
    "cloud-drizzle": [
        (_Path, {"d": "M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"}),
        (_Path, {"d": "M8 19v1"}),
        (_Path, {"d": "M8 14v1"}),
        (_Path, {"d": "M16 19v1"}),
        (_Path, {"d": "M16 14v1"}),
        (_Path, {"d": "M12 21v1"}),
        (_Path, {"d": "M12 16v1"}),
    ],
    "cloud-exclamation-point": [
        (_Path, {"d": "M12 12v4"}),
        (_Path, {"d": "M12 20h.01"}),
        (_Path, {"d": "M8.128 16.949A7 7 0 1 1 15.71 8h1.79a1 1 0 0 1 0 9h-1.642"}),
    ],
    "cloud-fog": [
        (_Path, {"d": "M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"}),
        (_Path, {"d": "M16 17H7"}),
        (_Path, {"d": "M17 21H9"}),
    ],
    "cloud-hail": [
        (_Path, {"d": "M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"}),
        (_Path, {"d": "M16 14v2"}),
        (_Path, {"d": "M8 14v2"}),
        (_Path, {"d": "M16 20h.01"}),
        (_Path, {"d": "M8 20h.01"}),
        (_Path, {"d": "M12 16v2"}),
        (_Path, {"d": "M12 22h.01"}),
    ],
    "cloud-lightning": [
        (_Path, {"d": "M6 16.326A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 .5 8.973"}),
        (_Path, {"d": "m13 12-3 5h4l-3 5"}),
    ],
    "cloud-moon": [
        (_Path, {"d": "M13 16a3 3 0 0 1 0 6H7a5 5 0 1 1 4.9-6z"}),
        (_Path, {"d": "M18.376 14.512a6 6 0 0 0 3.461-4.127c.148-.625-.659-.97-1.248-.714a4 4 0 0 1-5.259-5.26c.255-.589-.09-1.395-.716-1.248a6 6 0 0 0-4.594 5.36"}),
    ],
    "cloud-moon-rain": [
        (_Path, {"d": "M11 20v2"}),
        (_Path, {"d": "M18.376 14.512a6 6 0 0 0 3.461-4.127c.148-.625-.659-.97-1.248-.714a4 4 0 0 1-5.259-5.26c.255-.589-.09-1.395-.716-1.248a6 6 0 0 0-4.594 5.36"}),
        (_Path, {"d": "M3 20a5 5 0 1 1 8.9-4H13a3 3 0 0 1 2 5.24"}),
        (_Path, {"d": "M7 19v2"}),
    ],
    "cloud-off": [
        (_Path, {"d": "M10.94 5.274A7 7 0 0 1 15.71 10h1.79a4.5 4.5 0 0 1 4.222 6.057"}),
        (_Path, {"d": "M18.796 18.81A4.5 4.5 0 0 1 17.5 19H9A7 7 0 0 1 5.79 5.78"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "cloud-rain": [
        (_Path, {"d": "M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"}),
        (_Path, {"d": "M16 14v6"}),
        (_Path, {"d": "M8 14v6"}),
        (_Path, {"d": "M12 16v6"}),
    ],
    "cloud-rain-wind": [
        (_Path, {"d": "M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"}),
        (_Path, {"d": "m9.2 22 3-7"}),
        (_Path, {"d": "m9 13-3 7"}),
        (_Path, {"d": "m17 13-3 7"}),
    ],
    "cloud-snow": [
        (_Path, {"d": "M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"}),
        (_Path, {"d": "M8 15h.01"}),
        (_Path, {"d": "M8 19h.01"}),
        (_Path, {"d": "M12 17h.01"}),
        (_Path, {"d": "M12 21h.01"}),
        (_Path, {"d": "M16 15h.01"}),
        (_Path, {"d": "M16 19h.01"}),
    ],
    "cloud-sun": [
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "m4.93 4.93 1.41 1.41"}),
        (_Path, {"d": "M20 12h2"}),
        (_Path, {"d": "m19.07 4.93-1.41 1.41"}),
        (_Path, {"d": "M15.947 12.65a4 4 0 0 0-5.925-4.128"}),
        (_Path, {"d": "M13 22H7a5 5 0 1 1 4.9-6H13a3 3 0 0 1 0 6"}),
    ],
    "cloud-sun-rain": [
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "m4.93 4.93 1.41 1.41"}),
        (_Path, {"d": "M20 12h2"}),
        (_Path, {"d": "m19.07 4.93-1.41 1.41"}),
        (_Path, {"d": "M15.947 12.65a4 4 0 0 0-5.925-4.128"}),
        (_Path, {"d": "M3 20a5 5 0 1 1 8.9-4H13a3 3 0 0 1 2 5.24"}),
        (_Path, {"d": "M11 20v2"}),
        (_Path, {"d": "M7 19v2"}),
    ],
    "cloud-sync": [
        (_Path, {"d": "m17 18-1.535 1.605a5 5 0 0 1-8-1.5"}),
        (_Path, {"d": "M17 22v-4h-4"}),
        (_Path, {"d": "M20.996 15.251A4.5 4.5 0 0 0 17.495 8h-1.79a7 7 0 1 0-12.709 5.607"}),
        (_Path, {"d": "M7 10v4h4"}),
        (_Path, {"d": "m7 14 1.535-1.605a5 5 0 0 1 8 1.5"}),
    ],
    "cloud-upload": [
        (_Path, {"d": "M12 13v8"}),
        (_Path, {"d": "M5 16.75A7 7 0 1 1 15.71 9h1.79a4.5 4.5 0 0 1 1.5 8.742"}),
        (_Path, {"d": "m9 16 3-3 3 3"}),
    ],
    "cloudy": [
        (_Path, {"d": "M17.5 12a1 1 0 1 1 0 9H9.006a7 7 0 1 1 6.702-9z"}),
        (_Path, {"d": "M21.832 9A3 3 0 0 0 19 7h-2.207a5.5 5.5 0 0 0-10.72.61"}),
    ],
    "clover": [
        (_Path, {"d": "M16.17 7.83 2 22"}),
        (_Path, {"d": "M4.02 12a2.827 2.827 0 1 1 3.81-4.17A2.827 2.827 0 1 1 12 4.02a2.827 2.827 0 1 1 4.17 3.81A2.827 2.827 0 1 1 19.98 12a2.827 2.827 0 1 1-3.81 4.17A2.827 2.827 0 1 1 12 19.98a2.827 2.827 0 1 1-4.17-3.81A1 1 0 1 1 4 12"}),
        (_Path, {"d": "m7.83 7.83 8.34 8.34"}),
    ],
    "club": [
        (_Path, {"d": "M17.28 9.05a5.5 5.5 0 1 0-10.56 0A5.5 5.5 0 1 0 12 17.66a5.5 5.5 0 1 0 5.28-8.6Z"}),
        (_Path, {"d": "M12 17.66V22"}),
    ],
    "code": [
        (_Path, {"d": "m16 18 6-6-6-6"}),
        (_Path, {"d": "m8 6-6 6 6 6"}),
    ],
    "code-2": [
        (_Path, {"d": "m18 16 4-4-4-4"}),
        (_Path, {"d": "m6 8-4 4 4 4"}),
        (_Path, {"d": "m14.5 4-5 16"}),
    ],
    "code-bracket": [
        (_Path, {"d": "M17.25 6.75 22.5 12l-5.25 5.25m-10.5 0L1.5 12l5.25-5.25m7.5-3-4.5 16.5"}),
    ],
    "code-bracket-square": [
        (_Path, {"d": "M14.25 9.75 16.5 12l-2.25 2.25m-4.5 0L7.5 12l2.25-2.25M6 20.25h12A2.25 2.25 0 0 0 20.25 18V6A2.25 2.25 0 0 0 18 3.75H6A2.25 2.25 0 0 0 3.75 6v12A2.25 2.25 0 0 0 6 20.25Z"}),
    ],
    "code-square": [
        (_Path, {"d": "m10 9-3 3 3 3"}),
        (_Path, {"d": "m14 15 3-3-3-3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "code-xml": [
        (_Path, {"d": "m18 16 4-4-4-4"}),
        (_Path, {"d": "m6 8-4 4 4 4"}),
        (_Path, {"d": "m14.5 4-5 16"}),
    ],
    "coffee": [
        (_Path, {"d": "M10 2v2"}),
        (_Path, {"d": "M14 2v2"}),
        (_Path, {"d": "M16 8a1 1 0 0 1 1 1v8a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V9a1 1 0 0 1 1-1h14a4 4 0 1 1 0 8h-1"}),
        (_Path, {"d": "M6 2v2"}),
    ],
    "cog": [
        (_Path, {"d": "M11 10.27 7 3.34"}),
        (_Path, {"d": "m11 13.73-4 6.93"}),
        (_Path, {"d": "M12 22v-2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M14 12h8"}),
        (_Path, {"d": "m17 20.66-1-1.73"}),
        (_Path, {"d": "m17 3.34-1 1.73"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "m20.66 17-1.73-1"}),
        (_Path, {"d": "m20.66 7-1.73 1"}),
        (_Path, {"d": "m3.34 17 1.73-1"}),
        (_Path, {"d": "m3.34 7 1.73 1"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
        (_Circle, {"cx": 12, "cy": 12, "r": 8}),
    ],
    "cog-6-tooth": [
        (_Path, {"d": "M9.594 3.94c.09-.542.56-.94 1.11-.94h2.593c.55 0 1.02.398 1.11.94l.213 1.281c.063.374.313.686.645.87.074.04.147.083.22.127.325.196.72.257 1.075.124l1.217-.456a1.125 1.125 0 0 1 1.37.49l1.296 2.247a1.125 1.125 0 0 1-.26 1.431l-1.003.827c-.293.241-.438.613-.43.992a7.723 7.723 0 0 1 0 .255c-.008.378.137.75.43.991l1.004.827c.424.35.534.955.26 1.43l-1.298 2.247a1.125 1.125 0 0 1-1.369.491l-1.217-.456c-.355-.133-.75-.072-1.076.124a6.47 6.47 0 0 1-.22.128c-.331.183-.581.495-.644.869l-.213 1.281c-.09.543-.56.94-1.11.94h-2.594c-.55 0-1.019-.398-1.11-.94l-.213-1.281c-.062-.374-.312-.686-.644-.87a6.52 6.52 0 0 1-.22-.127c-.325-.196-.72-.257-1.076-.124l-1.217.456a1.125 1.125 0 0 1-1.369-.49l-1.297-2.247a1.125 1.125 0 0 1 .26-1.431l1.004-.827c.292-.24.437-.613.43-.991a6.932 6.932 0 0 1 0-.255c.007-.38-.138-.751-.43-.992l-1.004-.827a1.125 1.125 0 0 1-.26-1.43l1.297-2.247a1.125 1.125 0 0 1 1.37-.491l1.216.456c.356.133.751.072 1.076-.124.072-.044.146-.086.22-.128.332-.183.582-.495.644-.869l.214-1.28Z"}),
        (_Path, {"d": "M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"}),
    ],
    "cog-8-tooth": [
        (_Path, {"d": "M10.343 3.94c.09-.542.56-.94 1.11-.94h1.093c.55 0 1.02.398 1.11.94l.149.894c.07.424.384.764.78.93.398.164.855.142 1.205-.108l.737-.527a1.125 1.125 0 0 1 1.45.12l.773.774c.39.389.44 1.002.12 1.45l-.527.737c-.25.35-.272.806-.107 1.204.165.397.505.71.93.78l.893.15c.543.09.94.559.94 1.109v1.094c0 .55-.397 1.02-.94 1.11l-.894.149c-.424.07-.764.383-.929.78-.165.398-.143.854.107 1.204l.527.738c.32.447.269 1.06-.12 1.45l-.774.773a1.125 1.125 0 0 1-1.449.12l-.738-.527c-.35-.25-.806-.272-1.203-.107-.398.165-.71.505-.781.929l-.149.894c-.09.542-.56.94-1.11.94h-1.094c-.55 0-1.019-.398-1.11-.94l-.148-.894c-.071-.424-.384-.764-.781-.93-.398-.164-.854-.142-1.204.108l-.738.527c-.447.32-1.06.269-1.45-.12l-.773-.774a1.125 1.125 0 0 1-.12-1.45l.527-.737c.25-.35.272-.806.108-1.204-.165-.397-.506-.71-.93-.78l-.894-.15c-.542-.09-.94-.56-.94-1.109v-1.094c0-.55.398-1.02.94-1.11l.894-.149c.424-.07.765-.383.93-.78.165-.398.143-.854-.108-1.204l-.526-.738a1.125 1.125 0 0 1 .12-1.45l.773-.773a1.125 1.125 0 0 1 1.45-.12l.737.527c.35.25.807.272 1.204.107.397-.165.71-.505.78-.929l.15-.894Z"}),
        (_Path, {"d": "M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"}),
    ],
    "coins": [
        (_Path, {"d": "M13.744 17.736a6 6 0 1 1-7.48-7.48"}),
        (_Path, {"d": "M15 6h1v4"}),
        (_Path, {"d": "m6.134 14.768.866-.5 2 3.464"}),
        (_Circle, {"cx": 16, "cy": 8, "r": 6}),
    ],
    "columns": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 3v18"}),
    ],
    "columns-2": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 3v18"}),
    ],
    "columns-2-plus-left": [
        (_Path, {"d": "M12 3v18"}),
        (_Path, {"d": "M3 5.536V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-.535"}),
        (_Path, {"d": "M5 15V9"}),
        (_Path, {"d": "M8 12H2"}),
    ],
    "columns-2-plus-right": [
        (_Path, {"d": "M12 3v18"}),
        (_Path, {"d": "M16 12h6"}),
        (_Path, {"d": "M19 15V9"}),
        (_Path, {"d": "M21 5.536V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-.535"}),
    ],
    "columns-3": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "columns-3-cog": [
        (_Path, {"d": "M10.6 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.6"}),
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "M15 3v7.6"}),
        (_Path, {"d": "m15.229 16.852-.924-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "m20.773 16.852.922-.383"}),
        (_Path, {"d": "m20.773 19.148.922.383"}),
        (_Path, {"d": "M9 3v18"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "columns-4": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7.5 3v18"}),
        (_Path, {"d": "M12 3v18"}),
        (_Path, {"d": "M16.5 3v18"}),
    ],
    "columns-settings": [
        (_Path, {"d": "M10.6 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.6"}),
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "M15 3v7.6"}),
        (_Path, {"d": "m15.229 16.852-.924-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "m20.773 16.852.922-.383"}),
        (_Path, {"d": "m20.773 19.148.922.383"}),
        (_Path, {"d": "M9 3v18"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "combine": [
        (_Path, {"d": "M14 3a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1"}),
        (_Path, {"d": "M19 3a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1"}),
        (_Path, {"d": "m7 15 3 3"}),
        (_Path, {"d": "m7 21 3-3H5a2 2 0 0 1-2-2v-2"}),
        (_Rect, {"x": 14, "y": 14, "width": 7, "height": 7, "rx": 1}),
        (_Rect, {"x": 3, "y": 3, "width": 7, "height": 7, "rx": 1}),
    ],
    "command": [
        (_Path, {"d": "M15 6v12a3 3 0 1 0 3-3H6a3 3 0 1 0 3 3V6a3 3 0 1 0-3 3h12a3 3 0 1 0-3-3"}),
    ],
    "command-line": [
        (_Path, {"d": "m6.75 7.5 3 2.25-3 2.25m4.5 0h3m-9 8.25h13.5A2.25 2.25 0 0 0 21 18V6a2.25 2.25 0 0 0-2.25-2.25H5.25A2.25 2.25 0 0 0 3 6v12a2.25 2.25 0 0 0 2.25 2.25Z"}),
    ],
    "compass": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m16.24 7.76-1.804 5.411a2 2 0 0 1-1.265 1.265L7.76 16.24l1.804-5.411a2 2 0 0 1 1.265-1.265z"}),
    ],
    "component": [
        (_Path, {"d": "M15.536 11.293a1 1 0 0 0 0 1.414l2.376 2.377a1 1 0 0 0 1.414 0l2.377-2.377a1 1 0 0 0 0-1.414l-2.377-2.377a1 1 0 0 0-1.414 0z"}),
        (_Path, {"d": "M2.297 11.293a1 1 0 0 0 0 1.414l2.377 2.377a1 1 0 0 0 1.414 0l2.377-2.377a1 1 0 0 0 0-1.414L6.088 8.916a1 1 0 0 0-1.414 0z"}),
        (_Path, {"d": "M8.916 17.912a1 1 0 0 0 0 1.415l2.377 2.376a1 1 0 0 0 1.414 0l2.377-2.376a1 1 0 0 0 0-1.415l-2.377-2.376a1 1 0 0 0-1.414 0z"}),
        (_Path, {"d": "M8.916 4.674a1 1 0 0 0 0 1.414l2.377 2.376a1 1 0 0 0 1.414 0l2.377-2.376a1 1 0 0 0 0-1.414l-2.377-2.377a1 1 0 0 0-1.414 0z"}),
    ],
    "computer": [
        (_Path, {"d": "M12 18h6"}),
        (_Path, {"d": "M6 18h.01"}),
        (_Path, {"d": "M8 6h1"}),
        (_Rect, {"x": 2, "y": 14, "width": 20, "height": 8, "rx": 2}),
        (_Rect, {"x": 4, "y": 2, "width": 16, "height": 12, "rx": 2}),
    ],
    "computer-desktop": [
        (_Path, {"d": "M9 17.25v1.007a3 3 0 0 1-.879 2.122L7.5 21h9l-.621-.621A3 3 0 0 1 15 18.257V17.25m6-12V15a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 15V5.25m18 0A2.25 2.25 0 0 0 18.75 3H5.25A2.25 2.25 0 0 0 3 5.25m18 0V12a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 12V5.25"}),
    ],
    "concierge-bell": [
        (_Path, {"d": "M3 20a1 1 0 0 1-1-1v-1a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1Z"}),
        (_Path, {"d": "M20 16a8 8 0 1 0-16 0"}),
        (_Path, {"d": "M12 4v4"}),
        (_Path, {"d": "M10 4h4"}),
    ],
    "cone": [
        (_Path, {"d": "m20.9 18.55-8-15.98a1 1 0 0 0-1.8 0l-8 15.98"}),
        (_Ellipse, {"cx": 12, "cy": 19, "rx": 9, "ry": 3}),
    ],
    "construction": [
        (_Rect, {"x": 2, "y": 6, "width": 20, "height": 8, "rx": 1}),
        (_Path, {"d": "M17 14v7"}),
        (_Path, {"d": "M7 14v7"}),
        (_Path, {"d": "M17 3v3"}),
        (_Path, {"d": "M7 3v3"}),
        (_Path, {"d": "M10 14 2.3 6.3"}),
        (_Path, {"d": "m14 6 7.7 7.7"}),
        (_Path, {"d": "m8 6 8 8"}),
    ],
    "contact": [
        (_Path, {"d": "M16 2v2"}),
        (_Path, {"d": "M7 21v-2a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M8 2v2"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "contact-2": [
        (_Path, {"d": "M16 2v2"}),
        (_Path, {"d": "M17.915 21a6 6 0 1 0-12 0"}),
        (_Path, {"d": "M8 2v2"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 4}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "contact-round": [
        (_Path, {"d": "M16 2v2"}),
        (_Path, {"d": "M17.915 21a6 6 0 1 0-12 0"}),
        (_Path, {"d": "M8 2v2"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 4}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "container": [
        (_Path, {"d": "M22 7.7c0-.6-.4-1.2-.8-1.5l-6.3-3.9a1.72 1.72 0 0 0-1.7 0l-10.3 6c-.5.2-.9.8-.9 1.4v6.6c0 .5.4 1.2.8 1.5l6.3 3.9a1.72 1.72 0 0 0 1.7 0l10.3-6c.5-.3.9-1 .9-1.5Z"}),
        (_Path, {"d": "M10 21.9V14L2.1 9.1"}),
        (_Path, {"d": "m10 14 11.9-6.9"}),
        (_Path, {"d": "M14 19.8v-8.1"}),
        (_Path, {"d": "M18 17.5V9.4"}),
    ],
    "contrast": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 18a6 6 0 0 0 0-12z"}),
    ],
    "cookie": [
        (_Path, {"d": "M11 17h.01"}),
        (_Path, {"d": "M11.496 2c.324-.016.558.292.529.615a4 4 0 0 0 4.235 4.368.713.713 0 0 1 .758.757 4 4 0 0 0 4.366 4.237c.323-.03.63.204.614.527a10 10 0 0 1-2.915 6.566A1 1 0 1 1 4.93 4.918 10 10 0 0 1 11.496 2"}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M16 16h.01"}),
        (_Path, {"d": "M16 3h.01"}),
        (_Path, {"d": "M21 4h.01"}),
        (_Path, {"d": "M21 8h.01"}),
        (_Path, {"d": "M7 14h.01"}),
        (_Path, {"d": "M9 8h.01"}),
    ],
    "cooking-pot": [
        (_Path, {"d": "M2 12h20"}),
        (_Path, {"d": "M20 12v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8"}),
        (_Path, {"d": "m4 8 16-4"}),
        (_Path, {"d": "m8.86 6.78-.45-1.81a2 2 0 0 1 1.45-2.43l1.94-.48a2 2 0 0 1 2.43 1.46l.45 1.8"}),
    ],
    "copy": [
        (_Rect, {"width": 14, "height": 14, "x": 8, "y": 8, "rx": 2, "ry": 2}),
        (_Path, {"d": "M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"}),
    ],
    "copy-check": [
        (_Path, {"d": "m12 15 2 2 4-4"}),
        (_Rect, {"width": 14, "height": 14, "x": 8, "y": 8, "rx": 2, "ry": 2}),
        (_Path, {"d": "M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"}),
    ],
    "copy-minus": [
        (_Line, {"x1": 12, "x2": 18, "y1": 15, "y2": 15}),
        (_Rect, {"width": 14, "height": 14, "x": 8, "y": 8, "rx": 2, "ry": 2}),
        (_Path, {"d": "M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"}),
    ],
    "copy-plus": [
        (_Line, {"x1": 15, "x2": 15, "y1": 12, "y2": 18}),
        (_Line, {"x1": 12, "x2": 18, "y1": 15, "y2": 15}),
        (_Rect, {"width": 14, "height": 14, "x": 8, "y": 8, "rx": 2, "ry": 2}),
        (_Path, {"d": "M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"}),
    ],
    "copy-slash": [
        (_Line, {"x1": 12, "x2": 18, "y1": 18, "y2": 12}),
        (_Rect, {"width": 14, "height": 14, "x": 8, "y": 8, "rx": 2, "ry": 2}),
        (_Path, {"d": "M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"}),
    ],
    "copy-x": [
        (_Path, {"d": "M4 16a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2"}),
        (_Rect, {"x": 8, "y": 8, "width": 14, "height": 14, "rx": 2}),
        (_Path, {"d": "m12.5 12.5 5 5"}),
        (_Path, {"d": "m12.5 17.5 5-5"}),
    ],
    "copyleft": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M9.17 14.83a4 4 0 1 0 0-5.66"}),
    ],
    "copyright": [
        (_Path, {"d": "M15 9.354a4 4 0 1 0 0 5.292"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "corner-down-left": [
        (_Path, {"d": "M20 4v7a4 4 0 0 1-4 4H4"}),
        (_Path, {"d": "m9 10-5 5 5 5"}),
    ],
    "corner-down-right": [
        (_Path, {"d": "m15 10 5 5-5 5"}),
        (_Path, {"d": "M4 4v7a4 4 0 0 0 4 4h12"}),
    ],
    "corner-left-down": [
        (_Path, {"d": "m14 15-5 5-5-5"}),
        (_Path, {"d": "M20 4h-7a4 4 0 0 0-4 4v12"}),
    ],
    "corner-left-up": [
        (_Path, {"d": "M14 9 9 4 4 9"}),
        (_Path, {"d": "M20 20h-7a4 4 0 0 1-4-4V4"}),
    ],
    "corner-right-down": [
        (_Path, {"d": "m10 15 5 5 5-5"}),
        (_Path, {"d": "M4 4h7a4 4 0 0 1 4 4v12"}),
    ],
    "corner-right-up": [
        (_Path, {"d": "m10 9 5-5 5 5"}),
        (_Path, {"d": "M4 20h7a4 4 0 0 0 4-4V4"}),
    ],
    "corner-up-left": [
        (_Path, {"d": "M20 20v-7a4 4 0 0 0-4-4H4"}),
        (_Path, {"d": "M9 14 4 9l5-5"}),
    ],
    "corner-up-right": [
        (_Path, {"d": "m15 14 5-5-5-5"}),
        (_Path, {"d": "M4 20v-7a4 4 0 0 1 4-4h12"}),
    ],
    "cpu": [
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M17 20v2"}),
        (_Path, {"d": "M17 2v2"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M2 17h2"}),
        (_Path, {"d": "M2 7h2"}),
        (_Path, {"d": "M20 12h2"}),
        (_Path, {"d": "M20 17h2"}),
        (_Path, {"d": "M20 7h2"}),
        (_Path, {"d": "M7 20v2"}),
        (_Path, {"d": "M7 2v2"}),
        (_Rect, {"x": 4, "y": 4, "width": 16, "height": 16, "rx": 2}),
        (_Rect, {"x": 8, "y": 8, "width": 8, "height": 8, "rx": 1}),
    ],
    "cpu-ai": [
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M16 9v6"}),
        (_Path, {"d": "M17 20v2"}),
        (_Path, {"d": "M17 2v2"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M2 17h2"}),
        (_Path, {"d": "M2 7h2"}),
        (_Path, {"d": "M20 12h2"}),
        (_Path, {"d": "M20 17h2"}),
        (_Path, {"d": "M20 7h2"}),
        (_Path, {"d": "M7 20v2"}),
        (_Path, {"d": "M7 2v2"}),
        (_Path, {"d": "M8 13h4"}),
        (_Path, {"d": "M8 15v-4a2 2 0 0 1 4 0v4"}),
        (_Rect, {"x": 4, "y": 4, "width": 16, "height": 16, "rx": 2}),
    ],
    "cpu-chip": [
        (_Path, {"d": "M8.25 3v1.5M4.5 8.25H3m18 0h-1.5M4.5 12H3m18 0h-1.5m-15 3.75H3m18 0h-1.5M8.25 19.5V21M12 3v1.5m0 15V21m3.75-18v1.5m0 15V21m-9-1.5h10.5a2.25 2.25 0 0 0 2.25-2.25V6.75a2.25 2.25 0 0 0-2.25-2.25H6.75A2.25 2.25 0 0 0 4.5 6.75v10.5a2.25 2.25 0 0 0 2.25 2.25Zm.75-12h9v9h-9v-9Z"}),
    ],
    "creative-commons": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M10 9.3a2.8 2.8 0 0 0-3.5 1 3.1 3.1 0 0 0 0 3.4 2.7 2.7 0 0 0 3.5 1"}),
        (_Path, {"d": "M17 9.3a2.8 2.8 0 0 0-3.5 1 3.1 3.1 0 0 0 0 3.4 2.7 2.7 0 0 0 3.5 1"}),
    ],
    "credit-card": [
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 5, "rx": 2}),
        (_Line, {"x1": 2, "x2": 22, "y1": 10, "y2": 10}),
        (_Path, {"d": "M6 14h2"}),
    ],
    "credit-card-check": [
        (_Path, {"d": "M12.5 19H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v4"}),
        (_Path, {"d": "M2 10h20"}),
        (_Path, {"d": "M6 14h2"}),
        (_Path, {"d": "m16 17 2 2 4-4"}),
    ],
    "credit-card-minus": [
        (_Path, {"d": "M22 13V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h8.536"}),
        (_Path, {"d": "M22 10H2"}),
        (_Path, {"d": "M6 14h2"}),
        (_Path, {"d": "M16 17h6"}),
    ],
    "credit-card-plus": [
        (_Path, {"d": "M22 11.354V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h8.536"}),
        (_Path, {"d": "M22 10H2"}),
        (_Path, {"d": "M6 14h2"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M19 14v6"}),
    ],
    "credit-card-reader": [
        (_Path, {"d": "M15 16v1"}),
        (_Path, {"d": "M16.963 7.734A1 1 0 0 0 15.999 7H8.003a1 1 0 0 0-.964.734L4.073 18.467A2 2 0 0 0 6 21h12a2 2 0 0 0 1.927-2.532z"}),
        (_Path, {"d": "M2.678 8.5A2 2 0 0 1 2 7V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v2a2 2 0 0 1-.676 1.499"}),
        (_Path, {"d": "m9 21 2-14"}),
    ],
    "credit-card-x": [
        (_Path, {"d": "M12.5 19H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v3.5"}),
        (_Path, {"d": "M2 10h20"}),
        (_Path, {"d": "M6 14h2"}),
        (_Path, {"d": "m16.5 14.5 5 5"}),
        (_Path, {"d": "m21.5 14.5-5 5"}),
    ],
    "croissant": [
        (_Path, {"d": "M10.2 18H4.774a1.5 1.5 0 0 1-1.352-.97 11 11 0 0 1 .132-6.487"}),
        (_Path, {"d": "M18 10.2V4.774a1.5 1.5 0 0 0-.97-1.352 11 11 0 0 0-6.486.132"}),
        (_Path, {"d": "M18 5a4 3 0 0 1 4 3 2 2 0 0 1-2 2 10 10 0 0 0-5.139 1.42"}),
        (_Path, {"d": "M5 18a3 4 0 0 0 3 4 2 2 0 0 0 2-2 10 10 0 0 1 1.42-5.14"}),
        (_Path, {"d": "M8.709 2.554a10 10 0 0 0-6.155 6.155 1.5 1.5 0 0 0 .676 1.626l9.807 5.42a2 2 0 0 0 2.718-2.718l-5.42-9.807a1.5 1.5 0 0 0-1.626-.676"}),
    ],
    "crop": [
        (_Path, {"d": "M6 2v14a2 2 0 0 0 2 2h14"}),
        (_Path, {"d": "M18 22V8a2 2 0 0 0-2-2H2"}),
    ],
    "cross": [
        (_Path, {"d": "M4 9a2 2 0 0 0-2 2v2a2 2 0 0 0 2 2h4a1 1 0 0 1 1 1v4a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2v-4a1 1 0 0 1 1-1h4a2 2 0 0 0 2-2v-2a2 2 0 0 0-2-2h-4a1 1 0 0 1-1-1V4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4a1 1 0 0 1-1 1z"}),
    ],
    "crosshair": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 22, "x2": 18, "y1": 12, "y2": 12}),
        (_Line, {"x1": 6, "x2": 2, "y1": 12, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12, "y1": 6, "y2": 2}),
        (_Line, {"x1": 12, "x2": 12, "y1": 22, "y2": 18}),
    ],
    "crown": [
        (_Path, {"d": "M11.562 3.266a.5.5 0 0 1 .876 0L15.39 8.87a1 1 0 0 0 1.516.294L21.183 5.5a.5.5 0 0 1 .798.519l-2.834 10.246a1 1 0 0 1-.956.734H5.81a1 1 0 0 1-.957-.734L2.02 6.02a.5.5 0 0 1 .798-.519l4.276 3.664a1 1 0 0 0 1.516-.294z"}),
        (_Path, {"d": "M5 21h14"}),
    ],
    "cube": [
        (_Path, {"d": "m21 7.5-9-5.25L3 7.5m18 0-9 5.25m9-5.25v9l-9 5.25M3 7.5l9 5.25M3 7.5v9l9 5.25m0-9v9"}),
    ],
    "cube-transparent": [
        (_Path, {"d": "m21 7.5-2.25-1.313M21 7.5v2.25m0-2.25-2.25 1.313M3 7.5l2.25-1.313M3 7.5l2.25 1.313M3 7.5v2.25m9 3 2.25-1.313M12 12.75l-2.25-1.313M12 12.75V15m0 6.75 2.25-1.313M12 21.75V19.5m0 2.25-2.25-1.313m0-16.875L12 2.25l2.25 1.313M21 14.25v2.25l-2.25 1.313m-13.5 0L3 16.5v-2.25"}),
    ],
    "cuboid": [
        (_Path, {"d": "M10 22v-8"}),
        (_Path, {"d": "M2.336 8.89 10 14l11.715-7.029"}),
        (_Path, {"d": "M22 14a2 2 0 0 1-.971 1.715l-10 6a2 2 0 0 1-2.138-.05l-6-4A2 2 0 0 1 2 16v-6a2 2 0 0 1 .971-1.715l10-6a2 2 0 0 1 2.138.05l6 4A2 2 0 0 1 22 8z"}),
    ],
    "cup-soda": [
        (_Path, {"d": "m6 8 1.75 12.28a2 2 0 0 0 2 1.72h4.54a2 2 0 0 0 2-1.72L18 8"}),
        (_Path, {"d": "M5 8h14"}),
        (_Path, {"d": "M7 15a6.47 6.47 0 0 1 5 0 6.47 6.47 0 0 0 5 0"}),
        (_Path, {"d": "m12 8 1-6h2"}),
    ],
    "cupcake": [
        (_Path, {"d": "M12 22v-9"}),
        (_Path, {"d": "M14 4h1a3 3 0 0 1 3 3l-.004.125A4 4 0 0 1 21 11v2"}),
        (_Path, {"d": "m15.5 22 1.5-9"}),
        (_Path, {"d": "M21 13a1 1 0 0 1 .919 1.394l-2.74 6.394A2 2 0 0 1 17.34 22H6.659a2 2 0 0 1-1.838-1.212l-2.74-6.394A1 1 0 0 1 3 13z"}),
        (_Path, {"d": "M3 13v-2a4 4 0 0 1 3.003-3.875L6 7a3 3 0 0 1 3-3h1"}),
        (_Path, {"d": "M8.5 22 7 13"}),
        (_Circle, {"cx": 12, "cy": 4, "r": 2}),
    ],
    "curly-braces": [
        (_Path, {"d": "M8 3H7a2 2 0 0 0-2 2v5a2 2 0 0 1-2 2 2 2 0 0 1 2 2v5c0 1.1.9 2 2 2h1"}),
        (_Path, {"d": "M16 21h1a2 2 0 0 0 2-2v-5c0-1.1.9-2 2-2a2 2 0 0 1-2-2V5a2 2 0 0 0-2-2h-1"}),
    ],
    "currency": [
        (_Circle, {"cx": 12, "cy": 12, "r": 8}),
        (_Line, {"x1": 3, "x2": 6, "y1": 3, "y2": 6}),
        (_Line, {"x1": 21, "x2": 18, "y1": 3, "y2": 6}),
        (_Line, {"x1": 3, "x2": 6, "y1": 21, "y2": 18}),
        (_Line, {"x1": 21, "x2": 18, "y1": 21, "y2": 18}),
    ],
    "currency-bangladeshi": [
        (_Path, {"d": "m8.25 7.5.415-.207a.75.75 0 0 1 1.085.67V10.5m0 0h6m-6 0h-1.5m1.5 0v5.438c0 .354.161.697.473.865a3.751 3.751 0 0 0 5.452-2.553c.083-.409-.263-.75-.68-.75h-.745M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"}),
    ],
    "currency-dollar": [
        (_Path, {"d": "M12 6v12m-3-2.818.879.659c1.171.879 3.07.879 4.242 0 1.172-.879 1.172-2.303 0-3.182C13.536 12.219 12.768 12 12 12c-.725 0-1.45-.22-2.003-.659-1.106-.879-1.106-2.303 0-3.182s2.9-.879 4.006 0l.415.33M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"}),
    ],
    "currency-euro": [
        (_Path, {"d": "M14.25 7.756a4.5 4.5 0 1 0 0 8.488M7.5 10.5h5.25m-5.25 3h5.25M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"}),
    ],
    "currency-pound": [
        (_Path, {"d": "M14.121 7.629A3 3 0 0 0 9.017 9.43c-.023.212-.002.425.028.636l.506 3.541a4.5 4.5 0 0 1-.43 2.65L9 16.5l1.539-.513a2.25 2.25 0 0 1 1.422 0l.655.218a2.25 2.25 0 0 0 1.718-.122L15 15.75M8.25 12H12m9 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"}),
    ],
    "currency-rupee": [
        (_Path, {"d": "M15 8.25H9m6 3H9m3 6-3-3h1.5a3 3 0 1 0 0-6M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"}),
    ],
    "currency-yen": [
        (_Path, {"d": "m9 7.5 3 4.5m0 0 3-4.5M12 12v5.25M15 12H9m6 3H9m12-3a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"}),
    ],
    "cursor-arrow-rays": [
        (_Path, {"d": "M15.042 21.672 13.684 16.6m0 0-2.51 2.225.569-9.47 5.227 7.917-3.286-.672ZM12 2.25V4.5m5.834.166-1.591 1.591M20.25 10.5H18M7.757 14.743l-1.59 1.59M6 10.5H3.75m4.007-4.243-1.59-1.59"}),
    ],
    "cursor-arrow-ripple": [
        (_Path, {"d": "M15.042 21.672 13.684 16.6m0 0-2.51 2.225.569-9.47 5.227 7.917-3.286-.672Zm-7.518-.267A8.25 8.25 0 1 1 20.25 10.5M8.288 14.212A5.25 5.25 0 1 1 17.25 10.5"}),
    ],
    "cylinder": [
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 18 0V5"}),
    ],
    "dam": [
        (_Path, {"d": "M11 11.31c1.17.56 1.54 1.69 3.5 1.69 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "M11.75 18c.35.5 1.45 1 2.75 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "M2 10h4"}),
        (_Path, {"d": "M2 14h4"}),
        (_Path, {"d": "M2 18h4"}),
        (_Path, {"d": "M2 6h4"}),
        (_Path, {"d": "M7 3a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h4a1 1 0 0 0 1-1L10 4a1 1 0 0 0-1-1z"}),
    ],
    "database": [
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 18 0V5"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 18 0"}),
    ],
    "database-arrow-down": [
        (_Path, {"d": "m16 19 3 3 3-3"}),
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M21 12.536V5"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 12.182 2.806"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 10.318 2.968"}),
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
    ],
    "database-arrow-up": [
        (_Path, {"d": "M19 22v-6"}),
        (_Path, {"d": "M21 12.536V5"}),
        (_Path, {"d": "m22 19-3-3-3 3"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 11.457 2.886"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 10.318 2.968"}),
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
    ],
    "database-backup": [
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
        (_Path, {"d": "M3 12a9 3 0 0 0 5 2.69"}),
        (_Path, {"d": "M21 9.3V5"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 6.47 2.88"}),
        (_Path, {"d": "M12 12v4h4"}),
        (_Path, {"d": "M13 20a5 5 0 0 0 9-3 4.5 4.5 0 0 0-4.5-4.5c-1.33 0-2.54.54-3.41 1.41L12 16"}),
    ],
    "database-check": [
        (_Path, {"d": "m16 19 2 2 4-4"}),
        (_Path, {"d": "M21 13.127V5"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 18 0"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 10.318 2.968"}),
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
    ],
    "database-cog": [
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.228 16.852-.923-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "m20.772 16.852.924-.383"}),
        (_Path, {"d": "m20.772 19.148.924.383"}),
        (_Path, {"d": "M21 10.5V5"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 7.599 2.963"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 8.148 2.987"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
    ],
    "database-minus": [
        (_Path, {"d": "M21 15V5"}),
        (_Path, {"d": "M22 19h-6"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 18 0"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 10.318 2.968"}),
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
    ],
    "database-plus": [
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M21 12.536V5"}),
        (_Path, {"d": "M22 19h-6"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 12.182 2.806"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 10.318 2.968"}),
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
    ],
    "database-search": [
        (_Path, {"d": "M21 11.693V5"}),
        (_Path, {"d": "m22 22-1.875-1.875"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 8.697 2.998"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 9.28 2.999"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
    ],
    "database-x": [
        (_Path, {"d": "m17 17 5 5"}),
        (_Path, {"d": "M19.323 13.744A9 3 0 0 0 21 12"}),
        (_Path, {"d": "M21 13.127V5"}),
        (_Path, {"d": "m22 17-5 5"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 10.563 2.954"}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 10 2.981"}),
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
    ],
    "database-zap": [
        (_Ellipse, {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
        (_Path, {"d": "M3 5v14a9 3 0 0 0 12 2.84"}),
        (_Path, {"d": "M21 5v3"}),
        (_Path, {"d": "m21 12-3 5h4l-3 5"}),
        (_Path, {"d": "M3 12a9 3 0 0 0 11.59 2.87"}),
    ],
    "decimals-arrow-left": [
        (_Path, {"d": "m13 21-3-3 3-3"}),
        (_Path, {"d": "M20 18H10"}),
        (_Path, {"d": "M3 11h.01"}),
        (_Rect, {"x": 6, "y": 3, "width": 5, "height": 8, "rx": 2.5}),
    ],
    "decimals-arrow-right": [
        (_Path, {"d": "M10 18h10"}),
        (_Path, {"d": "m17 21 3-3-3-3"}),
        (_Path, {"d": "M3 11h.01"}),
        (_Rect, {"x": 15, "y": 3, "width": 5, "height": 8, "rx": 2.5}),
        (_Rect, {"x": 6, "y": 3, "width": 5, "height": 8, "rx": 2.5}),
    ],
    "delete": [
        (_Path, {"d": "M10 5a2 2 0 0 0-1.344.519l-6.328 5.74a1 1 0 0 0 0 1.481l6.328 5.741A2 2 0 0 0 10 19h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2z"}),
        (_Path, {"d": "m12 9 6 6"}),
        (_Path, {"d": "m18 9-6 6"}),
    ],
    "dessert": [
        (_Path, {"d": "M10.162 3.167A10 10 0 0 0 2 13a2 2 0 0 0 4 0v-1a2 2 0 0 1 4 0v4a2 2 0 0 0 4 0v-4a2 2 0 0 1 4 0v1a2 2 0 0 0 4-.006 10 10 0 0 0-8.161-9.826"}),
        (_Path, {"d": "M20.804 14.869a9 9 0 0 1-17.608 0"}),
        (_Circle, {"cx": 12, "cy": 4, "r": 2}),
    ],
    "device-phone-mobile": [
        (_Path, {"d": "M10.5 1.5H8.25A2.25 2.25 0 0 0 6 3.75v16.5a2.25 2.25 0 0 0 2.25 2.25h7.5A2.25 2.25 0 0 0 18 20.25V3.75a2.25 2.25 0 0 0-2.25-2.25H13.5m-3 0V3h3V1.5m-3 0h3m-3 18.75h3"}),
    ],
    "device-tablet": [
        (_Path, {"d": "M10.5 19.5h3m-6.75 2.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-15a2.25 2.25 0 0 0-2.25-2.25H6.75A2.25 2.25 0 0 0 4.5 4.5v15a2.25 2.25 0 0 0 2.25 2.25Z"}),
    ],
    "diagram-flow-horizontal": [
        (_Path, {"d": "M8 12h.5a3.5 3.5 0 0 1 3.5 3.5 3.5 3.5 0 0 0 3.5 3.5h.5"}),
        (_Path, {"d": "M8.5 12A3.5 3.5 0 0 0 12 8.5 3.5 3.5 0 0 1 15.5 5h.5"}),
        (_Rect, {"x": 16, "y": 16, "width": 6, "height": 6, "rx": 1}),
        (_Rect, {"x": 16, "y": 2, "width": 6, "height": 6, "rx": 1}),
        (_Rect, {"x": 2, "y": 9, "width": 6, "height": 6, "rx": 1}),
    ],
    "diagram-flow-vertical": [
        (_Path, {"d": "M12 8.5a3.5 3.5 0 0 0 3.5 3.5 3.5 3.5 0 0 1 3.5 3.5v.5"}),
        (_Path, {"d": "M12 8v.5A3.5 3.5 0 0 1 8.5 12 3.5 3.5 0 0 0 5 15.5v.5"}),
        (_Rect, {"x": 16, "y": 16, "width": 6, "height": 6, "rx": 1}),
        (_Rect, {"x": 2, "y": 16, "width": 6, "height": 6, "rx": 1}),
        (_Rect, {"x": 9, "y": 2, "width": 6, "height": 6, "rx": 1}),
    ],
    "diagram-sankey": [
        (_Path, {"d": "M21 12c-2.534 0-4.058-.492-5.093-1.08-1.065-.606-1.823-1.425-2.736-2.52-.85-1.02-1.97-2.472-3.557-3.557C7.914 3.68 5.814 3 3 3a1 1 0 0 0-1 1v3a1 1 0 0 0 1 1c1.935 0 3.023.444 3.792.97.881.602 1.512 1.4 2.537 2.63.7.84 1.548 1.827 2.691 2.718"}),
        (_Path, {"d": "M3 16a1 1 0 0 0-1 1v3a1 1 0 0 0 1 1c10 0 10-4 18-4a1 1 0 0 0 1-1v-3a1 1 0 0 0-1-1c-8 0-8 4-18 4"}),
        (_Path, {"d": "M3 3h18a1 1 0 0 1 1 1v3a1 1 0 0 1-1 1h-8.036"}),
    ],
    "diameter": [
        (_Circle, {"cx": 19, "cy": 19, "r": 2}),
        (_Circle, {"cx": 5, "cy": 5, "r": 2}),
        (_Path, {"d": "M6.48 3.66a10 10 0 0 1 13.86 13.86"}),
        (_Path, {"d": "m6.41 6.41 11.18 11.18"}),
        (_Path, {"d": "M3.66 6.48a10 10 0 0 0 13.86 13.86"}),
    ],
    "diamond": [
        (_Path, {"d": "M2.7 10.3a2.41 2.41 0 0 0 0 3.41l7.59 7.59a2.41 2.41 0 0 0 3.41 0l7.59-7.59a2.41 2.41 0 0 0 0-3.41L13.7 2.71a2.41 2.41 0 0 0-3.41 0Z"}),
    ],
    "diamond-minus": [
        (_Path, {"d": "M2.7 10.3a2.41 2.41 0 0 0 0 3.41l7.59 7.59a2.41 2.41 0 0 0 3.41 0l7.59-7.59a2.41 2.41 0 0 0 0-3.41L13.7 2.71a2.41 2.41 0 0 0-3.41 0z"}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "diamond-percent": [
        (_Path, {"d": "M2.7 10.3a2.41 2.41 0 0 0 0 3.41l7.59 7.59a2.41 2.41 0 0 0 3.41 0l7.59-7.59a2.41 2.41 0 0 0 0-3.41L13.7 2.71a2.41 2.41 0 0 0-3.41 0Z"}),
        (_Path, {"d": "M9.2 9.2h.01"}),
        (_Path, {"d": "m14.5 9.5-5 5"}),
        (_Path, {"d": "M14.7 14.8h.01"}),
    ],
    "diamond-plus": [
        (_Path, {"d": "M12 8v8"}),
        (_Path, {"d": "M2.7 10.3a2.41 2.41 0 0 0 0 3.41l7.59 7.59a2.41 2.41 0 0 0 3.41 0l7.59-7.59a2.41 2.41 0 0 0 0-3.41L13.7 2.71a2.41 2.41 0 0 0-3.41 0z"}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "dice-1": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "M12 12h.01"}),
    ],
    "dice-2": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "M15 9h.01"}),
        (_Path, {"d": "M9 15h.01"}),
    ],
    "dice-3": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "M16 8h.01"}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M8 16h.01"}),
    ],
    "dice-4": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "M16 8h.01"}),
        (_Path, {"d": "M8 8h.01"}),
        (_Path, {"d": "M8 16h.01"}),
        (_Path, {"d": "M16 16h.01"}),
    ],
    "dice-5": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "M16 8h.01"}),
        (_Path, {"d": "M8 8h.01"}),
        (_Path, {"d": "M8 16h.01"}),
        (_Path, {"d": "M16 16h.01"}),
        (_Path, {"d": "M12 12h.01"}),
    ],
    "dice-6": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "M16 8h.01"}),
        (_Path, {"d": "M16 12h.01"}),
        (_Path, {"d": "M16 16h.01"}),
        (_Path, {"d": "M8 8h.01"}),
        (_Path, {"d": "M8 12h.01"}),
        (_Path, {"d": "M8 16h.01"}),
    ],
    "dices": [
        (_Rect, {"width": 12, "height": 12, "x": 2, "y": 10, "rx": 2, "ry": 2}),
        (_Path, {"d": "m17.92 14 3.5-3.5a2.24 2.24 0 0 0 0-3l-5-4.92a2.24 2.24 0 0 0-3 0L10 6"}),
        (_Path, {"d": "M6 18h.01"}),
        (_Path, {"d": "M10 14h.01"}),
        (_Path, {"d": "M15 6h.01"}),
        (_Path, {"d": "M18 9h.01"}),
    ],
    "diff": [
        (_Path, {"d": "M12 3v14"}),
        (_Path, {"d": "M5 10h14"}),
        (_Path, {"d": "M5 21h14"}),
    ],
    "disc": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "disc-2": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Path, {"d": "M12 12h.01"}),
    ],
    "disc-3": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M6 12c0-1.7.7-3.2 1.8-4.2"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
        (_Path, {"d": "M18 12c0 1.7-.7 3.2-1.8 4.2"}),
    ],
    "disc-album": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Circle, {"cx": 12, "cy": 12, "r": 5}),
        (_Path, {"d": "M12 12h.01"}),
    ],
    "display-port": [
        (_Path, {"d": "M2 12.167a2 2 0 0 0 .59 1.421"}),
        (_Path, {"d": "m2.708 13.706 1.588 1.588"}),
        (_Path, {"d": "M4.414 15.412a2 2 0 0 0 1.42.588"}),
        (_Path, {"d": "M6 16h15a1 1 0 0 0 1-1V9a1 1 0 0 0-1-1H3a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M7 12h10"}),
    ],
    "divide": [
        (_Circle, {"cx": 12, "cy": 6, "r": 1}),
        (_Line, {"x1": 5, "x2": 19, "y1": 12, "y2": 12}),
        (_Circle, {"cx": 12, "cy": 18, "r": 1}),
    ],
    "divide-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 8, "x2": 16, "y1": 12, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12, "y1": 16, "y2": 16}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 8}),
    ],
    "divide-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Line, {"x1": 8, "x2": 16, "y1": 12, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12, "y1": 16, "y2": 16}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 8}),
    ],
    "dna": [
        (_Path, {"d": "m10 16 1.5 1.5"}),
        (_Path, {"d": "m14 8-1.5-1.5"}),
        (_Path, {"d": "M15 2c-1.798 1.998-2.518 3.995-2.807 5.993"}),
        (_Path, {"d": "m16.5 10.5 1 1"}),
        (_Path, {"d": "m17 6-2.891-2.891"}),
        (_Path, {"d": "M2 15c6.667-6 13.333 0 20-6"}),
        (_Path, {"d": "m20 9 .891.891"}),
        (_Path, {"d": "M3.109 14.109 4 15"}),
        (_Path, {"d": "m6.5 12.5 1 1"}),
        (_Path, {"d": "m7 18 2.891 2.891"}),
        (_Path, {"d": "M9 22c1.798-1.998 2.518-3.995 2.807-5.993"}),
    ],
    "dna-off": [
        (_Path, {"d": "M15 2c-1.35 1.5-2.092 3-2.5 4.5L14 8"}),
        (_Path, {"d": "m17 6-2.891-2.891"}),
        (_Path, {"d": "M2 15c3.333-3 6.667-3 10-3"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "m20 9 .891.891"}),
        (_Path, {"d": "M22 9c-1.5 1.35-3 2.092-4.5 2.5l-1-1"}),
        (_Path, {"d": "M3.109 14.109 4 15"}),
        (_Path, {"d": "m6.5 12.5 1 1"}),
        (_Path, {"d": "m7 18 2.891 2.891"}),
        (_Path, {"d": "M9 22c1.35-1.5 2.092-3 2.5-4.5L10 16"}),
    ],
    "dock": [
        (_Path, {"d": "M2 8h20"}),
        (_Rect, {"width": 20, "height": 16, "x": 2, "y": 4, "rx": 2}),
        (_Path, {"d": "M6 16h12"}),
    ],
    "document": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m2.25 0H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-arrow-down": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m.75 12 3 3m0 0 3-3m-3 3v-6m-1.5-9H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-arrow-up": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m6.75 12-3-3m0 0-3 3m3-3v6m-1.5-15H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-chart-bar": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25M9 16.5v.75m3-3v3M15 12v5.25m-4.5-15H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-check": [
        (_Path, {"d": "M10.125 2.25h-4.5c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125v-9M10.125 2.25h.375a9 9 0 0 1 9 9v.375M10.125 2.25A3.375 3.375 0 0 1 13.5 5.625v1.5c0 .621.504 1.125 1.125 1.125h1.5a3.375 3.375 0 0 1 3.375 3.375M9 15l2.25 2.25L15 12"}),
    ],
    "document-currency-bangladeshi": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 8.25.22-.22a.75.75 0 0 1 1.28.53v6.441c0 .472.214.934.64 1.137a3.75 3.75 0 0 0 4.994-1.77c.205-.428-.152-.868-.627-.868h-.507m-6-2.25h7.5M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-currency-dollar": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m3.75 9v7.5m2.25-6.466a9.016 9.016 0 0 0-3.461-.203c-.536.072-.974.478-1.021 1.017a4.559 4.559 0 0 0-.018.402c0 .464.336.844.775.994l2.95 1.012c.44.15.775.53.775.994 0 .136-.006.27-.018.402-.047.539-.485.945-1.021 1.017a9.077 9.077 0 0 1-3.461-.203M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-currency-euro": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 11.625h4.5m-4.5 2.25h4.5m2.121 1.527c-1.171 1.464-3.07 1.464-4.242 0-1.172-1.465-1.172-3.84 0-5.304 1.171-1.464 3.07-1.464 4.242 0M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-currency-pound": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m6.621 9.879a3 3 0 0 0-5.02 2.897l.164.609a4.5 4.5 0 0 1-.108 2.676l-.157.439.44-.22a2.863 2.863 0 0 1 2.185-.155c.72.24 1.507.184 2.186-.155L15 18M8.25 15.75H12m-1.5-13.5H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-currency-rupee": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m2.25 9h3.75m-4.5 2.625h4.5M12 18.75 9.75 16.5h.375a2.625 2.625 0 0 0 0-5.25H9.75m.75-9H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-currency-yen": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m1.5 9 2.25 3m0 0 2.25-3m-2.25 3v4.5M9.75 15h4.5m-4.5 2.25h4.5m-3.75-15H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-duplicate": [
        (_Path, {"d": "M15.75 17.25v3.375c0 .621-.504 1.125-1.125 1.125h-9.75a1.125 1.125 0 0 1-1.125-1.125V7.875c0-.621.504-1.125 1.125-1.125H6.75a9.06 9.06 0 0 1 1.5.124m7.5 10.376h3.375c.621 0 1.125-.504 1.125-1.125V11.25c0-4.46-3.243-8.161-7.5-8.876a9.06 9.06 0 0 0-1.5-.124H9.375c-.621 0-1.125.504-1.125 1.125v3.5m7.5 10.375H9.375a1.125 1.125 0 0 1-1.125-1.125v-9.25m12 6.625v-1.875a3.375 3.375 0 0 0-3.375-3.375h-1.5a1.125 1.125 0 0 1-1.125-1.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H9.75"}),
    ],
    "document-magnifying-glass": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m5.231 13.481L15 17.25m-4.5-15H5.625c-.621 0-1.125.504-1.125 1.125v16.5c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Zm3.75 11.625a2.625 2.625 0 1 1-5.25 0 2.625 2.625 0 0 1 5.25 0Z"}),
    ],
    "document-minus": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m6.75 12H9m1.5-12H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-plus": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m3.75 9v6m3-3H9m1.5-12H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "document-text": [
        (_Path, {"d": "M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"}),
    ],
    "dog": [
        (_Path, {"d": "M11.25 16.25h1.5L12 17z"}),
        (_Path, {"d": "M16 14v.5"}),
        (_Path, {"d": "M4.42 11.247A13.2 13.2 0 0 0 4 14.556C4 18.728 7.582 21 12 21s8-2.272 8-6.444a11.7 11.7 0 0 0-.493-3.309"}),
        (_Path, {"d": "M8 14v.5"}),
        (_Path, {"d": "M8.5 8.5c-.384 1.05-1.083 2.028-2.344 2.5-1.931.722-3.576-.297-3.656-1-.113-.994 1.177-6.53 4-7 1.923-.321 3.651.845 3.651 2.235A7.5 7.5 0 0 1 14 5.277c0-1.39 1.844-2.598 3.767-2.277 2.823.47 4.113 6.006 4 7-.08.703-1.725 1.722-3.656 1-1.261-.472-1.855-1.45-2.239-2.5"}),
    ],
    "doghouse": [
        (_Path, {"d": "m2 9.718 8.82-6.333a2 2 0 0 1 2.36 0L22 9.718"}),
        (_Path, {"d": "m20 8.282-1.007 10.902A2 2 0 0 1 17 21H7a2 2 0 0 1-1.992-1.816L4 8.282"}),
        (_Path, {"d": "M8.5 9.938a7 7 0 0 1 7 0"}),
        (_Path, {"d": "M9 21v-5a3 3 0 0 1 6 0v5"}),
    ],
    "dollar-sign": [
        (_Path, {"d": "M12 3v18"}),
        (_Path, {"d": "M17 5H9.5a1 1 0 0 0 0 7h5a1 1 0 0 1 0 7H6"}),
    ],
    "dome": [
        (_Path, {"d": "M10 21v-3a2 2 0 0 1 4 0v3"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M18 12v9"}),
        (_Path, {"d": "M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-6a1 1 0 0 1 1-1h18a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M4 12a8 8 0 0 1 16 0"}),
        (_Path, {"d": "M6 12v9"}),
    ],
    "donut": [
        (_Path, {"d": "M20.5 10a2.5 2.5 0 0 1-2.4-3H18a2.95 2.95 0 0 1-2.6-4.4 10 10 0 1 0 6.3 7.1c-.3.2-.8.3-1.2.3"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
    ],
    "door-closed": [
        (_Path, {"d": "M19 21V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "M2 21h20"}),
        (_Path, {"d": "M9 12h.01"}),
    ],
    "door-closed-cog": [
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.229 16.852-.924-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.773-.383.924"}),
        (_Path, {"d": "M19 10.35V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.697-.382-.924"}),
        (_Path, {"d": "M2 21h8.58"}),
        (_Path, {"d": "m20.773 16.852.922-.383"}),
        (_Path, {"d": "m20.773 19.148.922.383"}),
        (_Path, {"d": "M9 12h.01"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "door-closed-locked": [
        (_Path, {"d": "M19 8V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "M2 21h8"}),
        (_Path, {"d": "M20 16v-2a2 2 0 0 0-4 0v2"}),
        (_Path, {"d": "M9 12h.01"}),
        (_Rect, {"x": 14, "y": 16, "width": 8, "height": 5, "rx": 1}),
    ],
    "door-closed-package": [
        (_Path, {"d": "M18 13v3"}),
        (_Path, {"d": "M19 9V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "M2 21h8"}),
        (_Path, {"d": "M9 12h.01"}),
        (_Rect, {"x": 14, "y": 13, "width": 8, "height": 8, "rx": 1}),
    ],
    "door-open": [
        (_Path, {"d": "M10 21H2"}),
        (_Path, {"d": "M10 3H7a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "M14 12h.01"}),
        (_Path, {"d": "M19 21V5a2 2 0 0 0-1.675-1.974l-6.163-1.013A1 1 0 0 0 10 3v18a1 1 0 0 0 1.124.992z"}),
        (_Path, {"d": "M22 21h-3"}),
    ],
    "door-stairwell": [
        (_Path, {"d": "M12 17v-3a1 1 0 0 1 1-1h6"}),
        (_Path, {"d": "M19 17h-9a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M19 21V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "M19 9h-3a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M22 21H2"}),
    ],
    "dot": [
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
    ],
    "dot-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
    ],
    "download": [
        (_Path, {"d": "M12 15V3"}),
        (_Path, {"d": "M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"}),
        (_Path, {"d": "m7 10 5 5 5-5"}),
    ],
    "download-cloud": [
        (_Path, {"d": "M12 21v-8"}),
        (_Path, {"d": "M5 16.748A7 7 0 1 1 15.71 9h1.79a4.5 4.5 0 0 1 1.5 8.742"}),
        (_Path, {"d": "m9 18 3 3 3-3"}),
    ],
    "drafting-compass": [
        (_Path, {"d": "m12.99 6.74 1.93 3.44"}),
        (_Path, {"d": "M19.136 12a10 10 0 0 1-14.271 0"}),
        (_Path, {"d": "m21 21-2.16-3.84"}),
        (_Path, {"d": "m3 21 8.02-14.26"}),
        (_Circle, {"cx": 12, "cy": 5, "r": 2}),
    ],
    "drama": [
        (_Path, {"d": "M10 11h.01"}),
        (_Path, {"d": "M14 6h.01"}),
        (_Path, {"d": "M18 6h.01"}),
        (_Path, {"d": "M6.5 13.1h.01"}),
        (_Path, {"d": "M22 5c0 9-4 12-6 12s-6-3-6-12q0-3 6-3c6 0 6 1 6 3"}),
        (_Path, {"d": "M17.4 9.9c-.8.8-2 .8-2.8 0"}),
        (_Path, {"d": "M10.1 7.1C9 7.2 7.7 7.7 6 8.6c-3.5 2-4.7 3.9-3.7 5.6 4.5 7.8 9.5 8.4 11.2 7.4.9-.5 1.9-2.1 1.9-4.7"}),
        (_Path, {"d": "M9.1 16.5c.3-1.1 1.4-1.7 2.4-1.4"}),
    ],
    "drill": [
        (_Path, {"d": "M10 18a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H5a3 3 0 0 1-3-3 1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M13 10H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1l-.81 3.242a1 1 0 0 1-.97.758H8"}),
        (_Path, {"d": "M14 4h3a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-3"}),
        (_Path, {"d": "M18 6h4"}),
        (_Path, {"d": "m5 10-2 8"}),
        (_Path, {"d": "m7 18 2-8"}),
    ],
    "drone": [
        (_Path, {"d": "M10 10 7 7"}),
        (_Path, {"d": "m10 14-3 3"}),
        (_Path, {"d": "m14 10 3-3"}),
        (_Path, {"d": "m14 14 3 3"}),
        (_Path, {"d": "M14.205 4.139a4 4 0 1 1 5.439 5.863"}),
        (_Path, {"d": "M19.637 14a4 4 0 1 1-5.432 5.868"}),
        (_Path, {"d": "M4.367 10a4 4 0 1 1 5.438-5.862"}),
        (_Path, {"d": "M9.795 19.862a4 4 0 1 1-5.429-5.873"}),
        (_Rect, {"x": 10, "y": 8, "width": 4, "height": 8, "rx": 1}),
    ],
    "droplet": [
        (_Path, {"d": "M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5S5 13 5 15a7 7 0 0 0 7 7"}),
    ],
    "droplet-off": [
        (_Path, {"d": "M18.715 13.186C18.29 11.858 17.384 10.607 16 9.5c-2-1.6-3.5-4-4-6.5a10.7 10.7 0 0 1-.884 2.586"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8.795 8.797A11 11 0 0 1 8 9.5C6 11.1 5 13 5 15a7 7 0 0 0 13.222 3.208"}),
    ],
    "droplets": [
        (_Path, {"d": "M7 16.3c2.2 0 4-1.83 4-4.05 0-1.16-.57-2.26-1.71-3.19S7.29 6.75 7 5.3c-.29 1.45-1.14 2.84-2.29 3.76S3 11.1 3 12.25c0 2.22 1.8 4.05 4 4.05"}),
        (_Path, {"d": "M12.56 6.6A11 11 0 0 0 14 3.02c.5 2.5 2 4.9 4 6.5s3 3.5 3 5.5a6.98 6.98 0 0 1-11.91 4.97"}),
    ],
    "drum": [
        (_Path, {"d": "m2 2 8 8"}),
        (_Path, {"d": "m22 2-8 8"}),
        (_Ellipse, {"cx": 12, "cy": 9, "rx": 10, "ry": 5}),
        (_Path, {"d": "M7 13.4v7.9"}),
        (_Path, {"d": "M12 14v8"}),
        (_Path, {"d": "M17 13.4v7.9"}),
        (_Path, {"d": "M2 9v8a10 5 0 0 0 20 0V9"}),
    ],
    "drumstick": [
        (_Path, {"d": "M15.4 15.63a7.875 6 135 1 1 6.23-6.23 4.5 3.43 135 0 0-6.23 6.23"}),
        (_Path, {"d": "m8.29 12.71-2.6 2.6a2.5 2.5 0 1 0-1.65 4.65A2.5 2.5 0 1 0 8.7 18.3l2.59-2.59"}),
    ],
    "dumbbell": [
        (_Path, {"d": "M17.596 12.768a2 2 0 1 0 2.829-2.829l-1.768-1.767a2 2 0 0 0 2.828-2.829l-2.828-2.828a2 2 0 0 0-2.829 2.828l-1.767-1.768a2 2 0 1 0-2.829 2.829z"}),
        (_Path, {"d": "m2.5 21.5 1.4-1.4"}),
        (_Path, {"d": "m20.1 3.9 1.4-1.4"}),
        (_Path, {"d": "M5.343 21.485a2 2 0 1 0 2.829-2.828l1.767 1.768a2 2 0 1 0 2.829-2.829l-6.364-6.364a2 2 0 1 0-2.829 2.829l1.768 1.767a2 2 0 0 0-2.828 2.829z"}),
        (_Path, {"d": "m9.6 14.4 4.8-4.8"}),
    ],
    "ear": [
        (_Path, {"d": "M6 8.5a6.5 6.5 0 1 1 13 0c0 6-6 6-6 10a3.5 3.5 0 1 1-7 0"}),
        (_Path, {"d": "M15 8.5a2.5 2.5 0 0 0-5 0v1a2 2 0 1 1 0 4"}),
    ],
    "ear-off": [
        (_Path, {"d": "M6 18.5a3.5 3.5 0 1 0 7 0c0-1.57.92-2.52 2.04-3.46"}),
        (_Path, {"d": "M6 8.5c0-.75.13-1.47.36-2.14"}),
        (_Path, {"d": "M8.8 3.15A6.5 6.5 0 0 1 19 8.5c0 1.63-.44 2.81-1.09 3.76"}),
        (_Path, {"d": "M12.5 6A2.5 2.5 0 0 1 15 8.5M10 13a2 2 0 0 0 1.82-1.18"}),
        (_Line, {"x1": 2, "x2": 22, "y1": 2, "y2": 22}),
    ],
    "earbuds": [
        (_Path, {"d": "M18 3a4 4 90 0 0-4 4v12a2 2 90 0 0 4 0v-8a5 5 90 0 0 3.75-1.693 1 1 90 0 0 .25-.661V5.354a1 1 90 0 0-.25-.661A5 5 90 0 0 18 3"}),
        (_Path, {"d": "M6 3a4 4 0 0 1 4 4v12a2 2 0 0 1-4 0v-8a5 5 0 0 1-3.75-1.693A1 1 0 0 1 2 8.646V5.354a1 1 0 0 1 .25-.661A5 5 0 0 1 6 3"}),
    ],
    "earbuds-off": [
        (_Path, {"d": "M10 10v9a2 2 0 0 1-4 0v-8a5 5 0 0 1-3.75-1.693A1 1 0 0 1 2 8.646V5.354a1 1 0 0 1 .25-.661 5 5 0 0 1 1.359-1.084"}),
        (_Path, {"d": "M14 14v5a2 2 90 0 0 4 0v-1"}),
        (_Path, {"d": "M18 12.343V11a5 5 90 0 0 3.75-1.693 1 1 90 0 0 .25-.661V5.354a1 1 90 0 0-.25-.661A5 5 90 0 0 18 3a4 4 90 0 0-4 4v1.343"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "earth": [
        (_Path, {"d": "M21.54 15H17a2 2 0 0 0-2 2v4.54"}),
        (_Path, {"d": "M7 3.34V5a3 3 0 0 0 3 3 2 2 0 0 1 2 2c0 1.1.9 2 2 2a2 2 0 0 0 2-2c0-1.1.9-2 2-2h3.17"}),
        (_Path, {"d": "M11 21.95V18a2 2 0 0 0-2-2 2 2 0 0 1-2-2v-1a2 2 0 0 0-2-2H2.05"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "earth-lock": [
        (_Path, {"d": "M7 3.34V5a3 3 0 0 0 3 3"}),
        (_Path, {"d": "M11 21.95V18a2 2 0 0 0-2-2 2 2 0 0 1-2-2v-1a2 2 0 0 0-2-2H2.05"}),
        (_Path, {"d": "M21.54 15H17a2 2 0 0 0-2 2v4.54"}),
        (_Path, {"d": "M12 2a10 10 0 1 0 9.54 13"}),
        (_Path, {"d": "M20 6V4a2 2 0 1 0-4 0v2"}),
        (_Rect, {"width": 8, "height": 5, "x": 14, "y": 6, "rx": 1}),
    ],
    "eclipse": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 2a7 7 0 1 0 10 10"}),
    ],
    "edit": [
        (_Path, {"d": "M12 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"}),
        (_Path, {"d": "M18.375 2.625a1 1 0 0 1 3 3l-9.013 9.014a2 2 0 0 1-.853.505l-2.873.84a.5.5 0 0 1-.62-.62l.84-2.873a2 2 0 0 1 .506-.852z"}),
    ],
    "edit-2": [
        (_Path, {"d": "M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"}),
    ],
    "edit-3": [
        (_Path, {"d": "M13 21h8"}),
        (_Path, {"d": "M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"}),
    ],
    "egg": [
        (_Path, {"d": "M12 2C8 2 4 8 4 14a8 8 0 0 0 16 0c0-6-4-12-8-12"}),
    ],
    "egg-fried": [
        (_Circle, {"cx": 11.5, "cy": 12.5, "r": 3.5}),
        (_Path, {"d": "M3 8c0-3.5 2.5-6 6.5-6 5 0 4.83 3 7.5 5s5 2 5 6c0 4.5-2.5 6.5-7 6.5-2.5 0-2.5 2.5-6 2.5s-7-2-7-5.5c0-3 1.5-3 1.5-5C3.5 10 3 9 3 8"}),
    ],
    "egg-off": [
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20 14.347V14c0-6-4-12-8-12-1.078 0-2.157.436-3.157 1.19"}),
        (_Path, {"d": "M6.206 6.21C4.871 8.4 4 11.2 4 14a8 8 0 0 0 14.568 4.568"}),
    ],
    "eighth-note": [
        (_Path, {"d": "m19 6-5.2-3.9a.5.5 0 0 0-.8.4V18"}),
        (_Circle, {"cx": 9, "cy": 18, "r": 4}),
    ],
    "eighth-notes": [
        (_Path, {"d": "M21 16V3a1 1 0 0 0-1.28-.96l-10 2.917a1 1 0 0 0-.72.96V19"}),
        (_Circle, {"cx": 18, "cy": 16, "r": 3}),
        (_Circle, {"cx": 6, "cy": 19, "r": 3}),
    ],
    "eject": [
        (_Path, {"d": "M4 13a1 1 0 0 1-.72-1.695l7.257-7.668a2 2 0 0 1 2.926 0l7.256 7.668A1 1 0 0 1 20 13z"}),
        (_Rect, {"x": 3, "y": 17, "width": 18, "height": 4, "rx": 1}),
    ],
    "elevator": [
        (_Path, {"d": "m18 10 2-2 2 2"}),
        (_Path, {"d": "m18 14 2 2 2-2"}),
        (_Path, {"d": "M2 19h14"}),
        (_Path, {"d": "M4 19V7a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v12"}),
        (_Path, {"d": "M9 5v14"}),
    ],
    "ellipse": [
        (_Ellipse, {"cx": 12, "cy": 12, "rx": 10, "ry": 6}),
    ],
    "ellipsis": [
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Circle, {"cx": 19, "cy": 12, "r": 1}),
        (_Circle, {"cx": 5, "cy": 12, "r": 1}),
    ],
    "ellipsis-horizontal": [
        (_Path, {"d": "M6.75 12a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0ZM12.75 12a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0ZM18.75 12a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0Z"}),
    ],
    "ellipsis-horizontal-circle": [
        (_Path, {"d": "M8.625 12a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H8.25m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H12m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0h-.375M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"}),
    ],
    "ellipsis-vertical": [
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Circle, {"cx": 12, "cy": 5, "r": 1}),
        (_Circle, {"cx": 12, "cy": 19, "r": 1}),
    ],
    "emirati-dirham": [
        (_Path, {"d": "M11 4a8 8 0 0 1 0 16H6.406A.4.4 0 0 1 6 19.594V4.406A.4.4 0 0 1 6.406 4z"}),
        (_Path, {"d": "M4 10h17"}),
        (_Path, {"d": "M4 14h17"}),
    ],
    "engine": [
        (_Path, {"d": "M10 3h6"}),
        (_Path, {"d": "M13 3v4"}),
        (_Path, {"d": "M2 10v6"}),
        (_Path, {"d": "M2 13h4"}),
        (_Path, {"d": "M6 16a2 2 0 0 0 2 2h1a2 2 0 0 1 1.6.8l.3.4a2 2 0 0 0 1.6.8h2.264a2 2 0 0 0 1.789-1.106l1.67-3.341a1 1 0 0 1 .895-.553H21a1 1 0 0 0 1-1v-4a1 1 0 0 0-1-1h-3.5a1 1 0 0 1-.8-.4l-.9-1.2A1 1 0 0 0 15 7h-4a1 1 0 0 0-.8.4l-.9 1.2a1 1 0 0 1-.8.4H7a1 1 0 0 0-1 1z"}),
    ],
    "envelope": [
        (_Path, {"d": "M21.75 6.75v10.5a2.25 2.25 0 0 1-2.25 2.25h-15a2.25 2.25 0 0 1-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25m19.5 0v.243a2.25 2.25 0 0 1-1.07 1.916l-7.5 4.615a2.25 2.25 0 0 1-2.36 0L3.32 8.91a2.25 2.25 0 0 1-1.07-1.916V6.75"}),
    ],
    "envelope-open": [
        (_Path, {"d": "M21.75 9v.906a2.25 2.25 0 0 1-1.183 1.981l-6.478 3.488M2.25 9v.906a2.25 2.25 0 0 0 1.183 1.981l6.478 3.488m8.839 2.51-4.66-2.51m0 0-1.023-.55a2.25 2.25 0 0 0-2.134 0l-1.022.55m0 0-4.661 2.51m16.5 1.615a2.25 2.25 0 0 1-2.25 2.25h-15a2.25 2.25 0 0 1-2.25-2.25V8.844a2.25 2.25 0 0 1 1.183-1.981l7.5-4.039a2.25 2.25 0 0 1 2.134 0l7.5 4.039a2.25 2.25 0 0 1 1.183 1.98V19.5Z"}),
    ],
    "equal": [
        (_Line, {"x1": 5, "x2": 19, "y1": 9, "y2": 9}),
        (_Line, {"x1": 5, "x2": 19, "y1": 15, "y2": 15}),
    ],
    "equal-approximately": [
        (_Path, {"d": "M5 15a6.5 6.5 0 0 1 7 0 6.5 6.5 0 0 0 7 0"}),
        (_Path, {"d": "M5 9a6.5 6.5 0 0 1 7 0 6.5 6.5 0 0 0 7 0"}),
    ],
    "equal-approximately-not": [
        (_Path, {"d": "M5 15a6.5 6.5 0 0 1 7 0 6.5 6.5 0 0 0 7 0"}),
        (_Path, {"d": "M5 9a6.5 6.5 0 0 1 7 0 6.5 6.5 0 0 0 7 0"}),
        (_Line, {"x1": 19, "x2": 5, "y1": 5, "y2": 19}),
    ],
    "equal-not": [
        (_Line, {"x1": 5, "x2": 19, "y1": 9, "y2": 9}),
        (_Line, {"x1": 5, "x2": 19, "y1": 15, "y2": 15}),
        (_Line, {"x1": 19, "x2": 5, "y1": 5, "y2": 19}),
    ],
    "equal-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 10h10"}),
        (_Path, {"d": "M7 14h10"}),
    ],
    "equals": [
        (_Path, {"d": "M4.499 8.248h15m-15 7.501h15"}),
    ],
    "eraser": [
        (_Path, {"d": "M21 21H8a2 2 0 0 1-1.42-.587l-3.994-3.999a2 2 0 0 1 0-2.828l10-10a2 2 0 0 1 2.829 0l5.999 6a2 2 0 0 1 0 2.828L12.834 21"}),
        (_Path, {"d": "m5.082 11.09 8.828 8.828"}),
    ],
    "ethernet-port": [
        (_Path, {"d": "M10 8v1"}),
        (_Path, {"d": "M14 8v1"}),
        (_Path, {"d": "M18 8v1"}),
        (_Path, {"d": "M19 17a2 2 0 0 0-1.765 1.059l-.47.882A2 2 0 0 1 15 20H9a2 2 0 0 1-1.765-1.059l-.47-.882A2 2 0 0 0 5 17H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M6 8v1"}),
    ],
    "euro": [
        (_Path, {"d": "M4 10h12"}),
        (_Path, {"d": "M4 14h9"}),
        (_Path, {"d": "M19 6a7.7 7.7 0 0 0-5.2-2A7.9 7.9 0 0 0 6 12c0 4.4 3.5 8 7.8 8 2 0 3.8-.8 5.2-2"}),
    ],
    "ev-charger": [
        (_Path, {"d": "M14 13h2a2 2 0 0 1 2 2v2a2 2 0 0 0 4 0v-6.998a2 2 0 0 0-.59-1.42L18 5"}),
        (_Path, {"d": "M14 21V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "M2 21h13"}),
        (_Path, {"d": "M3 7h11"}),
        (_Path, {"d": "m9 11-2 3h3l-2 3"}),
    ],
    "exclamation-circle": [
        (_Path, {"d": "M12 9v3.75m9-.75a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9 3.75h.008v.008H12v-.008Z"}),
    ],
    "exclamation-mark": [
        (_Path, {"d": "M12 15V4"}),
        (_Path, {"d": "M12 20h.01"}),
    ],
    "exclamation-triangle": [
        (_Path, {"d": "M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"}),
    ],
    "expand": [
        (_Path, {"d": "m15 15 6 6"}),
        (_Path, {"d": "m15 9 6-6"}),
        (_Path, {"d": "M21 16v5h-5"}),
        (_Path, {"d": "M21 8V3h-5"}),
        (_Path, {"d": "M3 16v5h5"}),
        (_Path, {"d": "m3 21 6-6"}),
        (_Path, {"d": "M3 8V3h5"}),
        (_Path, {"d": "M9 9 3 3"}),
    ],
    "external-link": [
        (_Path, {"d": "M15 3h6v6"}),
        (_Path, {"d": "M10 14 21 3"}),
        (_Path, {"d": "M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"}),
    ],
    "eye": [
        (_Path, {"d": "M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
    ],
    "eye-closed": [
        (_Path, {"d": "m15 18-.722-3.25"}),
        (_Path, {"d": "M2 8a10.645 10.645 0 0 0 20 0"}),
        (_Path, {"d": "m20 15-1.726-2.05"}),
        (_Path, {"d": "m4 15 1.726-2.05"}),
        (_Path, {"d": "m9 18 .722-3.25"}),
    ],
    "eye-dashed": [
        (_Path, {"d": "M13.054 18.946a11 11 0 0 1-2.11 0"}),
        (_Path, {"d": "M13.054 5.054a11 11 0 0 0-2.11-.001"}),
        (_Path, {"d": "M17.072 6.274a11 11 0 0 1 1.753 1.173"}),
        (_Path, {"d": "M18.825 16.552a11 11 0 0 1-1.753 1.174"}),
        (_Path, {"d": "M2.514 13.303a11 11 0 0 1-.452-.954 1 1 0 0 1 0-.697 11 11 0 0 1 .45-.955"}),
        (_Path, {"d": "M21.485 10.697a11 11 0 0 1 .453.955 1 1 0 0 1 0 .697 11 11 0 0 1-.453.954"}),
        (_Path, {"d": "M5.173 7.448a11 11 0 0 1 1.753-1.174"}),
        (_Path, {"d": "M6.926 17.726a11 11 0 0 1-1.753-1.174"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
    ],
    "eye-dropper": [
        (_Path, {"d": "m15 11.25 1.5 1.5.75-.75V8.758l2.276-.61a3 3 0 1 0-3.675-3.675l-.61 2.277H12l-.75.75 1.5 1.5M15 11.25l-8.47 8.47c-.34.34-.8.53-1.28.53s-.94.19-1.28.53l-.97.97-.75-.75.97-.97c.34-.34.53-.8.53-1.28s.19-.94.53-1.28L12.75 9M15 11.25 12.75 9"}),
    ],
    "eye-off": [
        (_Path, {"d": "M10.733 5.076a10.744 10.744 0 0 1 11.205 6.575 1 1 0 0 1 0 .696 10.8 10.8 0 0 1-1.444 2.49"}),
        (_Path, {"d": "M14.084 14.158a3 3 0 0 1-4.242-4.242"}),
        (_Path, {"d": "M17.479 17.499a10.75 10.75 0 0 1-15.417-5.151 1 1 0 0 1 0-.696 10.75 10.75 0 0 1 4.446-5.143"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "eye-slash": [
        (_Path, {"d": "M3.98 8.223A10.477 10.477 0 0 0 1.934 12C3.226 16.338 7.244 19.5 12 19.5c.993 0 1.953-.138 2.863-.395M6.228 6.228A10.451 10.451 0 0 1 12 4.5c4.756 0 8.773 3.162 10.065 7.498a10.522 10.522 0 0 1-4.293 5.774M6.228 6.228 3 3m3.228 3.228 3.65 3.65m7.894 7.894L21 21m-3.228-3.228-3.65-3.65m0 0a3 3 0 1 0-4.243-4.243m4.242 4.242L9.88 9.88"}),
    ],
    "face-angry": [
        (_Path, {"d": "M15 12v-1.584"}),
        (_Path, {"d": "M17 10a5 5 0 0 0-3 1"}),
        (_Path, {"d": "M7 10a5 5 0 0 1 3 1"}),
        (_Path, {"d": "M9 12v-1.584"}),
        (_Path, {"d": "M9 17a5 5 0 0 1 6.001 0"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "face-expressionless": [
        (_Path, {"d": "M14 10h2"}),
        (_Path, {"d": "M8 10h2"}),
        (_Path, {"d": "M8 16h8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "face-frown": [
        (_Path, {"d": "M15.182 16.318A4.486 4.486 0 0 0 12.016 15a4.486 4.486 0 0 0-3.198 1.318M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM9.75 9.75c0 .414-.168.75-.375.75S9 10.164 9 9.75 9.168 9 9.375 9s.375.336.375.75Zm-.375 0h.008v.015h-.008V9.75Zm5.625 0c0 .414-.168.75-.375.75s-.375-.336-.375-.75.168-.75.375-.75.375.336.375.75Zm-.375 0h.008v.015h-.008V9.75Z"}),
    ],
    "face-grinning": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M7.084 14.302a5.12 5.12 0 0 0 9.833 0 .24.24 0 0 0-.235-.302H7.32a.24.24 0 0 0-.235.302"}),
        (_Path, {"d": "M9 10V9"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "face-neutral": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M8 16h8"}),
        (_Path, {"d": "M9 10V9"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "face-slightly-frowning": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M9 10V9"}),
        (_Path, {"d": "M9 16a5 5 0 0 1 6 0"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "face-slightly-smiling": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M16.472 15a6 6 0 0 1-8.943 0"}),
        (_Path, {"d": "M9 10V9"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "face-slightly-smiling-plus": [
        (_Path, {"d": "M13.267 2.08a10 10 0 1 0 8.653 8.653"}),
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M16 5h6"}),
        (_Path, {"d": "M16.472 15a6 6 0 0 1-8.943 0"}),
        (_Path, {"d": "M19 2v6"}),
        (_Path, {"d": "M9 10V9"}),
    ],
    "face-smile": [
        (_Path, {"d": "M15.182 15.182a4.5 4.5 0 0 1-6.364 0M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM9.75 9.75c0 .414-.168.75-.375.75S9 10.164 9 9.75 9.168 9 9.375 9s.375.336.375.75Zm-.375 0h.008v.015h-.008V9.75Zm5.625 0c0 .414-.168.75-.375.75s-.375-.336-.375-.75.168-.75.375-.75.375.336.375.75Zm-.375 0h.008v.015h-.008V9.75Z"}),
    ],
    "factory": [
        (_Path, {"d": "M12 16h.01"}),
        (_Path, {"d": "M16 16h.01"}),
        (_Path, {"d": "M3 19a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V8.5a.5.5 0 0 0-.769-.422l-4.462 2.844A.5.5 0 0 1 15 10.5v-2a.5.5 0 0 0-.769-.422L9.77 10.922A.5.5 0 0 1 9 10.5V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2z"}),
        (_Path, {"d": "M8 16h.01"}),
    ],
    "fan": [
        (_Path, {"d": "M10.827 16.379a6.082 6.082 0 0 1-8.618-7.002l5.412 1.45a6.082 6.082 0 0 1 7.002-8.618l-1.45 5.412a6.082 6.082 0 0 1 8.618 7.002l-5.412-1.45a6.082 6.082 0 0 1-7.002 8.618z"}),
        (_Path, {"d": "M12 12v.01"}),
    ],
    "fast-forward": [
        (_Path, {"d": "M12 6a2 2 0 0 1 3.414-1.414l6 6a2 2 0 0 1 0 2.828l-6 6A2 2 0 0 1 12 18z"}),
        (_Path, {"d": "M2 6a2 2 0 0 1 3.414-1.414l6 6a2 2 0 0 1 0 2.828l-6 6A2 2 0 0 1 2 18z"}),
    ],
    "faucet": [
        (_Path, {"d": "M10.083 5.428 5.57 4.083a2 2 0 1 0 .001 3.834l4.512-1.345"}),
        (_Path, {"d": "M12 8v3"}),
        (_Path, {"d": "m13.917 5.428 4.511-1.345a2 2 0 1 1 0 3.834l-4.51-1.345"}),
        (_Path, {"d": "M18 17v-4.006"}),
        (_Path, {"d": "M22 11v8"}),
        (_Path, {"d": "M22 12h-3a1 1 0 0 0-1 .994h-2.539a4 4 0 0 0-6.915-.012L7 13a5 5 0 0 0-5 5v1a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-1a1 1 0 0 1 .995-1l1.552.018a4 4 0 0 0 6.907 0L18 17a1 1 0 0 0 1 1h3"}),
        (_Circle, {"cx": 12, "cy": 6, "r": 2}),
    ],
    "feather": [
        (_Path, {"d": "M14.086 18.412A2 2 0 0 1 12.67 19H5v-7.672a2 2 0 0 1 .586-1.414L11.75 3.75a6 6 0 1 1 8.49 8.49z"}),
        (_Path, {"d": "M16 8 2 22"}),
        (_Path, {"d": "M17.488 15H9"}),
    ],
    "fence": [
        (_Path, {"d": "M4 3 2 5v15c0 .6.4 1 1 1h2c.6 0 1-.4 1-1V5Z"}),
        (_Path, {"d": "M6 8h4"}),
        (_Path, {"d": "M6 18h4"}),
        (_Path, {"d": "m12 3-2 2v15c0 .6.4 1 1 1h2c.6 0 1-.4 1-1V5Z"}),
        (_Path, {"d": "M14 8h4"}),
        (_Path, {"d": "M14 18h4"}),
        (_Path, {"d": "m20 3-2 2v15c0 .6.4 1 1 1h2c.6 0 1-.4 1-1V5Z"}),
    ],
    "ferris-wheel": [
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
        (_Path, {"d": "M12 2v4"}),
        (_Path, {"d": "m6.8 15-3.5 2"}),
        (_Path, {"d": "m20.7 7-3.5 2"}),
        (_Path, {"d": "M6.8 9 3.3 7"}),
        (_Path, {"d": "m20.7 17-3.5-2"}),
        (_Path, {"d": "m9 22 3-8 3 8"}),
        (_Path, {"d": "M8 22h8"}),
        (_Path, {"d": "M18 18.7a9 9 0 1 0-12 0"}),
    ],
    "file": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
    ],
    "file-archive": [
        (_Path, {"d": "M13.659 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v11.5"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 12v-1"}),
        (_Path, {"d": "M8 18v-2"}),
        (_Path, {"d": "M8 7V6"}),
        (_Circle, {"cx": 8, "cy": 20, "r": 2}),
    ],
    "file-audio": [
        (_Path, {"d": "M4 6.835V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-.343"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M2 19a2 2 0 0 1 4 0v1a2 2 0 0 1-4 0v-4a6 6 0 0 1 12 0v4a2 2 0 0 1-4 0v-1a2 2 0 0 1 4 0"}),
    ],
    "file-audio-2": [
        (_Path, {"d": "M4 6.835V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-.343"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M2 19a2 2 0 0 1 4 0v1a2 2 0 0 1-4 0v-4a6 6 0 0 1 12 0v4a2 2 0 0 1-4 0v-1a2 2 0 0 1 4 0"}),
    ],
    "file-axis-3-d": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m8 18 4-4"}),
        (_Path, {"d": "M8 10v8h8"}),
    ],
    "file-axis-3d": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m8 18 4-4"}),
        (_Path, {"d": "M8 10v8h8"}),
    ],
    "file-badge": [
        (_Path, {"d": "M13 22h5a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v3.3"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m7.69 16.479 1.29 4.88a.5.5 0 0 1-.698.591l-1.843-.849a1 1 0 0 0-.879.001l-1.846.85a.5.5 0 0 1-.692-.593l1.29-4.88"}),
        (_Circle, {"cx": 6, "cy": 14, "r": 3}),
    ],
    "file-badge-2": [
        (_Path, {"d": "M13 22h5a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v3.3"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m7.69 16.479 1.29 4.88a.5.5 0 0 1-.698.591l-1.843-.849a1 1 0 0 0-.879.001l-1.846.85a.5.5 0 0 1-.692-.593l1.29-4.88"}),
        (_Circle, {"cx": 6, "cy": 14, "r": 3}),
    ],
    "file-bar-chart": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 18v-2"}),
        (_Path, {"d": "M12 18v-4"}),
        (_Path, {"d": "M16 18v-6"}),
    ],
    "file-bar-chart-2": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 18v-1"}),
        (_Path, {"d": "M12 18v-6"}),
        (_Path, {"d": "M16 18v-3"}),
    ],
    "file-box": [
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M14.692 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v3.804"}),
        (_Path, {"d": "M2.264 13.752 7 16.5l4.737-2.748"}),
        (_Path, {"d": "M2.995 13.014A2 2 0 0 0 2 14.744v3.516a2 2 0 0 0 .996 1.73l3 1.74a2 2 0 0 0 2.008 0l3-1.74A2 2 0 0 0 12 18.26v-3.517a2 2 0 0 0-.995-1.73l-3-1.742a2 2 0 0 0-1.892-.064z"}),
        (_Path, {"d": "M7 16.5V22"}),
    ],
    "file-braces": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M10 12a1 1 0 0 0-1 1v1a1 1 0 0 1-1 1 1 1 0 0 1 1 1v1a1 1 0 0 0 1 1"}),
        (_Path, {"d": "M14 18a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1 1 1 0 0 1-1-1v-1a1 1 0 0 0-1-1"}),
    ],
    "file-braces-corner": [
        (_Path, {"d": "M14 22h4a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v6"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M5 14a1 1 0 0 0-1 1v2a1 1 0 0 1-1 1 1 1 0 0 1 1 1v2a1 1 0 0 0 1 1"}),
        (_Path, {"d": "M9 22a1 1 0 0 0 1-1v-2a1 1 0 0 1 1-1 1 1 0 0 1-1-1v-2a1 1 0 0 0-1-1"}),
    ],
    "file-chart-column": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 18v-1"}),
        (_Path, {"d": "M12 18v-6"}),
        (_Path, {"d": "M16 18v-3"}),
    ],
    "file-chart-column-increasing": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 18v-2"}),
        (_Path, {"d": "M12 18v-4"}),
        (_Path, {"d": "M16 18v-6"}),
    ],
    "file-chart-line": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m16 13-3.5 3.5-2-2L8 17"}),
    ],
    "file-chart-pie": [
        (_Path, {"d": "M15.941 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.704l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v3.512"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M4.017 11.512a6 6 0 1 0 8.466 8.475"}),
        (_Path, {"d": "M9 16a1 1 0 0 1-1-1v-4c0-.552.45-1.008.995-.917a6 6 0 0 1 4.922 4.922c.091.544-.365.995-.917.995z"}),
    ],
    "file-check": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m9 15 2 2 4-4"}),
    ],
    "file-check-2": [
        (_Path, {"d": "M10.5 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v6"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m14 20 2 2 4-4"}),
    ],
    "file-check-corner": [
        (_Path, {"d": "M10.5 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v6"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m14 20 2 2 4-4"}),
    ],
    "file-clock": [
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M14.5 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v4.512"}),
        (_Path, {"d": "M7 15.5v1.7l1 .625"}),
        (_Circle, {"cx": 7, "cy": 17, "r": 5}),
    ],
    "file-code": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M10 12.5 8 15l2 2.5"}),
        (_Path, {"d": "m14 12.5 2 2.5-2 2.5"}),
    ],
    "file-code-2": [
        (_Path, {"d": "M4 12.15V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-3.35"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m5 16-3 3 3 3"}),
        (_Path, {"d": "m9 22 3-3-3-3"}),
    ],
    "file-code-corner": [
        (_Path, {"d": "M4 12.15V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-3.35"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m5 16-3 3 3 3"}),
        (_Path, {"d": "m9 22 3-3-3-3"}),
    ],
    "file-cog": [
        (_Path, {"d": "M15 8a1 1 0 0 1-1-1V2a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8z"}),
        (_Path, {"d": "M20 8v12a2 2 0 0 1-2 2h-4.182"}),
        (_Path, {"d": "m3.305 19.53.923-.382"}),
        (_Path, {"d": "M4 10.592V4a2 2 0 0 1 2-2h8"}),
        (_Path, {"d": "m4.228 16.852-.924-.383"}),
        (_Path, {"d": "m5.852 15.228-.383-.923"}),
        (_Path, {"d": "m5.852 20.772-.383.924"}),
        (_Path, {"d": "m8.148 15.228.383-.923"}),
        (_Path, {"d": "m8.53 21.696-.382-.924"}),
        (_Path, {"d": "m9.773 16.852.922-.383"}),
        (_Path, {"d": "m9.773 19.148.922.383"}),
        (_Circle, {"cx": 7, "cy": 18, "r": 3}),
    ],
    "file-cog-2": [
        (_Path, {"d": "M15 8a1 1 0 0 1-1-1V2a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8z"}),
        (_Path, {"d": "M20 8v12a2 2 0 0 1-2 2h-4.182"}),
        (_Path, {"d": "m3.305 19.53.923-.382"}),
        (_Path, {"d": "M4 10.592V4a2 2 0 0 1 2-2h8"}),
        (_Path, {"d": "m4.228 16.852-.924-.383"}),
        (_Path, {"d": "m5.852 15.228-.383-.923"}),
        (_Path, {"d": "m5.852 20.772-.383.924"}),
        (_Path, {"d": "m8.148 15.228.383-.923"}),
        (_Path, {"d": "m8.53 21.696-.382-.924"}),
        (_Path, {"d": "m9.773 16.852.922-.383"}),
        (_Path, {"d": "m9.773 19.148.922.383"}),
        (_Circle, {"cx": 7, "cy": 18, "r": 3}),
    ],
    "file-database": [
        (_Path, {"d": "M12 12v8a5 2 0 0 1-10 0v-8"}),
        (_Path, {"d": "M12 16a5 2 0 0 1-10 0"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M4 6.3V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-2.43"}),
        (_Ellipse, {"cx": 7, "cy": 12, "rx": 5, "ry": 2}),
    ],
    "file-diff": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M9 10h6"}),
        (_Path, {"d": "M12 13V7"}),
        (_Path, {"d": "M9 17h6"}),
    ],
    "file-digit": [
        (_Path, {"d": "M4 12V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M10 16h2v6"}),
        (_Path, {"d": "M10 22h4"}),
        (_Rect, {"x": 2, "y": 16, "width": 4, "height": 6, "rx": 2}),
    ],
    "file-down": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M12 18v-6"}),
        (_Path, {"d": "m9 15 3 3 3-3"}),
    ],
    "file-edit": [
        (_Path, {"d": "M12.659 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v9.34"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M10.378 12.622a1 1 0 0 1 3 3.003L8.36 20.637a2 2 0 0 1-.854.506l-2.867.837a.5.5 0 0 1-.62-.62l.836-2.869a2 2 0 0 1 .506-.853z"}),
    ],
    "file-exclamation-point": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M12 9v4"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "file-headphone": [
        (_Path, {"d": "M4 6.835V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-.343"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M2 19a2 2 0 0 1 4 0v1a2 2 0 0 1-4 0v-4a6 6 0 0 1 12 0v4a2 2 0 0 1-4 0v-1a2 2 0 0 1 4 0"}),
    ],
    "file-heart": [
        (_Path, {"d": "M13 22h5a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v7"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M3.62 18.8A2.25 2.25 0 1 1 7 15.836a2.25 2.25 0 1 1 3.38 2.966l-2.626 2.856a1 1 0 0 1-1.507 0z"}),
    ],
    "file-image": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Circle, {"cx": 10, "cy": 12, "r": 2}),
        (_Path, {"d": "m20 17-1.296-1.296a2.41 2.41 0 0 0-3.408 0L9 22"}),
    ],
    "file-input": [
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M4 11V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-1"}),
        (_Path, {"d": "M4 15h8"}),
        (_Path, {"d": "m9 18 3-3-3-3"}),
    ],
    "file-json": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M10 12a1 1 0 0 0-1 1v1a1 1 0 0 1-1 1 1 1 0 0 1 1 1v1a1 1 0 0 0 1 1"}),
        (_Path, {"d": "M14 18a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1 1 1 0 0 1-1-1v-1a1 1 0 0 0-1-1"}),
    ],
    "file-json-2": [
        (_Path, {"d": "M14 22h4a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v6"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M5 14a1 1 0 0 0-1 1v2a1 1 0 0 1-1 1 1 1 0 0 1 1 1v2a1 1 0 0 0 1 1"}),
        (_Path, {"d": "M9 22a1 1 0 0 0 1-1v-2a1 1 0 0 1 1-1 1 1 0 0 1-1-1v-2a1 1 0 0 0-1-1"}),
    ],
    "file-key": [
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M4 12v6"}),
        (_Path, {"d": "M4 14h2"}),
        (_Path, {"d": "M9.65 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v4"}),
        (_Circle, {"cx": 4, "cy": 20, "r": 2}),
    ],
    "file-key-2": [
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M4 12v6"}),
        (_Path, {"d": "M4 14h2"}),
        (_Path, {"d": "M9.65 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v4"}),
        (_Circle, {"cx": 4, "cy": 20, "r": 2}),
    ],
    "file-line-chart": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m16 13-3.5 3.5-2-2L8 17"}),
    ],
    "file-lock": [
        (_Path, {"d": "M4 9.8V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-3"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M9 17v-2a2 2 0 0 0-4 0v2"}),
        (_Rect, {"width": 8, "height": 5, "x": 3, "y": 17, "rx": 1}),
    ],
    "file-lock-2": [
        (_Path, {"d": "M4 9.8V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-3"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M9 17v-2a2 2 0 0 0-4 0v2"}),
        (_Rect, {"width": 8, "height": 5, "x": 3, "y": 17, "rx": 1}),
    ],
    "file-minus": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M9 15h6"}),
    ],
    "file-minus-2": [
        (_Path, {"d": "M20 14V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M14 18h6"}),
    ],
    "file-minus-corner": [
        (_Path, {"d": "M20 14V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M14 18h6"}),
    ],
    "file-music": [
        (_Path, {"d": "M11.65 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v10.35"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 20v-7l3 1.474"}),
        (_Circle, {"cx": 6, "cy": 20, "r": 2}),
    ],
    "file-output": [
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M4 9.344V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2H6a2 2 0 0 1-1.821-1.172"}),
        (_Path, {"d": "m7 12-3 3"}),
        (_Path, {"d": "m7 18-3-3h8"}),
    ],
    "file-pen": [
        (_Path, {"d": "M12.659 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v9.34"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M10.378 12.622a1 1 0 0 1 3 3.003L8.36 20.637a2 2 0 0 1-.854.506l-2.867.837a.5.5 0 0 1-.62-.62l.836-2.869a2 2 0 0 1 .506-.853z"}),
    ],
    "file-pen-line": [
        (_Path, {"d": "M14.364 13.634a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506l4.013-4.009a1 1 0 0 0-3.004-3.004z"}),
        (_Path, {"d": "M14.487 7.858A1 1 0 0 1 14 7V2"}),
        (_Path, {"d": "M20 19.645V20a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l2.516 2.516"}),
        (_Path, {"d": "M8 18h1"}),
    ],
    "file-pie-chart": [
        (_Path, {"d": "M15.941 22H18a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.704l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v3.512"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M4.017 11.512a6 6 0 1 0 8.466 8.475"}),
        (_Path, {"d": "M9 16a1 1 0 0 1-1-1v-4c0-.552.45-1.008.995-.917a6 6 0 0 1 4.922 4.922c.091.544-.365.995-.917.995z"}),
    ],
    "file-play": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M15.033 13.44a.647.647 0 0 1 0 1.12l-4.065 2.352a.645.645 0 0 1-.968-.56v-4.704a.645.645 0 0 1 .967-.56z"}),
    ],
    "file-plus": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M9 15h6"}),
        (_Path, {"d": "M12 18v-6"}),
    ],
    "file-plus-2": [
        (_Path, {"d": "M11.35 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v5.35"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M14 19h6"}),
        (_Path, {"d": "M17 16v6"}),
    ],
    "file-plus-corner": [
        (_Path, {"d": "M11.35 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v5.35"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M14 19h6"}),
        (_Path, {"d": "M17 16v6"}),
    ],
    "file-question": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "file-question-mark": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "file-scan": [
        (_Path, {"d": "M20 10V8a2.4 2.4 0 0 0-.706-1.704l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h4.35"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M16 14a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M16 22a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M20 14a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M20 22a2 2 0 0 0 2-2"}),
    ],
    "file-search": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Circle, {"cx": 11.5, "cy": 14.5, "r": 2.5}),
        (_Path, {"d": "M13.3 16.3 15 18"}),
    ],
    "file-search-2": [
        (_Path, {"d": "M11.1 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.589 3.588A2.4 2.4 0 0 1 20 8v3.25"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m21 22-2.88-2.88"}),
        (_Circle, {"cx": 16, "cy": 17, "r": 3}),
    ],
    "file-search-corner": [
        (_Path, {"d": "M11.1 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.589 3.588A2.4 2.4 0 0 1 20 8v3.25"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m21 22-2.88-2.88"}),
        (_Circle, {"cx": 16, "cy": 17, "r": 3}),
    ],
    "file-signal": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 15h.01"}),
        (_Path, {"d": "M11.5 13.5a2.5 2.5 0 0 1 0 3"}),
        (_Path, {"d": "M15 12a5 5 0 0 1 0 6"}),
    ],
    "file-signature": [
        (_Path, {"d": "M14.364 13.634a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506l4.013-4.009a1 1 0 0 0-3.004-3.004z"}),
        (_Path, {"d": "M14.487 7.858A1 1 0 0 1 14 7V2"}),
        (_Path, {"d": "M20 19.645V20a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l2.516 2.516"}),
        (_Path, {"d": "M8 18h1"}),
    ],
    "file-sliders": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "M10 11v2"}),
        (_Path, {"d": "M8 17h8"}),
        (_Path, {"d": "M14 16v2"}),
    ],
    "file-spreadsheet": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 13h2"}),
        (_Path, {"d": "M14 13h2"}),
        (_Path, {"d": "M8 17h2"}),
        (_Path, {"d": "M14 17h2"}),
    ],
    "file-stack": [
        (_Path, {"d": "M11 21a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-8a1 1 0 0 1 1-1"}),
        (_Path, {"d": "M16 16a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1"}),
        (_Path, {"d": "M21 6a2 2 0 0 0-.586-1.414l-2-2A2 2 0 0 0 17 2h-3a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1z"}),
    ],
    "file-symlink": [
        (_Path, {"d": "M4 11V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h7"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m10 18 3-3-3-3"}),
    ],
    "file-terminal": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m8 16 2-2-2-2"}),
        (_Path, {"d": "M12 18h4"}),
    ],
    "file-text": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M10 9H8"}),
        (_Path, {"d": "M16 13H8"}),
        (_Path, {"d": "M16 17H8"}),
    ],
    "file-text-sparkles": [
        (_Path, {"d": "M10 9H8"}),
        (_Path, {"d": "M12.536 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8"}),
        (_Path, {"d": "M13.5 17H8"}),
        (_Path, {"d": "M15 8a1 1 0 0 1-1-1V2a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8z"}),
        (_Path, {"d": "M16 13H8"}),
        (_Path, {"d": "M18 22v-4"}),
        (_Path, {"d": "M20 20h-4"}),
        (_Path, {"d": "M20 8v1.127"}),
        (_Path, {"d": "M21 13v2"}),
        (_Path, {"d": "M22 14h-2"}),
    ],
    "file-type": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M11 18h2"}),
        (_Path, {"d": "M12 12v6"}),
        (_Path, {"d": "M9 13v-.5a.5.5 0 0 1 .5-.5h5a.5.5 0 0 1 .5.5v.5"}),
    ],
    "file-type-2": [
        (_Path, {"d": "M12 22h6a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v6"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M3 16v-1.5a.5.5 0 0 1 .5-.5h7a.5.5 0 0 1 .5.5V16"}),
        (_Path, {"d": "M6 22h2"}),
        (_Path, {"d": "M7 14v8"}),
    ],
    "file-type-corner": [
        (_Path, {"d": "M12 22h6a2 2 0 0 0 2-2V8a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 14 2H6a2 2 0 0 0-2 2v6"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M3 16v-1.5a.5.5 0 0 1 .5-.5h7a.5.5 0 0 1 .5.5V16"}),
        (_Path, {"d": "M6 22h2"}),
        (_Path, {"d": "M7 14v8"}),
    ],
    "file-up": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M12 12v6"}),
        (_Path, {"d": "m15 15-3-3-3 3"}),
    ],
    "file-user": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M16 22a4 4 0 0 0-8 0"}),
        (_Circle, {"cx": 12, "cy": 15, "r": 3}),
    ],
    "file-video": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M15.033 13.44a.647.647 0 0 1 0 1.12l-4.065 2.352a.645.645 0 0 1-.968-.56v-4.704a.645.645 0 0 1 .967-.56z"}),
    ],
    "file-video-2": [
        (_Path, {"d": "M4 12V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m10 17.843 3.033-1.755a.64.64 0 0 1 .967.56v4.704a.65.65 0 0 1-.967.56L10 20.157"}),
        (_Rect, {"width": 7, "height": 6, "x": 3, "y": 16, "rx": 1}),
    ],
    "file-video-camera": [
        (_Path, {"d": "M4 12V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m10 17.843 3.033-1.755a.64.64 0 0 1 .967.56v4.704a.65.65 0 0 1-.967.56L10 20.157"}),
        (_Rect, {"width": 7, "height": 6, "x": 3, "y": 16, "rx": 1}),
    ],
    "file-volume": [
        (_Path, {"d": "M4 11.55V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2h-1.95"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M12 15a5 5 0 0 1 0 6"}),
        (_Path, {"d": "M8 14.502a.5.5 0 0 0-.826-.381l-1.893 1.631a1 1 0 0 1-.651.243H3.5a.5.5 0 0 0-.5.501v3.006a.5.5 0 0 0 .5.501h1.129a1 1 0 0 1 .652.243l1.893 1.633a.5.5 0 0 0 .826-.38z"}),
    ],
    "file-volume-2": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 15h.01"}),
        (_Path, {"d": "M11.5 13.5a2.5 2.5 0 0 1 0 3"}),
        (_Path, {"d": "M15 12a5 5 0 0 1 0 6"}),
    ],
    "file-warning": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M12 9v4"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "file-x": [
        (_Path, {"d": "M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m14.5 12.5-5 5"}),
        (_Path, {"d": "m9.5 12.5 5 5"}),
    ],
    "file-x-2": [
        (_Path, {"d": "M11 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v5"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m15 17 5 5"}),
        (_Path, {"d": "m20 17-5 5"}),
    ],
    "file-x-corner": [
        (_Path, {"d": "M11 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v5"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m15 17 5 5"}),
        (_Path, {"d": "m20 17-5 5"}),
    ],
    "files": [
        (_Path, {"d": "M15 2h-4a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V8"}),
        (_Path, {"d": "M16.706 2.706A2.4 2.4 0 0 0 15 2v5a1 1 0 0 0 1 1h5a2.4 2.4 0 0 0-.706-1.706z"}),
        (_Path, {"d": "M5 7a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h8a2 2 0 0 0 1.732-1"}),
    ],
    "film": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 3v18"}),
        (_Path, {"d": "M3 7.5h4"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M3 16.5h4"}),
        (_Path, {"d": "M17 3v18"}),
        (_Path, {"d": "M17 7.5h4"}),
        (_Path, {"d": "M17 16.5h4"}),
    ],
    "filter": [
        (_Path, {"d": "M10 20a1 1 0 0 0 .553.895l2 1A1 1 0 0 0 14 21v-7a2 2 0 0 1 .517-1.341L21.74 4.67A1 1 0 0 0 21 3H3a1 1 0 0 0-.742 1.67l7.225 7.989A2 2 0 0 1 10 14z"}),
    ],
    "filter-x": [
        (_Path, {"d": "M12.531 3H3a1 1 0 0 0-.742 1.67l7.225 7.989A2 2 0 0 1 10 14v6a1 1 0 0 0 .553.895l2 1A1 1 0 0 0 14 21v-7a2 2 0 0 1 .517-1.341l.427-.473"}),
        (_Path, {"d": "m16.5 3.5 5 5"}),
        (_Path, {"d": "m21.5 3.5-5 5"}),
    ],
    "finger-print": [
        (_Path, {"d": "M7.864 4.243A7.5 7.5 0 0 1 19.5 10.5c0 2.92-.556 5.709-1.568 8.268M5.742 6.364A7.465 7.465 0 0 0 4.5 10.5a7.464 7.464 0 0 1-1.15 3.993m1.989 3.559A11.209 11.209 0 0 0 8.25 10.5a3.75 3.75 0 1 1 7.5 0c0 .527-.021 1.049-.064 1.565M12 10.5a14.94 14.94 0 0 1-3.6 9.75m6.633-4.596a18.666 18.666 0 0 1-2.485 5.33"}),
    ],
    "fingerprint": [
        (_Path, {"d": "M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4"}),
        (_Path, {"d": "M14 13.12c0 2.38 0 6.38-1 8.88"}),
        (_Path, {"d": "M17.29 21.02c.12-.6.43-2.3.5-3.02"}),
        (_Path, {"d": "M2 12a10 10 0 0 1 18-6"}),
        (_Path, {"d": "M2 16h.01"}),
        (_Path, {"d": "M21.8 16c.2-2 .131-5.354 0-6"}),
        (_Path, {"d": "M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2"}),
        (_Path, {"d": "M8.65 22c.21-.66.45-1.32.57-2"}),
        (_Path, {"d": "M9 6.8a6 6 0 0 1 9 5.2v2"}),
    ],
    "fingerprint-pattern": [
        (_Path, {"d": "M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4"}),
        (_Path, {"d": "M14 13.12c0 2.38 0 6.38-1 8.88"}),
        (_Path, {"d": "M17.29 21.02c.12-.6.43-2.3.5-3.02"}),
        (_Path, {"d": "M2 12a10 10 0 0 1 18-6"}),
        (_Path, {"d": "M2 16h.01"}),
        (_Path, {"d": "M21.8 16c.2-2 .131-5.354 0-6"}),
        (_Path, {"d": "M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2"}),
        (_Path, {"d": "M8.65 22c.21-.66.45-1.32.57-2"}),
        (_Path, {"d": "M9 6.8a6 6 0 0 1 9 5.2v2"}),
    ],
    "fire": [
        (_Path, {"d": "M15.362 5.214A8.252 8.252 0 0 1 12 21 8.25 8.25 0 0 1 6.038 7.047 8.287 8.287 0 0 0 9 9.601a8.983 8.983 0 0 1 3.361-6.867 8.21 8.21 0 0 0 3 2.48Z"}),
        (_Path, {"d": "M12 18a3.75 3.75 0 0 0 .495-7.468 5.99 5.99 0 0 0-1.925 3.547 5.975 5.975 0 0 1-2.133-1.001A3.75 3.75 0 0 0 12 18Z"}),
    ],
    "fire-extinguisher": [
        (_Path, {"d": "M15 6.5V3a1 1 0 0 0-1-1h-2a1 1 0 0 0-1 1v3.5"}),
        (_Path, {"d": "M9 18h8"}),
        (_Path, {"d": "M18 3h-3"}),
        (_Path, {"d": "M11 3a6 6 0 0 0-6 6v11"}),
        (_Path, {"d": "M5 13h4"}),
        (_Path, {"d": "M17 10a4 4 0 0 0-8 0v10a2 2 0 0 0 2 2h4a2 2 0 0 0 2-2Z"}),
    ],
    "fish": [
        (_Path, {"d": "M6.5 12c.94-3.46 4.94-6 8.5-6s6.06 2.54 7 6c-.94 3.47-3.44 6-7 6s-7.56-2.53-8.5-6"}),
        (_Path, {"d": "M18 12v.5"}),
        (_Path, {"d": "M16 17.93a9.77 9.77 0 0 1 0-11.86"}),
        (_Path, {"d": "M7 10.67C7 8 5.58 5.97 2.73 5.5c-1 1.5-1 5 .23 6.5-1.24 1.5-1.24 5-.23 6.5C5.58 18.03 7 16 7 13.33"}),
        (_Path, {"d": "M10.46 7.26C10.2 5.88 9.17 4.24 8 3h5.8a2 2 0 0 1 1.98 1.67l.23 1.4"}),
        (_Path, {"d": "m16.01 17.93-.23 1.4A2 2 0 0 1 13.8 21H9.5a5.96 5.96 0 0 0 1.49-3.98"}),
    ],
    "fish-off": [
        (_Path, {"d": "M18 12.47v.03m0-.5v.47m-.475 5.056A6.7 6.7 0 0 1 15 18c-3.56 0-7.56-2.53-8.5-6 .348-1.28 1.114-2.433 2.121-3.38m3.444-2.088A8.8 8.8 0 0 1 15 6c3.56 0 6.06 2.54 7 6-.309 1.14-.786 2.177-1.413 3.058"}),
        (_Path, {"d": "M7 10.67C7 8 5.58 5.97 2.73 5.5c-1 1.5-1 5 .23 6.5-1.24 1.5-1.24 5-.23 6.5C5.58 18.03 7 16 7 13.33m7.48-4.372A9.8 9.8 0 0 1 16 6.07m0 11.86a9.8 9.8 0 0 1-1.728-3.618"}),
        (_Path, {"d": "m16.01 17.93-.23 1.4A2 2 0 0 1 13.8 21H9.5a5.96 5.96 0 0 0 1.49-3.98M8.53 3h5.27a2 2 0 0 1 1.98 1.67l.23 1.4M2 2l20 20"}),
    ],
    "fish-symbol": [
        (_Path, {"d": "M2 16s9-15 20-4C11 23 2 8 2 8"}),
    ],
    "fishing-hook": [
        (_Path, {"d": "m17.586 11.414-5.93 5.93a1 1 0 0 1-8-8l3.137-3.137a.707.707 0 0 1 1.207.5V10"}),
        (_Path, {"d": "M20.414 8.586 22 7"}),
        (_Circle, {"cx": 19, "cy": 10, "r": 2}),
    ],
    "fishing-rod": [
        (_Path, {"d": "M4 11h1"}),
        (_Path, {"d": "M8 15a2 2 0 0 1-4 0V3a1 1 0 0 1 1-1h.5C14 2 20 9 20 18v4"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 2}),
    ],
    "flag": [
        (_Path, {"d": "M4 22V4a1 1 0 0 1 .4-.8A6 6 0 0 1 8 2c3 0 5 2 7.333 2q2 0 3.067-.8A1 1 0 0 1 20 4v10a1 1 0 0 1-.4.8A6 6 0 0 1 16 16c-3 0-5-2-8-2a6 6 0 0 0-4 1.528"}),
    ],
    "flag-off": [
        (_Path, {"d": "M16 16c-3 0-5-2-8-2a6 6 0 0 0-4 1.528"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M4 22V4"}),
        (_Path, {"d": "M7.656 2H8c3 0 5 2 7.333 2q2 0 3.067-.8A1 1 0 0 1 20 4v10.347"}),
    ],
    "flag-triangle-left": [
        (_Path, {"d": "M18 22V2.8a.8.8 0 0 0-1.17-.71L5.45 7.78a.8.8 0 0 0 0 1.44L18 15.5"}),
    ],
    "flag-triangle-right": [
        (_Path, {"d": "M6 22V2.8a.8.8 0 0 1 1.17-.71l11.38 5.69a.8.8 0 0 1 0 1.44L6 15.5"}),
    ],
    "flame": [
        (_Path, {"d": "M12 3q1 4 4 6.5t3 5.5a1 1 0 0 1-14 0 5 5 0 0 1 1-3 1 1 0 0 0 5 0c0-2-1.5-3-1.5-5q0-2 2.5-4"}),
    ],
    "flame-kindling": [
        (_Path, {"d": "M12 2c1 3 2.5 3.5 3.5 4.5A5 5 0 0 1 17 10a5 5 0 1 1-10 0c0-.3 0-.6.1-.9a2 2 0 1 0 3.3-2C8 4.5 11 2 12 2"}),
        (_Path, {"d": "m5 22 14-4"}),
        (_Path, {"d": "m5 18 14 4"}),
    ],
    "flashlight": [
        (_Path, {"d": "M12 13v1"}),
        (_Path, {"d": "M17 2a1 1 0 0 1 1 1v4a3 3 0 0 1-.6 1.8l-.6.8A4 4 0 0 0 16 12v8a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2v-8a4 4 0 0 0-.8-2.4l-.6-.8A3 3 0 0 1 6 7V3a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M6 6h12"}),
    ],
    "flashlight-off": [
        (_Path, {"d": "M11.652 6H18"}),
        (_Path, {"d": "M12 13v1"}),
        (_Path, {"d": "M16 16v4a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2v-8a4 4 0 0 0-.8-2.4l-.6-.8A3 3 0 0 1 6 7V6"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M7.649 2H17a1 1 0 0 1 1 1v4a3 3 0 0 1-.6 1.8l-.6.8a4 4 0 0 0-.55 1.007"}),
    ],
    "flask-conical": [
        (_Path, {"d": "M14 2v6a2 2 0 0 0 .245.96l5.51 10.08A2 2 0 0 1 18 22H6a2 2 0 0 1-1.755-2.96l5.51-10.08A2 2 0 0 0 10 8V2"}),
        (_Path, {"d": "M6.453 15h11.094"}),
        (_Path, {"d": "M8.5 2h7"}),
    ],
    "flask-conical-off": [
        (_Path, {"d": "M10 2v2.343"}),
        (_Path, {"d": "M14 2v6.343"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20 20a2 2 0 0 1-2 2H6a2 2 0 0 1-1.755-2.96l5.227-9.563"}),
        (_Path, {"d": "M6.453 15H15"}),
        (_Path, {"d": "M8.5 2h7"}),
    ],
    "flask-round": [
        (_Path, {"d": "M10 2v6.292a7 7 0 1 0 4 0V2"}),
        (_Path, {"d": "M5 15h14"}),
        (_Path, {"d": "M8.5 2h7"}),
    ],
    "flip-horizontal": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"}),
        (_Path, {"d": "M8 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3"}),
    ],
    "flip-horizontal-2": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
        (_Path, {"d": "M7.298 20.288A1 1 0 0 0 8 22h8a1 1 0 0 0 .703-1.712l-3.991-3.99a1 1 0 0 0-1.424-.001z"}),
        (_Path, {"d": "M7.298 3.712A1 1 0 0 1 8 2h8a1 1 0 0 1 .703 1.712l-3.991 3.99a1 1 0 0 1-1.424.001z"}),
    ],
    "flip-vertical": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"}),
        (_Path, {"d": "M21 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
    ],
    "flip-vertical-2": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "M20.288 16.703A1 1 0 0 0 22 16V8a1 1 0 0 0-1.712-.703l-3.99 3.991a1 1 0 0 0-.001 1.424z"}),
        (_Path, {"d": "M3.712 16.703A1 1 0 0 1 2 16V8a1 1 0 0 1 1.712-.703l3.99 3.991a1 1 0 0 1 .001 1.424z"}),
    ],
    "flower": [
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
        (_Path, {"d": "M12 16.5A4.5 4.5 0 1 1 7.5 12 4.5 4.5 0 1 1 12 7.5a4.5 4.5 0 1 1 4.5 4.5 4.5 4.5 0 1 1-4.5 4.5"}),
        (_Path, {"d": "M12 7.5V9"}),
        (_Path, {"d": "M7.5 12H9"}),
        (_Path, {"d": "M16.5 12H15"}),
        (_Path, {"d": "M12 16.5V15"}),
        (_Path, {"d": "m8 8 1.88 1.88"}),
        (_Path, {"d": "M14.12 9.88 16 8"}),
        (_Path, {"d": "m8 16 1.88-1.88"}),
        (_Path, {"d": "M14.12 14.12 16 16"}),
    ],
    "flower-2": [
        (_Path, {"d": "M12 5a3 3 0 1 1 3 3m-3-3a3 3 0 1 0-3 3m3-3v1M9 8a3 3 0 1 0 3 3M9 8h1m5 0a3 3 0 1 1-3 3m3-3h-1m-2 3v-1"}),
        (_Circle, {"cx": 12, "cy": 8, "r": 2}),
        (_Path, {"d": "M12 10v12"}),
        (_Path, {"d": "M12 22c4.2 0 7-1.667 7-5-4.2 0-7 1.667-7 5"}),
        (_Path, {"d": "M12 22c-4.2 0-7-1.667-7-5 4.2 0 7 1.667 7 5"}),
    ],
    "focus": [
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
    ],
    "fold-horizontal": [
        (_Path, {"d": "M12 10V8"}),
        (_Path, {"d": "M12 16v-2"}),
        (_Path, {"d": "M12 22v-2"}),
        (_Path, {"d": "M12 4V2"}),
        (_Path, {"d": "M16 12h6"}),
        (_Path, {"d": "m19 15-3-3 3-3"}),
        (_Path, {"d": "M2 12h6"}),
        (_Path, {"d": "m5 15 3-3-3-3"}),
    ],
    "fold-vertical": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M12 22v-6"}),
        (_Path, {"d": "M12 8V2"}),
        (_Path, {"d": "m15 19-3-3-3 3"}),
        (_Path, {"d": "m15 5-3 3-3-3"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
    ],
    "folder": [
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
    ],
    "folder-archive": [
        (_Circle, {"cx": 15, "cy": 19, "r": 2}),
        (_Path, {"d": "M20.9 19.8A2 2 0 0 0 22 18V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h5.1"}),
        (_Path, {"d": "M15 11v-1"}),
        (_Path, {"d": "M15 17v-2"}),
    ],
    "folder-arrow-down": [
        (_Path, {"d": "m9 13.5 3 3m0 0 3-3m-3 3v-6m1.06-4.19-2.12-2.12a1.5 1.5 0 0 0-1.061-.44H4.5A2.25 2.25 0 0 0 2.25 6v12a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 21.75 18V9a2.25 2.25 0 0 0-2.25-2.25h-5.379a1.5 1.5 0 0 1-1.06-.44Z"}),
    ],
    "folder-bookmark": [
        (_Path, {"d": "M12 6v7.751a.25.25 0 0 0 .407.195l2.28-1.834a.5.5 0 0 1 .627 0l2.28 1.834a.25.25 0 0 0 .406-.195V6"}),
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2z"}),
    ],
    "folder-check": [
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
        (_Path, {"d": "m9 13 2 2 4-4"}),
    ],
    "folder-clock": [
        (_Path, {"d": "M17 15.5v1.7l1 .625"}),
        (_Path, {"d": "M8.512 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v1.516"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 5}),
    ],
    "folder-closed": [
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
        (_Path, {"d": "M2 10h20"}),
    ],
    "folder-code": [
        (_Path, {"d": "M10 10.5 8 13l2 2.5"}),
        (_Path, {"d": "m14 10.5 2 2.5-2 2.5"}),
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2z"}),
    ],
    "folder-cog": [
        (_Path, {"d": "M10.3 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.98a2 2 0 0 1 1.69.9l.66 1.2A2 2 0 0 0 12 6h8a2 2 0 0 1 2 2v3.3"}),
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.228 16.852-.923-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "m20.772 16.852.924-.383"}),
        (_Path, {"d": "m20.772 19.148.924.383"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "folder-cog-2": [
        (_Path, {"d": "M10.3 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.98a2 2 0 0 1 1.69.9l.66 1.2A2 2 0 0 0 12 6h8a2 2 0 0 1 2 2v3.3"}),
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.228 16.852-.923-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "m20.772 16.852.924-.383"}),
        (_Path, {"d": "m20.772 19.148.924.383"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "folder-dot": [
        (_Path, {"d": "M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.93a2 2 0 0 1-1.66-.9l-.82-1.2A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13c0 1.1.9 2 2 2"}),
        (_Circle, {"cx": 12, "cy": 13, "r": 1}),
    ],
    "folder-down": [
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
        (_Path, {"d": "M12 10v6"}),
        (_Path, {"d": "m15 13-3 3-3-3"}),
    ],
    "folder-edit": [
        (_Path, {"d": "M2 11.5V5a2 2 0 0 1 2-2h3.9c.7 0 1.3.3 1.7.9l.8 1.2c.4.6 1 .9 1.7.9H20a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9.5"}),
        (_Path, {"d": "M11.378 13.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
    ],
    "folder-git": [
        (_Circle, {"cx": 12, "cy": 13, "r": 2}),
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
        (_Path, {"d": "M14 13h3"}),
        (_Path, {"d": "M7 13h3"}),
    ],
    "folder-git-2": [
        (_Path, {"d": "M18 19a5 5 0 0 1-5-5v8"}),
        (_Path, {"d": "M9 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v5"}),
        (_Circle, {"cx": 13, "cy": 12, "r": 2}),
        (_Circle, {"cx": 20, "cy": 19, "r": 2}),
    ],
    "folder-heart": [
        (_Path, {"d": "M10.638 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v3.417"}),
        (_Path, {"d": "M14.62 18.8A2.25 2.25 0 1 1 18 15.836a2.25 2.25 0 1 1 3.38 2.966l-2.626 2.856a.998.998 0 0 1-1.507 0z"}),
    ],
    "folder-input": [
        (_Path, {"d": "M2 13h8"}),
        (_Path, {"d": "M2 9V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-1"}),
        (_Path, {"d": "m7 16 3-3-3-3"}),
    ],
    "folder-kanban": [
        (_Path, {"d": "M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.93a2 2 0 0 1-1.66-.9l-.82-1.2A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13c0 1.1.9 2 2 2"}),
        (_Path, {"d": "M8 10v4"}),
        (_Path, {"d": "M12 10v2"}),
        (_Path, {"d": "M16 10v6"}),
    ],
    "folder-key": [
        (_Path, {"d": "M13 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v1.36"}),
        (_Path, {"d": "M19 12v6"}),
        (_Path, {"d": "M19 14h2"}),
        (_Circle, {"cx": 19, "cy": 20, "r": 2}),
    ],
    "folder-lock": [
        (_Rect, {"width": 8, "height": 5, "x": 14, "y": 17, "rx": 1}),
        (_Path, {"d": "M10 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v2.5"}),
        (_Path, {"d": "M20 17v-2a2 2 0 1 0-4 0v2"}),
    ],
    "folder-minus": [
        (_Path, {"d": "M9 13h6"}),
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
    ],
    "folder-network": [
        (_Path, {"d": "M12 14v4"}),
        (_Path, {"d": "M17 4a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h2.5a1.5 1.5 0 0 1 1.2.6l.6.8a1.5 1.5 0 0 0 1.2.6z"}),
        (_Path, {"d": "M21 20h-7"}),
        (_Path, {"d": "M3 20h7"}),
        (_Circle, {"cx": 12, "cy": 20, "r": 2}),
    ],
    "folder-open": [
        (_Path, {"d": "m6 14 1.5-2.9A2 2 0 0 1 9.24 10H20a2 2 0 0 1 1.94 2.5l-1.54 6a2 2 0 0 1-1.95 1.5H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H18a2 2 0 0 1 2 2v2"}),
    ],
    "folder-open-dot": [
        (_Path, {"d": "m6 14 1.45-2.9A2 2 0 0 1 9.24 10H20a2 2 0 0 1 1.94 2.5l-1.55 6a2 2 0 0 1-1.94 1.5H4a2 2 0 0 1-2-2V5c0-1.1.9-2 2-2h3.93a2 2 0 0 1 1.66.9l.82 1.2a2 2 0 0 0 1.66.9H18a2 2 0 0 1 2 2v2"}),
        (_Circle, {"cx": 14, "cy": 15, "r": 1}),
    ],
    "folder-output": [
        (_Path, {"d": "M2 13h8"}),
        (_Path, {"d": "M2 7.37V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-1.796-1"}),
        (_Path, {"d": "m5 10-3 3 3 3"}),
    ],
    "folder-pen": [
        (_Path, {"d": "M2 11.5V5a2 2 0 0 1 2-2h3.9c.7 0 1.3.3 1.7.9l.8 1.2c.4.6 1 .9 1.7.9H20a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9.5"}),
        (_Path, {"d": "M11.378 13.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
    ],
    "folder-plus": [
        (_Path, {"d": "M12 10v6"}),
        (_Path, {"d": "M9 13h6"}),
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
    ],
    "folder-plus-corner": [
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M19 14v6"}),
        (_Path, {"d": "M22 11.354V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h9.354"}),
    ],
    "folder-root": [
        (_Path, {"d": "M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.93a2 2 0 0 1-1.66-.9l-.82-1.2A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13c0 1.1.9 2 2 2"}),
        (_Circle, {"cx": 12, "cy": 13, "r": 2}),
        (_Path, {"d": "M12 15v5"}),
    ],
    "folder-search": [
        (_Path, {"d": "M10.7 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v4.1"}),
        (_Path, {"d": "m21 21-1.9-1.9"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 3}),
    ],
    "folder-search-2": [
        (_Circle, {"cx": 11.5, "cy": 12.5, "r": 2.5}),
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
        (_Path, {"d": "M13.3 14.3 15 16"}),
    ],
    "folder-symlink": [
        (_Path, {"d": "M2 9.35V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h7"}),
        (_Path, {"d": "m8 16 3-3-3-3"}),
    ],
    "folder-sync": [
        (_Path, {"d": "M9 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v.5"}),
        (_Path, {"d": "M12 10v4h4"}),
        (_Path, {"d": "m12 14 1.535-1.605a5 5 0 0 1 8 1.5"}),
        (_Path, {"d": "M22 22v-4h-4"}),
        (_Path, {"d": "m22 18-1.535 1.605a5 5 0 0 1-8-1.5"}),
    ],
    "folder-tree": [
        (_Path, {"d": "M20 10a1 1 0 0 0 1-1V6a1 1 0 0 0-1-1h-2.5a1 1 0 0 1-.8-.4l-.9-1.2A1 1 0 0 0 15 3h-2a1 1 0 0 0-1 1v5a1 1 0 0 0 1 1Z"}),
        (_Path, {"d": "M20 21a1 1 0 0 0 1-1v-3a1 1 0 0 0-1-1h-2.9a1 1 0 0 1-.88-.55l-.42-.85a1 1 0 0 0-.92-.6H13a1 1 0 0 0-1 1v5a1 1 0 0 0 1 1Z"}),
        (_Path, {"d": "M3 5a2 2 0 0 0 2 2h3"}),
        (_Path, {"d": "M3 3v13a2 2 0 0 0 2 2h3"}),
    ],
    "folder-up": [
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
        (_Path, {"d": "M12 10v6"}),
        (_Path, {"d": "m9 13 3-3 3 3"}),
    ],
    "folder-user": [
        (_Path, {"d": "M10.254 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v1.255"}),
        (_Path, {"d": "M22 22a4 4 0 0 0-8 0"}),
        (_Circle, {"cx": 18, "cy": 15, "r": 3}),
    ],
    "folder-users": [
        (_Path, {"d": "M5.254 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v1.255"}),
        (_Circle, {"cx": 13, "cy": 15, "r": 3}),
        (_Path, {"d": "M17 22a4 4 0 0 0-8 0"}),
        (_Path, {"d": "M22 22a4 4 0 0 0-1.76-3.314 1 1 0 0 1-.14-1.543 3 3 0 0 0-.6-4.741"}),
    ],
    "folder-x": [
        (_Path, {"d": "M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"}),
        (_Path, {"d": "m9.5 10.5 5 5"}),
        (_Path, {"d": "m14.5 10.5-5 5"}),
    ],
    "folders": [
        (_Path, {"d": "M20 5a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h2.5a1.5 1.5 0 0 1 1.2.6l.6.8a1.5 1.5 0 0 0 1.2.6z"}),
        (_Path, {"d": "M3 8.268a2 2 0 0 0-1 1.738V19a2 2 0 0 0 2 2h11a2 2 0 0 0 1.732-1"}),
    ],
    "football": [
        (_Path, {"d": "m12 7.055-4.703 3.417-2.905-.944"}),
        (_Path, {"d": "m15.651 21.312 1.051-2.84-1.795-2.471 1.797-5.53L12 7.056V4"}),
        (_Path, {"d": "m16.702 18.472 3.026-.122"}),
        (_Path, {"d": "m16.704 10.472 2.905-.944.819-2.915"}),
        (_Path, {"d": "m19.609 9.528 2.376 1.877"}),
        (_Path, {"d": "m3.573 6.612.819 2.916-2.376 1.877"}),
        (_Path, {"d": "M7.297 10.472 9.094 16h5.813"}),
        (_Path, {"d": "m8.35 21.312-1.052-2.84-3.026-.122"}),
        (_Path, {"d": "m9.094 16-1.796 2.472"}),
        (_Path, {"d": "M9.48 2.32 12 4l2.52-1.68"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "football-helmet": [
        (_Path, {"d": "M11 13a3 3 0 0 1 3-3h6.577c.632 0 1.107-.582.906-1.181A10 10 0 1 0 4.797 18.936 3.63 3.63 0 0 0 11 16.368z"}),
        (_Path, {"d": "M11 14h9a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2 5 5 0 0 1-5-5v-3"}),
        (_Path, {"d": "M22 18H10.7"}),
        (_Path, {"d": "M7 14h.01"}),
    ],
    "footprints": [
        (_Path, {"d": "M4 16v-2.38C4 11.5 2.97 10.5 3 8c.03-2.72 1.49-6 4.5-6C9.37 2 10 3.8 10 5.5c0 3.11-2 5.66-2 8.68V16a2 2 0 1 1-4 0"}),
        (_Path, {"d": "M20 20v-2.38c0-2.12 1.03-3.12 1-5.62-.03-2.72-1.49-6-4.5-6C14.63 6 14 7.8 14 9.5c0 3.11 2 5.66 2 8.68V20a2 2 0 1 0 4 0"}),
        (_Path, {"d": "M16 17h4"}),
        (_Path, {"d": "M4 13h4"}),
    ],
    "fork-knife": [
        (_Path, {"d": "M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"}),
        (_Path, {"d": "M7 2v20"}),
        (_Path, {"d": "M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2zm0 0v7"}),
    ],
    "fork-knife-crossed": [
        (_Path, {"d": "m16 2-2.3 2.3a3 3 0 0 0 0 4.2l1.8 1.8a3 3 0 0 0 4.2 0L22 8"}),
        (_Path, {"d": "M15 15 3.3 3.3a4.2 4.2 0 0 0 0 6l7.3 7.3c.7.7 2 .7 2.8 0zm0 0 7 7"}),
        (_Path, {"d": "m2.1 21.8 6.4-6.3"}),
        (_Path, {"d": "m19 5-7 7"}),
    ],
    "forklift": [
        (_Path, {"d": "M12 12H5a2 2 0 0 0-2 2v5"}),
        (_Path, {"d": "M15 19h7"}),
        (_Path, {"d": "M16 19V2"}),
        (_Path, {"d": "M6 12V7a2 2 0 0 1 2-2h2.172a2 2 0 0 1 1.414.586l3.828 3.828A2 2 0 0 1 16 10.828"}),
        (_Path, {"d": "M7 19h4"}),
        (_Circle, {"cx": 13, "cy": 19, "r": 2}),
        (_Circle, {"cx": 5, "cy": 19, "r": 2}),
    ],
    "form": [
        (_Path, {"d": "M4 14h6"}),
        (_Path, {"d": "M4 2h10"}),
        (_Rect, {"x": 4, "y": 18, "width": 16, "height": 4, "rx": 1}),
        (_Rect, {"x": 4, "y": 6, "width": 16, "height": 4, "rx": 1}),
    ],
    "form-input": [
        (_Rect, {"width": 20, "height": 12, "x": 2, "y": 6, "rx": 2}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M17 12h.01"}),
        (_Path, {"d": "M7 12h.01"}),
    ],
    "forward": [
        (_Path, {"d": "m15 17 5-5-5-5"}),
        (_Path, {"d": "M4 18v-2a4 4 0 0 1 4-4h12"}),
    ],
    "frame": [
        (_Line, {"x1": 22, "x2": 2, "y1": 6, "y2": 6}),
        (_Line, {"x1": 22, "x2": 2, "y1": 18, "y2": 18}),
        (_Line, {"x1": 6, "x2": 6, "y1": 2, "y2": 22}),
        (_Line, {"x1": 18, "x2": 18, "y1": 2, "y2": 22}),
    ],
    "frown": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M9 10V9"}),
        (_Path, {"d": "M9 16a5 5 0 0 1 6 0"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "fuel": [
        (_Path, {"d": "M14 13h2a2 2 0 0 1 2 2v2a2 2 0 0 0 4 0v-6.998a2 2 0 0 0-.59-1.42L18 5"}),
        (_Path, {"d": "M14 21V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v16"}),
        (_Path, {"d": "M2 21h13"}),
        (_Path, {"d": "M3 9h11"}),
    ],
    "fullscreen": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Rect, {"width": 10, "height": 8, "x": 7, "y": 8, "rx": 1}),
    ],
    "function-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "M9 17c2 0 2.8-1 2.8-2.8V10c0-2 1-3.3 3.2-3"}),
        (_Path, {"d": "M9 11.2h5.7"}),
    ],
    "funnel": [
        (_Path, {"d": "M10 20a1 1 0 0 0 .553.895l2 1A1 1 0 0 0 14 21v-7a2 2 0 0 1 .517-1.341L21.74 4.67A1 1 0 0 0 21 3H3a1 1 0 0 0-.742 1.67l7.225 7.989A2 2 0 0 1 10 14z"}),
    ],
    "funnel-plus": [
        (_Path, {"d": "M13.354 3H3a1 1 0 0 0-.742 1.67l7.225 7.989A2 2 0 0 1 10 14v6a1 1 0 0 0 .553.895l2 1A1 1 0 0 0 14 21v-7a2 2 0 0 1 .517-1.341l1.218-1.348"}),
        (_Path, {"d": "M16 6h6"}),
        (_Path, {"d": "M19 3v6"}),
    ],
    "funnel-x": [
        (_Path, {"d": "M12.531 3H3a1 1 0 0 0-.742 1.67l7.225 7.989A2 2 0 0 1 10 14v6a1 1 0 0 0 .553.895l2 1A1 1 0 0 0 14 21v-7a2 2 0 0 1 .517-1.341l.427-.473"}),
        (_Path, {"d": "m16.5 3.5 5 5"}),
        (_Path, {"d": "m21.5 3.5-5 5"}),
    ],
    "galaxy": [
        (_Path, {"d": "M16.005 15.108a5.041 6.52 28.25 0 0-8.008-6.217 5.041 6.52 28.25 0 0 8.008 6.217A11.884 7.288-60.76 0 1 4.029 7.001"}),
        (_Path, {"d": "M17 21h.01"}),
        (_Path, {"d": "M7 3h.01"}),
        (_Path, {"d": "M7.997 8.891a11.885 7.288-60.756 0 1 11.977 8.107"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 1, "fill": "currentColor"}),
    ],
    "gallery-horizontal": [
        (_Path, {"d": "M2 3v18"}),
        (_Rect, {"width": 12, "height": 18, "x": 6, "y": 3, "rx": 2}),
        (_Path, {"d": "M22 3v18"}),
    ],
    "gallery-horizontal-end": [
        (_Path, {"d": "M2 7v10"}),
        (_Path, {"d": "M6 5v14"}),
        (_Rect, {"width": 12, "height": 18, "x": 10, "y": 3, "rx": 2}),
    ],
    "gallery-thumbnails": [
        (_Rect, {"width": 18, "height": 14, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M4 21h1"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M19 21h1"}),
    ],
    "gallery-vertical": [
        (_Path, {"d": "M3 2h18"}),
        (_Rect, {"width": 18, "height": 12, "x": 3, "y": 6, "rx": 2}),
        (_Path, {"d": "M3 22h18"}),
    ],
    "gallery-vertical-end": [
        (_Path, {"d": "M7 2h10"}),
        (_Path, {"d": "M5 6h14"}),
        (_Rect, {"width": 18, "height": 12, "x": 3, "y": 10, "rx": 2}),
    ],
    "gamepad": [
        (_Line, {"x1": 6, "x2": 10, "y1": 12, "y2": 12}),
        (_Line, {"x1": 8, "x2": 8, "y1": 10, "y2": 14}),
        (_Line, {"x1": 15, "x2": 15.01, "y1": 13, "y2": 13}),
        (_Line, {"x1": 18, "x2": 18.01, "y1": 11, "y2": 11}),
        (_Rect, {"width": 20, "height": 12, "x": 2, "y": 6, "rx": 2}),
    ],
    "gamepad-2": [
        (_Line, {"x1": 6, "x2": 10, "y1": 11, "y2": 11}),
        (_Line, {"x1": 8, "x2": 8, "y1": 9, "y2": 13}),
        (_Line, {"x1": 15, "x2": 15.01, "y1": 12, "y2": 12}),
        (_Line, {"x1": 18, "x2": 18.01, "y1": 10, "y2": 10}),
        (_Path, {"d": "M17.32 5H6.68a4 4 0 0 0-3.978 3.59l-.017.152C2.604 9.416 2 14.456 2 16a3 3 0 0 0 3 3c1 0 1.5-.5 2-1l1.414-1.414A2 2 0 0 1 9.828 16h4.344a2 2 0 0 1 1.414.586L17 18c.5.5 1 1 2 1a3 3 0 0 0 3-3c0-1.545-.604-6.584-.685-7.258q-.01-.075-.017-.151A4 4 0 0 0 17.32 5"}),
    ],
    "gamepad-directional": [
        (_Path, {"d": "M11.146 15.854a1.207 1.207 0 0 1 1.708 0l1.56 1.56A2 2 0 0 1 15 18.828V21a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1v-2.172a2 2 0 0 1 .586-1.414z"}),
        (_Path, {"d": "M18.828 15a2 2 0 0 1-1.414-.586l-1.56-1.56a1.207 1.207 0 0 1 0-1.708l1.56-1.56A2 2 0 0 1 18.828 9H21a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1z"}),
        (_Path, {"d": "M6.586 14.414A2 2 0 0 1 5.172 15H3a1 1 0 0 1-1-1v-4a1 1 0 0 1 1-1h2.172a2 2 0 0 1 1.414.586l1.56 1.56a1.207 1.207 0 0 1 0 1.708z"}),
        (_Path, {"d": "M9 3a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2.172a2 2 0 0 1-.586 1.414l-1.56 1.56a1.207 1.207 0 0 1-1.708 0l-1.56-1.56A2 2 0 0 1 9 5.172z"}),
    ],
    "gantt-chart": [
        (_Path, {"d": "M6 5h12"}),
        (_Path, {"d": "M4 12h10"}),
        (_Path, {"d": "M12 19h8"}),
    ],
    "gantt-chart-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 8h7"}),
        (_Path, {"d": "M8 12h6"}),
        (_Path, {"d": "M11 16h5"}),
    ],
    "gap-horizontal": [
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M21 3h-3a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3"}),
        (_Path, {"d": "M3 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H3"}),
    ],
    "gap-vertical": [
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M8 12h2"}),
        (_Path, {"d": "M14 12h2"}),
        (_Path, {"d": "M20 12h2"}),
        (_Path, {"d": "M3 21v-3a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v3"}),
        (_Path, {"d": "M3 3v3a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V3"}),
    ],
    "gauge": [
        (_Path, {"d": "m12 14 4-4"}),
        (_Path, {"d": "M3.34 19a10 10 0 1 1 17.32 0"}),
    ],
    "gauge-circle": [
        (_Path, {"d": "M15.6 2.7a10 10 0 1 0 5.7 5.7"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
        (_Path, {"d": "M13.4 10.6 19 5"}),
    ],
    "gavel": [
        (_Path, {"d": "m14 13-8.381 8.38a1 1 0 0 1-3.001-3l8.384-8.381"}),
        (_Path, {"d": "m16 16 6-6"}),
        (_Path, {"d": "m21.5 10.5-8-8"}),
        (_Path, {"d": "m8 8 6-6"}),
        (_Path, {"d": "m8.5 7.5 8 8"}),
    ],
    "gem": [
        (_Path, {"d": "M10.5 3 8 9l4 13 4-13-2.5-6"}),
        (_Path, {"d": "M17 3a2 2 0 0 1 1.6.8l3 4a2 2 0 0 1 .013 2.382l-7.99 10.986a2 2 0 0 1-3.247 0l-7.99-10.986A2 2 0 0 1 2.4 7.8l2.998-3.997A2 2 0 0 1 7 3z"}),
        (_Path, {"d": "M2 9h20"}),
    ],
    "georgian-lari": [
        (_Path, {"d": "M10 10V3"}),
        (_Path, {"d": "M14 10V3"}),
        (_Path, {"d": "M19 13a7 7 0 1 0-7 7"}),
        (_Path, {"d": "M5 20h14"}),
    ],
    "germ": [
        (_Path, {"d": "m11 2 .925 1.848"}),
        (_Path, {"d": "M13 15h.01"}),
        (_Path, {"d": "m16 21-1-2.472"}),
        (_Path, {"d": "m19 2-1 1.804"}),
        (_Path, {"d": "m2 19 2.746-1.373"}),
        (_Path, {"d": "m22 16-2.474-2.13"}),
        (_Path, {"d": "m22 5-1.804 1"}),
        (_Path, {"d": "m3 10 2 2"}),
        (_Path, {"d": "M9 16h.01"}),
        (_Path, {"d": "M9 20v2"}),
        (_Path, {"d": "M9.33 7.035c-.51 1.478-1.786 2.93-3.09 3.794A5 5 0 0 0 9 20a12.1 12.1 0 0 0 11.902-9.916A6 6 0 0 0 9.33 7.035"}),
        (_Circle, {"cx": 15, "cy": 9, "r": 2}),
    ],
    "germ-off": [
        (_Path, {"d": "m11 2 .925 1.848"}),
        (_Path, {"d": "M13 15h.01"}),
        (_Path, {"d": "M13.424 7.768a2 2 0 1 1 2.808 2.808"}),
        (_Path, {"d": "m16 21-1-2.472"}),
        (_Path, {"d": "M16.988 16.988A12 12 0 0 1 9 20a5 5 0 0 1-2.759-9.171 8.8 8.8 0 0 0 2.307-2.28"}),
        (_Path, {"d": "m19 2-1 1.804"}),
        (_Path, {"d": "m2 19 2.746-1.373"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "m22 16-2.474-2.13a12 12 0 0 0 1.376-3.786 6 6 0 0 0-10.313-5.151"}),
        (_Path, {"d": "m22 5-1.804 1"}),
        (_Path, {"d": "m3 10 2 2"}),
        (_Path, {"d": "M9 16h.01"}),
        (_Path, {"d": "M9 20v2"}),
    ],
    "ghost": [
        (_Path, {"d": "M15 10v1"}),
        (_Path, {"d": "M7.528 20.472a1.6 1.6 0 0 1 2.277 0l1.057 1.056a1.6 1.6 0 0 0 2.276 0l1.057-1.056a1.6 1.6 0 0 1 2.277 0l1.114 1.114a1.4 1.4 0 0 0 2.414-1V10a8 8 0 0 0-16 0v10.586a1.4 1.4 0 0 0 2.414 1z"}),
        (_Path, {"d": "M9 10v1"}),
    ],
    "gif": [
        (_Path, {"d": "M12.75 8.25v7.5m6-7.5h-3V12m0 0v3.75m0-3.75H18M9.75 9.348c-1.03-1.464-2.698-1.464-3.728 0-1.03 1.465-1.03 3.84 0 5.304 1.03 1.464 2.699 1.464 3.728 0V12h-1.5M4.5 19.5h15a2.25 2.25 0 0 0 2.25-2.25V6.75A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25v10.5A2.25 2.25 0 0 0 4.5 19.5Z"}),
    ],
    "gift": [
        (_Path, {"d": "M12 7v14"}),
        (_Path, {"d": "M20 11v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8"}),
        (_Path, {"d": "M7.5 7a1 1 0 0 1 0-5A4.8 8 0 0 1 12 7a4.8 8 0 0 1 4.5-5 1 1 0 0 1 0 5"}),
        (_Rect, {"x": 3, "y": 7, "width": 18, "height": 4, "rx": 1}),
    ],
    "gift-top": [
        (_Path, {"d": "M12 3.75v16.5M2.25 12h19.5M6.375 17.25a4.875 4.875 0 0 0 4.875-4.875V12m6.375 5.25a4.875 4.875 0 0 1-4.875-4.875V12m-9 8.25h16.5a1.5 1.5 0 0 0 1.5-1.5V5.25a1.5 1.5 0 0 0-1.5-1.5H3.75a1.5 1.5 0 0 0-1.5 1.5v13.5a1.5 1.5 0 0 0 1.5 1.5Zm12.621-9.44c-1.409 1.41-4.242 1.061-4.242 1.061s-.349-2.833 1.06-4.242a2.25 2.25 0 0 1 3.182 3.182ZM10.773 7.63c1.409 1.409 1.06 4.242 1.06 4.242S9 12.22 7.592 10.811a2.25 2.25 0 1 1 3.182-3.182Z"}),
    ],
    "git-branch": [
        (_Path, {"d": "M15 6a9 9 0 0 0-9 9V3"}),
        (_Circle, {"cx": 18, "cy": 6, "r": 3}),
        (_Circle, {"cx": 6, "cy": 18, "r": 3}),
    ],
    "git-branch-minus": [
        (_Path, {"d": "M15 6a9 9 0 0 0-9 9V3"}),
        (_Path, {"d": "M21 18h-6"}),
        (_Circle, {"cx": 18, "cy": 6, "r": 3}),
        (_Circle, {"cx": 6, "cy": 18, "r": 3}),
    ],
    "git-branch-plus": [
        (_Path, {"d": "M6 3v12"}),
        (_Path, {"d": "M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6"}),
        (_Path, {"d": "M6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6"}),
        (_Path, {"d": "M15 6a9 9 0 0 0-9 9"}),
        (_Path, {"d": "M18 15v6"}),
        (_Path, {"d": "M21 18h-6"}),
    ],
    "git-commit": [
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
        (_Line, {"x1": 3, "x2": 9, "y1": 12, "y2": 12}),
        (_Line, {"x1": 15, "x2": 21, "y1": 12, "y2": 12}),
    ],
    "git-commit-horizontal": [
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
        (_Line, {"x1": 3, "x2": 9, "y1": 12, "y2": 12}),
        (_Line, {"x1": 15, "x2": 21, "y1": 12, "y2": 12}),
    ],
    "git-commit-vertical": [
        (_Path, {"d": "M12 3v6"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
        (_Path, {"d": "M12 15v6"}),
    ],
    "git-compare": [
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Circle, {"cx": 6, "cy": 6, "r": 3}),
        (_Path, {"d": "M13 6h3a2 2 0 0 1 2 2v7"}),
        (_Path, {"d": "M11 18H8a2 2 0 0 1-2-2V9"}),
    ],
    "git-compare-arrows": [
        (_Circle, {"cx": 5, "cy": 6, "r": 3}),
        (_Path, {"d": "M12 6h5a2 2 0 0 1 2 2v7"}),
        (_Path, {"d": "m15 9-3-3 3-3"}),
        (_Circle, {"cx": 19, "cy": 18, "r": 3}),
        (_Path, {"d": "M12 18H7a2 2 0 0 1-2-2V9"}),
        (_Path, {"d": "m9 15 3 3-3 3"}),
    ],
    "git-fork": [
        (_Circle, {"cx": 12, "cy": 18, "r": 3}),
        (_Circle, {"cx": 6, "cy": 6, "r": 3}),
        (_Circle, {"cx": 18, "cy": 6, "r": 3}),
        (_Path, {"d": "M18 9v2c0 .6-.4 1-1 1H7c-.6 0-1-.4-1-1V9"}),
        (_Path, {"d": "M12 12v3"}),
    ],
    "git-graph": [
        (_Circle, {"cx": 5, "cy": 6, "r": 3}),
        (_Path, {"d": "M5 9v6"}),
        (_Circle, {"cx": 5, "cy": 18, "r": 3}),
        (_Path, {"d": "M12 3v18"}),
        (_Circle, {"cx": 19, "cy": 6, "r": 3}),
        (_Path, {"d": "M16 15.7A9 9 0 0 0 19 9"}),
    ],
    "git-merge": [
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Circle, {"cx": 6, "cy": 6, "r": 3}),
        (_Path, {"d": "M6 21V9a9 9 0 0 0 9 9"}),
    ],
    "git-merge-conflict": [
        (_Path, {"d": "M12 6h4a2 2 0 0 1 2 2v7"}),
        (_Path, {"d": "M6 12v9"}),
        (_Path, {"d": "m8.5 3.5-5 5"}),
        (_Path, {"d": "m8.5 8.5-5-5"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "git-pull-request": [
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Circle, {"cx": 6, "cy": 6, "r": 3}),
        (_Path, {"d": "M13 6h3a2 2 0 0 1 2 2v7"}),
        (_Line, {"x1": 6, "x2": 6, "y1": 9, "y2": 21}),
    ],
    "git-pull-request-arrow": [
        (_Circle, {"cx": 5, "cy": 6, "r": 3}),
        (_Path, {"d": "M5 9v12"}),
        (_Circle, {"cx": 19, "cy": 18, "r": 3}),
        (_Path, {"d": "m15 9-3-3 3-3"}),
        (_Path, {"d": "M12 6h5a2 2 0 0 1 2 2v7"}),
    ],
    "git-pull-request-closed": [
        (_Path, {"d": "m15.5 3.5 5 5"}),
        (_Path, {"d": "m15.5 8.5 5-5"}),
        (_Path, {"d": "M18 11.62V15"}),
        (_Path, {"d": "M6 9v12"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Circle, {"cx": 6, "cy": 6, "r": 3}),
    ],
    "git-pull-request-create": [
        (_Circle, {"cx": 6, "cy": 6, "r": 3}),
        (_Path, {"d": "M6 9v12"}),
        (_Path, {"d": "M13 6h3a2 2 0 0 1 2 2v3"}),
        (_Path, {"d": "M18 15v6"}),
        (_Path, {"d": "M21 18h-6"}),
    ],
    "git-pull-request-create-arrow": [
        (_Circle, {"cx": 5, "cy": 6, "r": 3}),
        (_Path, {"d": "M5 9v12"}),
        (_Path, {"d": "m15 9-3-3 3-3"}),
        (_Path, {"d": "M12 6h5a2 2 0 0 1 2 2v3"}),
        (_Path, {"d": "M19 15v6"}),
        (_Path, {"d": "M22 18h-6"}),
    ],
    "git-pull-request-draft": [
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Circle, {"cx": 6, "cy": 6, "r": 3}),
        (_Path, {"d": "M18 6V5"}),
        (_Path, {"d": "M18 11v-1"}),
        (_Line, {"x1": 6, "x2": 6, "y1": 9, "y2": 21}),
    ],
    "glass-water": [
        (_Path, {"d": "M5.116 4.104A1 1 0 0 1 6.11 3h11.78a1 1 0 0 1 .994 1.105L17.19 20.21A2 2 0 0 1 15.2 22H8.8a2 2 0 0 1-2-1.79z"}),
        (_Path, {"d": "M6 12a5 5 0 0 1 6 0 5 5 0 0 0 6 0"}),
    ],
    "glasses": [
        (_Circle, {"cx": 6, "cy": 15, "r": 4}),
        (_Circle, {"cx": 18, "cy": 15, "r": 4}),
        (_Path, {"d": "M14 15a2 2 0 0 0-2-2 2 2 0 0 0-2 2"}),
        (_Path, {"d": "M2.5 13 5 7c.7-1.3 1.4-2 3-2"}),
        (_Path, {"d": "M21.5 13 19 7c-.7-1.3-1.5-2-3-2"}),
    ],
    "globe": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"}),
        (_Path, {"d": "M2 12h20"}),
    ],
    "globe-2": [
        (_Path, {"d": "M21.54 15H17a2 2 0 0 0-2 2v4.54"}),
        (_Path, {"d": "M7 3.34V5a3 3 0 0 0 3 3 2 2 0 0 1 2 2c0 1.1.9 2 2 2a2 2 0 0 0 2-2c0-1.1.9-2 2-2h3.17"}),
        (_Path, {"d": "M11 21.95V18a2 2 0 0 0-2-2 2 2 0 0 1-2-2v-1a2 2 0 0 0-2-2H2.05"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "globe-alt": [
        (_Path, {"d": "M12 21a9.004 9.004 0 0 0 8.716-6.747M12 21a9.004 9.004 0 0 1-8.716-6.747M12 21c2.485 0 4.5-4.03 4.5-9S14.485 3 12 3m0 18c-2.485 0-4.5-4.03-4.5-9S9.515 3 12 3m0 0a8.997 8.997 0 0 1 7.843 4.582M12 3a8.997 8.997 0 0 0-7.843 4.582m15.686 0A11.953 11.953 0 0 1 12 10.5c-2.998 0-5.74-1.1-7.843-2.918m15.686 0A8.959 8.959 0 0 1 21 12c0 .778-.099 1.533-.284 2.253m0 0A17.919 17.919 0 0 1 12 16.5c-3.162 0-6.133-.815-8.716-2.247m0 0A9.015 9.015 0 0 1 3 12c0-1.605.42-3.113 1.157-4.418"}),
    ],
    "globe-americas": [
        (_Path, {"d": "m6.115 5.19.319 1.913A6 6 0 0 0 8.11 10.36L9.75 12l-.387.775c-.217.433-.132.956.21 1.298l1.348 1.348c.21.21.329.497.329.795v1.089c0 .426.24.815.622 1.006l.153.076c.433.217.956.132 1.298-.21l.723-.723a8.7 8.7 0 0 0 2.288-4.042 1.087 1.087 0 0 0-.358-1.099l-1.33-1.108c-.251-.21-.582-.299-.905-.245l-1.17.195a1.125 1.125 0 0 1-.98-.314l-.295-.295a1.125 1.125 0 0 1 0-1.591l.13-.132a1.125 1.125 0 0 1 1.3-.21l.603.302a.809.809 0 0 0 1.086-1.086L14.25 7.5l1.256-.837a4.5 4.5 0 0 0 1.528-1.732l.146-.292M6.115 5.19A9 9 0 1 0 17.18 4.64M6.115 5.19A8.965 8.965 0 0 1 12 3c1.929 0 3.716.607 5.18 1.64"}),
    ],
    "globe-asia-australia": [
        (_Path, {"d": "M12.75 3.03v.568c0 .334.148.65.405.864l1.068.89c.442.369.535 1.01.216 1.49l-.51.766a2.25 2.25 0 0 1-1.161.886l-.143.048a1.107 1.107 0 0 0-.57 1.664c.369.555.169 1.307-.427 1.605L9 13.125l.423 1.059a.956.956 0 0 1-1.652.928l-.679-.906a1.125 1.125 0 0 0-1.906.172L4.5 15.75l-.612.153M12.75 3.031a9 9 0 0 0-8.862 12.872M12.75 3.031a9 9 0 0 1 6.69 14.036m0 0-.177-.529A2.25 2.25 0 0 0 17.128 15H16.5l-.324-.324a1.453 1.453 0 0 0-2.328.377l-.036.073a1.586 1.586 0 0 1-.982.816l-.99.282c-.55.157-.894.702-.8 1.267l.073.438c.08.474.49.821.97.821.846 0 1.598.542 1.865 1.345l.215.643m5.276-3.67a9.012 9.012 0 0 1-5.276 3.67m0 0a9 9 0 0 1-10.275-4.835M15.75 9c0 .896-.393 1.7-1.016 2.25"}),
    ],
    "globe-ban": [
        (_Path, {"d": "M12 22a14.48 14.48 0 0 1-4.008-10C7.993 9.136 9 5.258 11 2.05A10 10 0 0 0 12 22"}),
        (_Path, {"d": "m15.172 3.172 5.656 5.656"}),
        (_Path, {"d": "M15.86 14a14.5 14.5 0 0 1-3.859 8 10 10 0 0 0 9.949-9"}),
        (_Path, {"d": "M2 12h10.5"}),
        (_Circle, {"cx": 18, "cy": 6, "r": 4}),
    ],
    "globe-check": [
        (_Path, {"d": "m15 6 2 2 4-4"}),
        (_Path, {"d": "M2 12h20A10 10 0 1 1 12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 4-10"}),
    ],
    "globe-clock": [
        (_Path, {"d": "M15.5 15.758A14.5 14.5 0 0 1 12.001 22 10 10 0 0 1 9.5 2.316"}),
        (_Path, {"d": "M17 5.5v1.7l1 .625"}),
        (_Path, {"d": "M2 12h7.5"}),
        (_Path, {"d": "M21.678 14.5a10 10 0 0 1-9.677 7.5 14.48 14.48 0 0 1-4.009-10 16 16 0 0 1 .307-3"}),
        (_Circle, {"cx": 17, "cy": 7, "r": 5}),
    ],
    "globe-code": [
        (_Path, {"d": "M15.5 10 13 7.5 15.5 5"}),
        (_Path, {"d": "M15.861 14A14.5 14.5 0 0 1 12 22a14.48 14.48 0 0 1 0-20 10 10 0 1 0 9.888 11.5"}),
        (_Path, {"d": "M19.5 5 22 7.5 19.5 10"}),
        (_Path, {"d": "M2 12h8.5"}),
    ],
    "globe-europe-africa": [
        (_Path, {"d": "m20.893 13.393-1.135-1.135a2.252 2.252 0 0 1-.421-.585l-1.08-2.16a.414.414 0 0 0-.663-.107.827.827 0 0 1-.812.21l-1.273-.363a.89.89 0 0 0-.738 1.595l.587.39c.59.395.674 1.23.172 1.732l-.2.2c-.212.212-.33.498-.33.796v.41c0 .409-.11.809-.32 1.158l-1.315 2.191a2.11 2.11 0 0 1-1.81 1.025 1.055 1.055 0 0 1-1.055-1.055v-1.172c0-.92-.56-1.747-1.414-2.089l-.655-.261a2.25 2.25 0 0 1-1.383-2.46l.007-.042a2.25 2.25 0 0 1 .29-.787l.09-.15a2.25 2.25 0 0 1 2.37-1.048l1.178.236a1.125 1.125 0 0 0 1.302-.795l.208-.73a1.125 1.125 0 0 0-.578-1.315l-.665-.332-.091.091a2.25 2.25 0 0 1-1.591.659h-.18c-.249 0-.487.1-.662.274a.931.931 0 0 1-1.458-1.137l1.411-2.353a2.25 2.25 0 0 0 .286-.76m11.928 9.869A9 9 0 0 0 8.965 3.525m11.928 9.868A9 9 0 1 1 8.965 3.525"}),
    ],
    "globe-lock": [
        (_Path, {"d": "M15.686 15A14.5 14.5 0 0 1 12 22a14.5 14.5 0 0 1 0-20 10 10 0 1 0 9.542 13"}),
        (_Path, {"d": "M2 12h8.5"}),
        (_Path, {"d": "M20 6V4a2 2 0 1 0-4 0v2"}),
        (_Rect, {"width": 8, "height": 5, "x": 14, "y": 6, "rx": 1}),
    ],
    "globe-off": [
        (_Path, {"d": "M10.114 4.462A14.5 14.5 0 0 1 12 2a10 10 0 0 1 9.313 13.643"}),
        (_Path, {"d": "M15.557 15.556A14.5 14.5 0 0 1 12 22 10 10 0 0 1 4.929 4.929"}),
        (_Path, {"d": "M15.892 10.234A14.5 14.5 0 0 0 12 2a10 10 0 0 0-3.643.687"}),
        (_Path, {"d": "M17.656 12H22"}),
        (_Path, {"d": "M19.071 19.071A10 10 0 0 1 12 22 14.5 14.5 0 0 1 8.44 8.45"}),
        (_Path, {"d": "M2 12h10"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "globe-plus": [
        (_Path, {"d": "M15.929 10.563A14.5 14.5 0 0 1 12 22a1 1 0 0 1 0-20 15 15 0 0 1 .68.768"}),
        (_Path, {"d": "M19 2v6"}),
        (_Path, {"d": "M21.92 10.734A10 10 0 0 1 12 22a14.5 14.5 0 0 1 0-20 10 10 0 0 1 1.266.08"}),
        (_Path, {"d": "M22 12H2"}),
        (_Path, {"d": "M22 5h-6"}),
    ],
    "globe-x": [
        (_Path, {"d": "m16 3 5 5"}),
        (_Path, {"d": "M2 12h20A10 10 0 1 1 12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 4-10"}),
        (_Path, {"d": "m21 3-5 5"}),
    ],
    "goal": [
        (_Path, {"d": "M12 13V2l8 4-8 4"}),
        (_Path, {"d": "M20.561 10.222a9 9 0 1 1-12.55-5.29"}),
        (_Path, {"d": "M8.002 9.997a5 5 0 1 0 8.9 2.02"}),
    ],
    "golf-ball": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M10 16h.01"}),
        (_Path, {"d": "M13 13h.01"}),
        (_Path, {"d": "M14 17h.01"}),
        (_Path, {"d": "M16 10h.01"}),
        (_Path, {"d": "M17 14h.01"}),
    ],
    "gpu": [
        (_Path, {"d": "M2 17h18a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2H2"}),
        (_Path, {"d": "M2 21V3"}),
        (_Path, {"d": "M7 17v3a1 1 0 0 0 1 1h5a1 1 0 0 0 1-1v-3"}),
        (_Circle, {"cx": 16, "cy": 11, "r": 2}),
        (_Circle, {"cx": 8, "cy": 11, "r": 2}),
    ],
    "grab": [
        (_Path, {"d": "M18 11.5V9a2 2 0 0 0-2-2 2 2 0 0 0-2 2v1.4"}),
        (_Path, {"d": "M14 10V8a2 2 0 0 0-2-2 2 2 0 0 0-2 2v2"}),
        (_Path, {"d": "M10 9.9V9a2 2 0 0 0-2-2 2 2 0 0 0-2 2v5"}),
        (_Path, {"d": "M6 14a2 2 0 0 0-2-2 2 2 0 0 0-2 2"}),
        (_Path, {"d": "M18 11a2 2 0 1 1 4 0v3a8 8 0 0 1-8 8h-4a8 8 0 0 1-8-8 2 2 0 1 1 4 0"}),
    ],
    "graduation-cap": [
        (_Path, {"d": "M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"}),
        (_Path, {"d": "M22 10v6"}),
        (_Path, {"d": "M6 12.5V16a6 3 0 0 0 12 0v-3.5"}),
    ],
    "grape": [
        (_Path, {"d": "M22 5V2l-5.89 5.89"}),
        (_Circle, {"cx": 16.6, "cy": 15.89, "r": 3}),
        (_Circle, {"cx": 8.11, "cy": 7.4, "r": 3}),
        (_Circle, {"cx": 12.35, "cy": 11.65, "r": 3}),
        (_Circle, {"cx": 13.91, "cy": 5.85, "r": 3}),
        (_Circle, {"cx": 18.15, "cy": 10.09, "r": 3}),
        (_Circle, {"cx": 6.56, "cy": 13.2, "r": 3}),
        (_Circle, {"cx": 10.8, "cy": 17.44, "r": 3}),
        (_Circle, {"cx": 5, "cy": 19, "r": 3}),
    ],
    "graph-hub": [
        (_Circle, {"cx": 12, "cy": 7, "r": 4}),
        (_Circle, {"cx": 4, "cy": 19, "r": 2}),
        (_Circle, {"cx": 12, "cy": 19, "r": 2}),
        (_Circle, {"cx": 20, "cy": 19, "r": 2}),
        (_Path, {"d": "M8 7a4 4 0 0 0-4 4v6"}),
        (_Path, {"d": "M12 11v6"}),
        (_Path, {"d": "M16 7a4 4 0 0 1 4 4v6"}),
    ],
    "graph-path": [
        (_Path, {"d": "m10.628 11.163 3.744 2.674"}),
        (_Path, {"d": "m16.895 13.21 2.21-4.42"}),
        (_Path, {"d": "m5.163 15.372 2.674-3.744"}),
        (_Circle, {"cx": 16, "cy": 15, "r": 2}),
        (_Circle, {"cx": 20, "cy": 7, "r": 2}),
        (_Circle, {"cx": 4, "cy": 17, "r": 2}),
        (_Circle, {"cx": 9, "cy": 10, "r": 2}),
    ],
    "graph-ring": [
        (_Path, {"d": "M17.006 19.241a8 8 0 0 1-10.011 0"}),
        (_Path, {"d": "M19.919 14.143a8 8 0 0 0-4.971-8.583"}),
        (_Path, {"d": "M4.081 14.143A8 8 0 0 1 9.052 5.56"}),
        (_Circle, {"cx": 12, "cy": 5.001, "r": 3}),
        (_Circle, {"cx": 19, "cy": 17, "r": 3}),
        (_Circle, {"cx": 5, "cy": 17, "r": 3}),
    ],
    "graph-star": [
        (_Path, {"d": "m12.342 9.316 1.764-3.527"}),
        (_Path, {"d": "m12.59 14.545 2.35 3.759"}),
        (_Path, {"d": "m13.982 12.332 4.03.447"}),
        (_Path, {"d": "M5.414 17.586 8.88 14.12"}),
        (_Path, {"d": "M9.025 9.742 5.317 5.505"}),
        (_Circle, {"cx": 11, "cy": 12, "r": 3}),
        (_Circle, {"cx": 15, "cy": 4, "r": 2}),
        (_Circle, {"cx": 16, "cy": 20, "r": 2}),
        (_Circle, {"cx": 20, "cy": 13, "r": 2}),
        (_Circle, {"cx": 4, "cy": 19, "r": 2}),
        (_Circle, {"cx": 4, "cy": 4, "r": 2}),
    ],
    "grid": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "grid-2-x-2": [
        (_Path, {"d": "M12 3v18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "grid-2-x-2-check": [
        (_Path, {"d": "M12 3v17a1 1 0 0 1-1 1H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1H3"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
    ],
    "grid-2-x-2-plus": [
        (_Path, {"d": "M12 3v17a1 1 0 0 1-1 1H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1H3"}),
        (_Path, {"d": "M16 19h6"}),
        (_Path, {"d": "M19 22v-6"}),
    ],
    "grid-2-x-2-x": [
        (_Path, {"d": "M12 3v17a1 1 0 0 1-1 1H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1H3"}),
        (_Path, {"d": "m16.5 16.5 5 5"}),
        (_Path, {"d": "m16.5 21.5 5-5"}),
    ],
    "grid-2x2": [
        (_Path, {"d": "M12 3v18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "grid-2x2-check": [
        (_Path, {"d": "M12 3v17a1 1 0 0 1-1 1H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1H3"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
    ],
    "grid-2x2-plus": [
        (_Path, {"d": "M12 3v17a1 1 0 0 1-1 1H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1H3"}),
        (_Path, {"d": "M16 19h6"}),
        (_Path, {"d": "M19 22v-6"}),
    ],
    "grid-2x2-x": [
        (_Path, {"d": "M12 3v17a1 1 0 0 1-1 1H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1H3"}),
        (_Path, {"d": "m16.5 16.5 5 5"}),
        (_Path, {"d": "m16.5 21.5 5-5"}),
    ],
    "grid-3-x-2": [
        (_Path, {"d": "M15 3v18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M9 3v18"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "grid-3-x-3": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "grid-3-x-3-off": [
        (_Path, {"d": "M15 9.344V3"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20.414 20.414A2 2 0 0 1 19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 .586-1.414"}),
        (_Path, {"d": "M20.656 15H21"}),
        (_Path, {"d": "M21 9h-6.344"}),
        (_Path, {"d": "M3 15h12v6"}),
        (_Path, {"d": "M3 9h6v12"}),
        (_Path, {"d": "M8.656 3H19a2 2 0 0 1 2 2v10.343"}),
        (_Path, {"d": "M9 3v.344"}),
    ],
    "grid-3x2": [
        (_Path, {"d": "M15 3v18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M9 3v18"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "grid-3x3": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "grid-3x3-off": [
        (_Path, {"d": "M15 9.344V3"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20.414 20.414A2 2 0 0 1 19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 .586-1.414"}),
        (_Path, {"d": "M20.656 15H21"}),
        (_Path, {"d": "M21 9h-6.344"}),
        (_Path, {"d": "M3 15h12v6"}),
        (_Path, {"d": "M3 9h6v12"}),
        (_Path, {"d": "M8.656 3H19a2 2 0 0 1 2 2v10.343"}),
        (_Path, {"d": "M9 3v.344"}),
    ],
    "grid-lines": [
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "grid-lines-horizontal": [
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M3 15h18"}),
    ],
    "grid-lines-vertical": [
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "grip": [
        (_Circle, {"cx": 12, "cy": 5, "r": 1}),
        (_Circle, {"cx": 19, "cy": 5, "r": 1}),
        (_Circle, {"cx": 5, "cy": 5, "r": 1}),
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Circle, {"cx": 19, "cy": 12, "r": 1}),
        (_Circle, {"cx": 5, "cy": 12, "r": 1}),
        (_Circle, {"cx": 12, "cy": 19, "r": 1}),
        (_Circle, {"cx": 19, "cy": 19, "r": 1}),
        (_Circle, {"cx": 5, "cy": 19, "r": 1}),
    ],
    "grip-horizontal": [
        (_Circle, {"cx": 12, "cy": 9, "r": 1}),
        (_Circle, {"cx": 19, "cy": 9, "r": 1}),
        (_Circle, {"cx": 5, "cy": 9, "r": 1}),
        (_Circle, {"cx": 12, "cy": 15, "r": 1}),
        (_Circle, {"cx": 19, "cy": 15, "r": 1}),
        (_Circle, {"cx": 5, "cy": 15, "r": 1}),
    ],
    "grip-vertical": [
        (_Circle, {"cx": 9, "cy": 12, "r": 1}),
        (_Circle, {"cx": 9, "cy": 5, "r": 1}),
        (_Circle, {"cx": 9, "cy": 19, "r": 1}),
        (_Circle, {"cx": 15, "cy": 12, "r": 1}),
        (_Circle, {"cx": 15, "cy": 5, "r": 1}),
        (_Circle, {"cx": 15, "cy": 19, "r": 1}),
    ],
    "groceries": [
        (_Path, {"d": "M10 15h4"}),
        (_Path, {"d": "M19.424 11.095a2.5 2.5 0 0 0 .471-2.309 2 2 0 0 0 .424-3.286 2 2 0 0 0-2.143-3.322 2 2 0 0 0-.676.502 2 2 0 0 0-3.287.424 2.5 2.5 0 0 0-3.189 2.06A3 3 0 0 0 12 11l4-4"}),
        (_Path, {"d": "M4 12.006A1 1 0 0 1 4.994 11H19a1 1 0 0 1 1 1v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"}),
        (_Path, {"d": "M7 11a4 4 0 0 1-4-4V5a1 1 0 0 1 1-1h2a4 4 0 0 1 3.584 2.222"}),
    ],
    "group": [
        (_Path, {"d": "M3 7V5c0-1.1.9-2 2-2h2"}),
        (_Path, {"d": "M17 3h2c1.1 0 2 .9 2 2v2"}),
        (_Path, {"d": "M21 17v2c0 1.1-.9 2-2 2h-2"}),
        (_Path, {"d": "M7 21H5c-1.1 0-2-.9-2-2v-2"}),
        (_Rect, {"width": 7, "height": 5, "x": 7, "y": 7, "rx": 1}),
        (_Rect, {"width": 7, "height": 5, "x": 10, "y": 12, "rx": 1}),
    ],
    "guitar": [
        (_Path, {"d": "m11.9 12.1 4.514-4.514"}),
        (_Path, {"d": "M20.1 2.3a1 1 0 0 0-1.4 0l-1.114 1.114A2 2 0 0 0 17 4.828v1.344a2 2 0 0 1-.586 1.414A2 2 0 0 1 17.828 7h1.344a2 2 0 0 0 1.414-.586L21.7 5.3a1 1 0 0 0 0-1.4z"}),
        (_Path, {"d": "m6 16 2 2"}),
        (_Path, {"d": "M8.23 9.85A3 3 0 0 1 11 8a5 5 0 0 1 5 5 3 3 0 0 1-1.85 2.77l-.92.38A2 2 0 0 0 12 18a4 4 0 0 1-4 4 6 6 0 0 1-6-6 4 4 0 0 1 4-4 2 2 0 0 0 1.85-1.23z"}),
    ],
    "guitar-electric": [
        (_Path, {"d": "m12.172 11.828 4.242-4.242"}),
        (_Path, {"d": "M16.414 7.586A2 2 0 0 0 17 6.172V5a2 2 0 0 1 1.177-1.823L20.59 2.09a1 1 0 0 1 1.32 1.32l-1.088 2.412A2 2 0 0 1 19 7h-1a2 2 0 0 0-1.586.586"}),
        (_Path, {"d": "m6 16 2 2"}),
        (_Path, {"d": "M8.23 9.85a3 3 0 0 1 1.28-1.454 1 1 0 0 1 1.496.815 4 4 0 0 0 3.783 3.783 1 1 0 0 1 .815 1.496 3 3 0 0 1-1.454 1.28l-.92.38A2 2 0 0 0 12 18a4 4 0 0 1-4 4 6 6 0 0 1-6-6 4 4 0 0 1 4-4 2 2 0 0 0 1.85-1.23z"}),
    ],
    "h1": [
        (_Path, {"d": "M2.243 4.493v7.5m0 0v7.502m0-7.501h10.5m0-7.5v7.5m0 0v7.501m4.501-8.627 2.25-1.5v10.126m0 0h-2.25m2.25 0h2.25"}),
    ],
    "h2": [
        (_Path, {"d": "M21.75 19.5H16.5v-1.609a2.25 2.25 0 0 1 1.244-2.012l2.89-1.445c.651-.326 1.116-.955 1.116-1.683 0-.498-.04-.987-.118-1.463-.135-.825-.835-1.422-1.668-1.489a15.202 15.202 0 0 0-3.464.12M2.243 4.492v7.5m0 0v7.502m0-7.501h10.5m0-7.5v7.5m0 0v7.501"}),
    ],
    "h3": [
        (_Path, {"d": "M20.905 14.626a4.52 4.52 0 0 1 .738 3.603c-.154.695-.794 1.143-1.504 1.208a15.194 15.194 0 0 1-3.639-.104m4.405-4.707a4.52 4.52 0 0 0 .738-3.603c-.154-.696-.794-1.144-1.504-1.209a15.19 15.19 0 0 0-3.639.104m4.405 4.708H18M2.243 4.493v7.5m0 0v7.502m0-7.501h10.5m0-7.5v7.5m0 0v7.501"}),
    ],
    "half-note": [
        (_Circle, {"cx": 12, "cy": 18, "r": 4}),
        (_Path, {"d": "M16 18V2"}),
    ],
    "ham": [
        (_Path, {"d": "M13.144 21.144A7.274 10.445 45 1 0 2.856 10.856"}),
        (_Path, {"d": "M13.144 21.144A7.274 4.365 45 0 0 2.856 10.856a7.274 4.365 45 0 0 10.288 10.288"}),
        (_Path, {"d": "M16.565 10.435 18.6 8.4a2.501 2.501 0 1 0 1.65-4.65 2.5 2.5 0 1 0-4.66 1.66l-2.024 2.025"}),
        (_Path, {"d": "m8.5 16.5-1-1"}),
    ],
    "hamburger": [
        (_Path, {"d": "M12 16H4a2 2 0 1 1 0-4h16a2 2 0 1 1 0 4h-4.25"}),
        (_Path, {"d": "M5 12a2 2 0 0 1-2-2 9 7 0 0 1 18 0 2 2 0 0 1-2 2"}),
        (_Path, {"d": "M5 16a2 2 0 0 0-2 2 3 3 0 0 0 3 3h12a3 3 0 0 0 3-3 2 2 0 0 0-2-2"}),
        (_Path, {"d": "m6.67 12 6.13 4.6a2 2 0 0 0 2.8-.4l3.15-4.2"}),
    ],
    "hammer": [
        (_Path, {"d": "m15 12-9.373 9.373a1 1 0 0 1-3.001-3L12 9"}),
        (_Path, {"d": "m18 15 4-4"}),
        (_Path, {"d": "m21.5 11.5-1.914-1.914A2 2 0 0 1 19 8.172v-.344a2 2 0 0 0-.586-1.414l-1.657-1.657A6 6 0 0 0 12.516 3H9l1.243 1.243A6 6 0 0 1 12 8.485V10l2 2h1.172a2 2 0 0 1 1.414.586L18.5 14.5"}),
    ],
    "hand": [
        (_Path, {"d": "M18 11V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2"}),
        (_Path, {"d": "M14 10V4a2 2 0 0 0-2-2 2 2 0 0 0-2 2v2"}),
        (_Path, {"d": "M10 10.5V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2v8"}),
        (_Path, {"d": "M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"}),
    ],
    "hand-coins": [
        (_Path, {"d": "M11 15h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 17"}),
        (_Path, {"d": "m7 21 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9"}),
        (_Path, {"d": "m2 16 6 6"}),
        (_Circle, {"cx": 16, "cy": 9, "r": 2.9}),
        (_Circle, {"cx": 6, "cy": 5, "r": 3}),
    ],
    "hand-fist": [
        (_Path, {"d": "M12.035 17.012a3 3 0 0 0-3-3l-.311-.002a.72.72 0 0 1-.505-1.229l1.195-1.195A2 2 0 0 1 10.828 11H12a2 2 0 0 0 0-4H9.243a3 3 0 0 0-2.122.879l-2.707 2.707A4.83 4.83 0 0 0 3 14a8 8 0 0 0 8 8h2a8 8 0 0 0 8-8V7a2 2 0 1 0-4 0v2a2 2 0 1 0 4 0"}),
        (_Path, {"d": "M13.888 9.662A2 2 0 0 0 17 8V5a2 2 0 1 0-4 0"}),
        (_Path, {"d": "M9 5a2 2 0 1 0-4 0v5"}),
        (_Path, {"d": "M9 7V4a2 2 0 1 1 4 0v3.268"}),
    ],
    "hand-grab": [
        (_Path, {"d": "M18 11.5V9a2 2 0 0 0-2-2 2 2 0 0 0-2 2v1.4"}),
        (_Path, {"d": "M14 10V8a2 2 0 0 0-2-2 2 2 0 0 0-2 2v2"}),
        (_Path, {"d": "M10 9.9V9a2 2 0 0 0-2-2 2 2 0 0 0-2 2v5"}),
        (_Path, {"d": "M6 14a2 2 0 0 0-2-2 2 2 0 0 0-2 2"}),
        (_Path, {"d": "M18 11a2 2 0 1 1 4 0v3a8 8 0 0 1-8 8h-4a8 8 0 0 1-8-8 2 2 0 1 1 4 0"}),
    ],
    "hand-heart": [
        (_Path, {"d": "M11 14h2a2 2 0 0 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 16"}),
        (_Path, {"d": "m14.45 13.39 5.05-4.694C20.196 8 21 6.85 21 5.75a2.75 2.75 0 0 0-4.797-1.837.276.276 0 0 1-.406 0A2.75 2.75 0 0 0 11 5.75c0 1.2.802 2.248 1.5 2.946L16 11.95"}),
        (_Path, {"d": "m2 15 6 6"}),
        (_Path, {"d": "m7 20 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a1 1 0 0 0-2.75-2.91"}),
    ],
    "hand-helping": [
        (_Path, {"d": "M11 12h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 14"}),
        (_Path, {"d": "m7 18 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9"}),
        (_Path, {"d": "m2 13 6 6"}),
    ],
    "hand-metal": [
        (_Path, {"d": "M18 12.5V10a2 2 0 0 0-2-2 2 2 0 0 0-2 2v1.4"}),
        (_Path, {"d": "M14 11V9a2 2 0 1 0-4 0v2"}),
        (_Path, {"d": "M10 10.5V5a2 2 0 1 0-4 0v9"}),
        (_Path, {"d": "m7 15-1.76-1.76a2 2 0 0 0-2.83 2.82l3.6 3.6C7.5 21.14 9.2 22 12 22h2a8 8 0 0 0 8-8V7a2 2 0 1 0-4 0v5"}),
    ],
    "hand-platter": [
        (_Path, {"d": "M12 3V2"}),
        (_Path, {"d": "m15.4 17.4 3.2-2.8a2 2 0 1 1 2.8 2.9l-3.6 3.3c-.7.8-1.7 1.2-2.8 1.2h-4c-1.1 0-2.1-.4-2.8-1.2l-1.302-1.464A1 1 0 0 0 6.151 19H5"}),
        (_Path, {"d": "M2 14h12a2 2 0 0 1 0 4h-2"}),
        (_Path, {"d": "M4 10h16"}),
        (_Path, {"d": "M5 10a7 7 0 0 1 14 0"}),
        (_Path, {"d": "M5 14v6a1 1 0 0 1-1 1H2"}),
    ],
    "hand-raised": [
        (_Path, {"d": "M10.05 4.575a1.575 1.575 0 1 0-3.15 0v3m3.15-3v-1.5a1.575 1.575 0 0 1 3.15 0v1.5m-3.15 0 .075 5.925m3.075.75V4.575m0 0a1.575 1.575 0 0 1 3.15 0V15M6.9 7.575a1.575 1.575 0 1 0-3.15 0v8.175a6.75 6.75 0 0 0 6.75 6.75h2.018a5.25 5.25 0 0 0 3.712-1.538l1.732-1.732a5.25 5.25 0 0 0 1.538-3.712l.003-2.024a.668.668 0 0 1 .198-.471 1.575 1.575 0 1 0-2.228-2.228 3.818 3.818 0 0 0-1.12 2.687M6.9 7.575V12m6.27 4.318A4.49 4.49 0 0 1 16.35 15m.002 0h-.002"}),
    ],
    "hand-thumb-down": [
        (_Path, {"d": "M7.498 15.25H4.372c-1.026 0-1.945-.694-2.054-1.715a12.137 12.137 0 0 1-.068-1.285c0-2.848.992-5.464 2.649-7.521C5.287 4.247 5.886 4 6.504 4h4.016a4.5 4.5 0 0 1 1.423.23l3.114 1.04a4.5 4.5 0 0 0 1.423.23h1.294M7.498 15.25c.618 0 .991.724.725 1.282A7.471 7.471 0 0 0 7.5 19.75 2.25 2.25 0 0 0 9.75 22a.75.75 0 0 0 .75-.75v-.633c0-.573.11-1.14.322-1.672.304-.76.93-1.33 1.653-1.715a9.04 9.04 0 0 0 2.86-2.4c.498-.634 1.226-1.08 2.032-1.08h.384m-10.253 1.5H9.7m8.075-9.75c.01.05.027.1.05.148.593 1.2.925 2.55.925 3.977 0 1.487-.36 2.89-.999 4.125m.023-8.25c-.076-.365.183-.75.575-.75h.908c.889 0 1.713.518 1.972 1.368.339 1.11.521 2.287.521 3.507 0 1.553-.295 3.036-.831 4.398-.306.774-1.086 1.227-1.918 1.227h-1.053c-.472 0-.745-.556-.5-.96a8.95 8.95 0 0 0 .303-.54"}),
    ],
    "hand-thumb-up": [
        (_Path, {"d": "M6.633 10.25c.806 0 1.533-.446 2.031-1.08a9.041 9.041 0 0 1 2.861-2.4c.723-.384 1.35-.956 1.653-1.715a4.498 4.498 0 0 0 .322-1.672V2.75a.75.75 0 0 1 .75-.75 2.25 2.25 0 0 1 2.25 2.25c0 1.152-.26 2.243-.723 3.218-.266.558.107 1.282.725 1.282m0 0h3.126c1.026 0 1.945.694 2.054 1.715.045.422.068.85.068 1.285a11.95 11.95 0 0 1-2.649 7.521c-.388.482-.987.729-1.605.729H13.48c-.483 0-.964-.078-1.423-.23l-3.114-1.04a4.501 4.501 0 0 0-1.423-.23H5.904m10.598-9.75H14.25M5.904 18.5c.083.205.173.405.27.602.197.4-.078.898-.523.898h-.908c-.889 0-1.713-.518-1.972-1.368a12 12 0 0 1-.521-3.507c0-1.553.295-3.036.831-4.398C3.387 9.953 4.167 9.5 5 9.5h1.053c.472 0 .745.556.5.96a8.958 8.958 0 0 0-1.302 4.665c0 1.194.232 2.333.654 3.375Z"}),
    ],
    "hand-truck": [
        (_Path, {"d": "m15.614 7.108-2.115-4.53a1 1 0 0 0-1.329-.484l-2.3 1.073a1 1 0 0 0-.484 1.33l4.783 10.247a1 1 0 0 0 1.329.483l5.925-2.765a1 1 0 0 0 .483-1.329l-2.245-4.81a1 1 0 0 0-1.329-.484l-6.831 3.188"}),
        (_Path, {"d": "M2 3.268a2 2 0 0 1 2.812.886l7 15a2 2 0 0 0 2.659.967L20 17.54"}),
        (_Circle, {"cx": 10, "cy": 20, "r": 2}),
    ],
    "handbag": [
        (_Path, {"d": "M2.048 18.566A2 2 0 0 0 4 21h16a2 2 0 0 0 1.952-2.434l-2-9A2 2 0 0 0 18 8H6a2 2 0 0 0-1.952 1.566z"}),
        (_Path, {"d": "M8 11V6a4 4 0 0 1 8 0v5"}),
    ],
    "handle-bottom-right": [
        (_Path, {"d": "M21 8 8 21"}),
        (_Path, {"d": "m21 15-6 6"}),
    ],
    "hands-folded": [
        (_Path, {"d": "M12 14V4a2 2 0 0 0-4 0v3c0 1.5-1 3-1 4v1c0 1-.667 1.667-1 2l-3.5 3.5"}),
        (_Path, {"d": "M12 4a2 2 0 0 1 4 0v3c0 1.5 1 3 1 4v1c0 1 .667 1.667 1 2l3.5 3.5"}),
        (_Path, {"d": "m17.5 21.5-4.328-4.328A4 4 0 0 1 12 14.343a4 4 0 0 1-1.172 2.829L6.5 21.5"}),
        (_Path, {"d": "m2 17 5 5"}),
        (_Path, {"d": "m22 17-5 5"}),
    ],
    "handshake": [
        (_Path, {"d": "m11 17 2 2a1 1 0 1 0 3-3"}),
        (_Path, {"d": "m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"}),
        (_Path, {"d": "m21 3 1 11h-2"}),
        (_Path, {"d": "M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"}),
        (_Path, {"d": "M3 4h8"}),
    ],
    "hard-drive": [
        (_Path, {"d": "M10 16h.01"}),
        (_Path, {"d": "M2.212 11.577a2 2 0 0 0-.212.896V18a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-5.527a2 2 0 0 0-.212-.896L18.55 5.11A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"}),
        (_Path, {"d": "M21.946 12.013H2.054"}),
        (_Path, {"d": "M6 16h.01"}),
    ],
    "hard-drive-download": [
        (_Path, {"d": "M10 18h.01"}),
        (_Path, {"d": "M12 2v8"}),
        (_Path, {"d": "m15 7-3 3-3-3"}),
        (_Path, {"d": "M6 18h.01"}),
        (_Rect, {"x": 2, "y": 14, "width": 20, "height": 8, "rx": 2}),
    ],
    "hard-drive-upload": [
        (_Path, {"d": "M10 18h.01"}),
        (_Path, {"d": "M12 2v8"}),
        (_Rect, {"x": 2, "y": 14, "width": 20, "height": 8, "rx": 2}),
        (_Path, {"d": "M6 18h.01"}),
        (_Path, {"d": "m15 5-3-3-3 3"}),
    ],
    "hard-hat": [
        (_Path, {"d": "M10 10V5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v5"}),
        (_Path, {"d": "M14 6a6 6 0 0 1 6 6v3"}),
        (_Path, {"d": "M4 15v-3a6 6 0 0 1 6-6"}),
        (_Rect, {"x": 2, "y": 15, "width": 20, "height": 4, "rx": 1}),
    ],
    "hash": [
        (_Line, {"x1": 4, "x2": 20, "y1": 9, "y2": 9}),
        (_Line, {"x1": 4, "x2": 20, "y1": 15, "y2": 15}),
        (_Line, {"x1": 10, "x2": 8, "y1": 3, "y2": 21}),
        (_Line, {"x1": 16, "x2": 14, "y1": 3, "y2": 21}),
    ],
    "hashtag": [
        (_Path, {"d": "M5.25 8.25h15m-16.5 7.5h15m-1.8-13.5-3.9 19.5m-2.1-19.5-3.9 19.5"}),
    ],
    "hat-glasses": [
        (_Path, {"d": "M14 18a2 2 0 0 0-4 0"}),
        (_Path, {"d": "m19 11-2.11-6.657a2 2 0 0 0-2.752-1.148l-1.276.61A2 2 0 0 1 12 4H8.5a2 2 0 0 0-1.925 1.456L5 11"}),
        (_Path, {"d": "M2 11h20"}),
        (_Circle, {"cx": 17, "cy": 18, "r": 3}),
        (_Circle, {"cx": 7, "cy": 18, "r": 3}),
    ],
    "haze": [
        (_Path, {"d": "m5.2 6.2 1.4 1.4"}),
        (_Path, {"d": "M2 13h2"}),
        (_Path, {"d": "M20 13h2"}),
        (_Path, {"d": "m17.4 7.6 1.4-1.4"}),
        (_Path, {"d": "M22 17H2"}),
        (_Path, {"d": "M22 21H2"}),
        (_Path, {"d": "M16 13a4 4 0 0 0-8 0"}),
        (_Path, {"d": "M12 5V2.5"}),
    ],
    "hd": [
        (_Path, {"d": "M10 12H6"}),
        (_Path, {"d": "M10 15V9"}),
        (_Path, {"d": "M14 14.5a.5.5 0 0 0 .5.5h1a2.5 2.5 0 0 0 2.5-2.5v-1A2.5 2.5 0 0 0 15.5 9h-1a.5.5 0 0 0-.5.5z"}),
        (_Path, {"d": "M6 15V9"}),
        (_Rect, {"x": 2, "y": 5, "width": 20, "height": 14, "rx": 2}),
    ],
    "hdmi-port": [
        (_Path, {"d": "M22 9a1 1 0 0 0-1-1H3a1 1 0 0 0-1 1v4a1 1 0 0 0 1 1h.5a2 2 0 0 1 1.6.8l.3.4A2 2 0 0 0 7 16h10a2 2 0 0 0 1.6-.8l.3-.4a2 2 0 0 1 1.6-.8h.5a1 1 0 0 0 1-1z"}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "heading": [
        (_Path, {"d": "M18 20V4"}),
        (_Path, {"d": "M6 12h12"}),
        (_Path, {"d": "M6 20V4"}),
    ],
    "heading-1": [
        (_Path, {"d": "M4 12h8"}),
        (_Path, {"d": "M4 18V6"}),
        (_Path, {"d": "M12 18V6"}),
        (_Path, {"d": "m17 12 3-2v8"}),
    ],
    "heading-2": [
        (_Path, {"d": "M4 12h8"}),
        (_Path, {"d": "M4 18V6"}),
        (_Path, {"d": "M12 18V6"}),
        (_Path, {"d": "M21 18h-4c0-4 4-3 4-6 0-1.5-2-2.5-4-1"}),
    ],
    "heading-3": [
        (_Path, {"d": "M4 12h8"}),
        (_Path, {"d": "M4 18V6"}),
        (_Path, {"d": "M12 18V6"}),
        (_Path, {"d": "M17.5 10.5c1.7-1 3.5 0 3.5 1.5a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M17 17.5c2 1.5 4 .3 4-1.5a2 2 0 0 0-2-2"}),
    ],
    "heading-4": [
        (_Path, {"d": "M12 18V6"}),
        (_Path, {"d": "M17 10v3a1 1 0 0 0 1 1h3"}),
        (_Path, {"d": "M21 10v8"}),
        (_Path, {"d": "M4 12h8"}),
        (_Path, {"d": "M4 18V6"}),
    ],
    "heading-5": [
        (_Path, {"d": "M4 12h8"}),
        (_Path, {"d": "M4 18V6"}),
        (_Path, {"d": "M12 18V6"}),
        (_Path, {"d": "M17 13v-3h4"}),
        (_Path, {"d": "M17 17.7c.4.2.8.3 1.3.3 1.5 0 2.7-1.1 2.7-2.5S19.8 13 18.3 13H17"}),
    ],
    "heading-6": [
        (_Path, {"d": "M4 12h8"}),
        (_Path, {"d": "M4 18V6"}),
        (_Path, {"d": "M12 18V6"}),
        (_Circle, {"cx": 19, "cy": 16, "r": 2}),
        (_Path, {"d": "M20 10c-2 2-3 3.5-3 6"}),
    ],
    "headphone-off": [
        (_Path, {"d": "M21 14h-1.343"}),
        (_Path, {"d": "M9.128 3.47A9 9 0 0 1 21 12v3.343"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20.414 20.414A2 2 0 0 1 19 21h-1a2 2 0 0 1-2-2v-3"}),
        (_Path, {"d": "M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 2.636-6.364"}),
    ],
    "headphones": [
        (_Path, {"d": "M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"}),
    ],
    "headset": [
        (_Path, {"d": "M3 11h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2zm0 0a9 9 0 1 1 18 0m0 0v5a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2z"}),
        (_Path, {"d": "M21 16v2a4 4 0 0 1-4 4h-5"}),
    ],
    "heart": [
        (_Path, {"d": "M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"}),
    ],
    "heart-crack": [
        (_Path, {"d": "M12.409 5.824c-.702.792-1.15 1.496-1.415 2.166l2.153 2.156a.5.5 0 0 1 0 .707l-2.293 2.293a.5.5 0 0 0 0 .707L12 15"}),
        (_Path, {"d": "M13.508 20.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5a5.5 5.5 0 0 1 9.591-3.677.6.6 0 0 0 .818.001A5.5 5.5 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5z"}),
    ],
    "heart-handshake": [
        (_Path, {"d": "M19.414 14.414C21 12.828 22 11.5 22 9.5a5.5 5.5 0 0 0-9.591-3.676.6.6 0 0 1-.818.001A5.5 5.5 0 0 0 2 9.5c0 2.3 1.5 4 3 5.5l5.535 5.362a2 2 0 0 0 2.879.052 2.12 2.12 0 0 0-.004-3 2.124 2.124 0 1 0 3-3 2.124 2.124 0 0 0 3.004 0 2 2 0 0 0 0-2.828l-1.881-1.882a2.41 2.41 0 0 0-3.409 0l-1.71 1.71a2 2 0 0 1-2.828 0 2 2 0 0 1 0-2.828l2.823-2.762"}),
    ],
    "heart-minus": [
        (_Path, {"d": "m14.876 18.99-1.368 1.323a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5a5.2 5.2 0 0 1-.244 1.572"}),
        (_Path, {"d": "M15 15h6"}),
    ],
    "heart-off": [
        (_Path, {"d": "M10.5 4.893a5.5 5.5 0 0 1 1.091.931.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 1.872-1.002 3.356-2.187 4.655"}),
        (_Path, {"d": "m16.967 16.967-3.459 3.346a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5a5.5 5.5 0 0 1 2.747-4.761"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "heart-plus": [
        (_Path, {"d": "m14.479 19.374-.971.939a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5a5.2 5.2 0 0 1-.219 1.49"}),
        (_Path, {"d": "M15 15h6"}),
        (_Path, {"d": "M18 12v6"}),
    ],
    "heart-pulse": [
        (_Path, {"d": "M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"}),
        (_Path, {"d": "M3.22 13H9.5l.5-1 2 4.5 2-7 1.5 3.5h5.27"}),
    ],
    "heart-x": [
        (_Path, {"d": "m15.5 12.5 5 5"}),
        (_Path, {"d": "m20.5 12.5-5 5"}),
        (_Path, {"d": "M21.955 8.774a5.5 5.5 0 0 0-9.546-2.95.6.6 0 0 1-.818 0A5.5 5.5 0 0 0 2 9.5c0 2.3 1.5 4 3 5.5l5.508 5.332a2 2 0 0 0 2.57.352"}),
    ],
    "heater": [
        (_Path, {"d": "M11 8c2-3-2-3 0-6"}),
        (_Path, {"d": "M15.5 8c2-3-2-3 0-6"}),
        (_Path, {"d": "M6 10h.01"}),
        (_Path, {"d": "M6 14h.01"}),
        (_Path, {"d": "M10 16v-4"}),
        (_Path, {"d": "M14 16v-4"}),
        (_Path, {"d": "M18 16v-4"}),
        (_Path, {"d": "M20 6a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h3"}),
        (_Path, {"d": "M5 20v2"}),
        (_Path, {"d": "M19 20v2"}),
    ],
    "helicopter": [
        (_Path, {"d": "M11 17v4"}),
        (_Path, {"d": "M14 3v8a2 2 0 0 0 2 2h5.865"}),
        (_Path, {"d": "M17 17v4"}),
        (_Path, {"d": "M18 17a4 4 0 0 0 4-4 8 6 0 0 0-8-6 6 5 0 0 0-6 5v3a2 2 0 0 0 2 2z"}),
        (_Path, {"d": "M2 10v5"}),
        (_Path, {"d": "M6 3h16"}),
        (_Path, {"d": "M7 21h14"}),
        (_Path, {"d": "M8 13H2"}),
    ],
    "help-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "helping-hand": [
        (_Path, {"d": "M11 12h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 14"}),
        (_Path, {"d": "m7 18 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9"}),
        (_Path, {"d": "m2 13 6 6"}),
    ],
    "hexagon": [
        (_Path, {"d": "M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16"}),
    ],
    "highlighter": [
        (_Path, {"d": "m9 11-6 6v3h9l3-3"}),
        (_Path, {"d": "m22 12-4.6 4.6a2 2 0 0 1-2.8 0l-5.2-5.2a2 2 0 0 1 0-2.8L14 4"}),
    ],
    "hiking-stick": [
        (_Path, {"d": "M13.5 10.5 2 22"}),
        (_Path, {"d": "M16.352 11.648a1.205 1.205 0 0 1-1.704 0l-2.296-2.296a1.205 1.205 0 0 1 0-1.704l.72-.72a2 2 0 0 1 1.022-.546l.599-.12a2 2 0 0 0 1.569-1.57l.12-.598a2 2 0 0 1 .546-1.022l.72-.72a1.205 1.205 0 0 1 1.704 0l2.296 2.296a1.205 1.205 0 0 1 0 1.704l-6.02 6.02a1 1 0 1 0 3 3l.201-.201A7.4 7.4 0 0 0 21 9.93V7"}),
        (_Path, {"d": "m6 21-3-3"}),
    ],
    "history": [
        (_Path, {"d": "M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"}),
        (_Path, {"d": "M3 3v5h5"}),
        (_Path, {"d": "M12 7v5l4 2"}),
    ],
    "hockey-stick": [
        (_Path, {"d": "M11 4v4c0 1.1-2.025 2-4.5 2S2 9.1 2 8V4"}),
        (_Path, {"d": "M18.21 3.106a2 2 0 0 1 3.579 1.789l-6.895 13.789A6 6 0 0 1 9.529 22H4.5a1 1 0 0 1 0-5h5.528a2 2 0 0 0 1.788-1.105z"}),
        (_Path, {"d": "m18.59 11.295-3.578-1.789"}),
        (_Path, {"d": "m20.79 6.895-3.578-1.789"}),
        (_Path, {"d": "M7 17v5"}),
        (_Ellipse, {"cx": 6.5, "cy": 4, "rx": 4.5, "ry": 2}),
    ],
    "hole": [
        (_Path, {"d": "M2.57 14a10 6 0 0 1 18.86 0"}),
        (_Ellipse, {"cx": 12, "cy": 12, "rx": 10, "ry": 6}),
    ],
    "home": [
        (_Path, {"d": "M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"}),
        (_Path, {"d": "M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"}),
    ],
    "home-modern": [
        (_Path, {"d": "M8.25 21v-4.875c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125V21m0 0h4.5V3.545M12.75 21h7.5V10.75M2.25 21h1.5m18 0h-18M2.25 9l4.5-1.636M18.75 3l-1.5.545m0 6.205 3 1m1.5.5-1.5-.5M6.75 7.364V3h-3v18m3-13.636 10.5-3.819"}),
    ],
    "hop": [
        (_Path, {"d": "M10.82 16.12c1.69.6 3.91.79 5.18.85.55.03 1-.42.97-.97-.06-1.27-.26-3.5-.85-5.18"}),
        (_Path, {"d": "M11.5 6.5c1.64 0 5-.38 6.71-1.07.52-.2.55-.82.12-1.17A10 10 0 0 0 4.26 18.33c.35.43.96.4 1.17-.12.69-1.71 1.07-5.07 1.07-6.71 1.34.45 3.1.9 4.88.62a.88.88 0 0 0 .73-.74c.3-2.14-.15-3.5-.61-4.88"}),
        (_Path, {"d": "M15.62 16.95c.2.85.62 2.76.5 4.28a.77.77 0 0 1-.9.7 16.6 16.6 0 0 1-4.08-1.36"}),
        (_Path, {"d": "M16.13 21.05c1.65.63 3.68.84 4.87.91a.9.9 0 0 0 .96-.96 17.7 17.7 0 0 0-.9-4.87"}),
        (_Path, {"d": "M16.94 15.62c.86.2 2.77.62 4.29.5a.77.77 0 0 0 .7-.9 16.6 16.6 0 0 0-1.36-4.08"}),
        (_Path, {"d": "M17.99 5.52a20.8 20.8 0 0 1 3.15 4.5.8.8 0 0 1-.68 1.13c-2.33.2-5.3-.32-8.27-1.57"}),
        (_Path, {"d": "M4.93 4.93 3 3a.7.7 0 0 1 0-1"}),
        (_Path, {"d": "M9.58 12.18c1.24 2.98 1.77 5.95 1.57 8.28a.8.8 0 0 1-1.13.68 20.8 20.8 0 0 1-4.5-3.15"}),
    ],
    "hop-off": [
        (_Path, {"d": "M10.82 16.12c1.69.6 3.91.79 5.18.85.28.01.53-.09.7-.27"}),
        (_Path, {"d": "M11.14 20.57c.52.24 2.44 1.12 4.08 1.37.46.06.86-.25.9-.71.12-1.52-.3-3.43-.5-4.28"}),
        (_Path, {"d": "M16.13 21.05c1.65.63 3.68.84 4.87.91a.9.9 0 0 0 .7-.26"}),
        (_Path, {"d": "M17.99 5.52a20.8 20.8 0 0 1 3.15 4.5.8.8 0 0 1-.68 1.13c-1.17.1-2.5.02-3.9-.25"}),
        (_Path, {"d": "M20.57 11.14c.24.52 1.12 2.44 1.37 4.08.04.3-.08.59-.31.75"}),
        (_Path, {"d": "M4.93 4.93a10 10 0 0 0-.67 13.4c.35.43.96.4 1.17-.12.69-1.71 1.07-5.07 1.07-6.71 1.34.45 3.1.9 4.88.62a.85.85 0 0 0 .48-.24"}),
        (_Path, {"d": "M5.52 17.99c1.05.95 2.91 2.42 4.5 3.15a.8.8 0 0 0 1.13-.68c.2-2.34-.33-5.3-1.57-8.28"}),
        (_Path, {"d": "M8.35 2.68a10 10 0 0 1 9.98 1.58c.43.35.4.96-.12 1.17-1.5.6-4.3.98-6.07 1.05"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "hospital": [
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M14 21v-3a2 2 0 0 0-4 0v3"}),
        (_Path, {"d": "M14 9h-4"}),
        (_Path, {"d": "M18 11h2a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M18 21V5a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16"}),
    ],
    "hot-air-balloon": [
        (_Path, {"d": "M11.5 18C10 15 9 12 9 9a3 7 0 0 1 6 0c0 3-1 6-2.5 9"}),
        (_Path, {"d": "M15 18c3-3 5-5 5-9A8 7 0 0 0 4 9c0 4 2 6 5 9"}),
        (_Path, {"d": "M15 18H9v3a1 1 0 0 0 1 1h4a1 1 0 0 0 1-1z"}),
    ],
    "hotel": [
        (_Path, {"d": "M10 22v-6.57"}),
        (_Path, {"d": "M12 11h.01"}),
        (_Path, {"d": "M12 7h.01"}),
        (_Path, {"d": "M14 15.43V22"}),
        (_Path, {"d": "M15 16a5 5 0 0 0-6 0"}),
        (_Path, {"d": "M16 11h.01"}),
        (_Path, {"d": "M16 7h.01"}),
        (_Path, {"d": "M8 11h.01"}),
        (_Path, {"d": "M8 7h.01"}),
        (_Rect, {"x": 4, "y": 2, "width": 16, "height": 20, "rx": 2}),
    ],
    "hourglass": [
        (_Path, {"d": "M5 22h14"}),
        (_Path, {"d": "M5 2h14"}),
        (_Path, {"d": "M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12l-4.414 4.414A2 2 0 0 0 7 17.828V22"}),
        (_Path, {"d": "M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2"}),
    ],
    "hourglass-cog": [
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.228 16.852-.923-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "M17 2v4.172a2 2 0 0 1-.586 1.414l-8.828 8.828A2 2 0 0 0 7 17.828V22"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "m20.772 16.852.924-.383"}),
        (_Path, {"d": "m20.772 19.148.924.383"}),
        (_Path, {"d": "M5 22h6.159"}),
        (_Path, {"d": "M5 2h14"}),
        (_Path, {"d": "M7 2v4.172a2 2 0 0 0 .586 1.414l5.188 5.188"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "house": [
        (_Path, {"d": "M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"}),
        (_Path, {"d": "M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"}),
    ],
    "house-arrow-left": [
        (_Path, {"d": "M12.343 21H5a2 2 0 0 1-2-2v-9a2 2 0 0 1 .709-1.527l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10.001v2.354"}),
        (_Path, {"d": "m18 15-3 3"}),
        (_Path, {"d": "M21 18h-6l3 3"}),
        (_Path, {"d": "M9 21v-8a1 1 0 0 1 1-.999h4a1 1 0 0 1 .857.485"}),
    ],
    "house-arrow-right": [
        (_Path, {"d": "M12.353 21H5a2 2 0 0 1-2-2v-9a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v2.344"}),
        (_Path, {"d": "M14.87 12.508A1 1 0 0 0 14 12h-4a1 1 0 0 0-1 1v8"}),
        (_Path, {"d": "m17.999 21 3-3h-6"}),
        (_Path, {"d": "m20.999 18-3-3"}),
    ],
    "house-cog": [
        (_Path, {"d": "M10.584 21H5a2 2 0 0 1-2-2v-9a2 2 0 0 1 .709-1.527l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10.001v.583"}),
        (_Path, {"d": "M14 12h-4a1 1 0 0 0-1 1v8"}),
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.229 16.852-.924-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.773-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.697-.382-.924"}),
        (_Path, {"d": "m20.773 16.852.922-.383"}),
        (_Path, {"d": "m20.773 19.148.922.383"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "house-crack-ground": [
        (_Path, {"d": "m12 16-2.766 1.76a.5.5 0 0 0-.067.793l1.625 1.464a.5.5 0 0 1-.051.784L9 22"}),
        (_Path, {"d": "m12.961 16.32 1.215-4.534a1 1 0 0 0-.709-1.228l-1.936-.52a1 1 0 0 0-1.227.71l-1.15 4.303"}),
        (_Path, {"d": "M17.084 17.34a2 2 0 0 1-1.158-.032"}),
        (_Path, {"d": "m18.213 17.033 1.851-6.914a1.6 1.6 0 0 0-.232-1.331L15.657 2.68a1.6 1.6 0 0 0-2.002-.538l-6.667 3.2a1.6 1.6 0 0 0-.865 1.036L3.816 15"}),
        (_Path, {"d": "M2 15h6.838a1 1 0 0 1 .316.051l6.772 2.257a2 2 0 0 0 1.158.033L22 16"}),
    ],
    "house-heart": [
        (_Path, {"d": "M8.62 13.8A2.25 2.25 0 1 1 12 10.836a2.25 2.25 0 1 1 3.38 2.966l-2.626 2.856a.998.998 0 0 1-1.507 0z"}),
        (_Path, {"d": "M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"}),
    ],
    "house-plug": [
        (_Path, {"d": "M10 12V8.964"}),
        (_Path, {"d": "M14 12V8.964"}),
        (_Path, {"d": "M15 12a1 1 0 0 1 1 1v2a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2v-2a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M8.5 21H5a2 2 0 0 1-2-2v-9a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2h-5a2 2 0 0 1-2-2v-2"}),
    ],
    "house-plus": [
        (_Path, {"d": "M12.35 21H5a2 2 0 0 1-2-2v-9a2 2 0 0 1 .71-1.53l7-6a2 2 0 0 1 2.58 0l7 6A2 2 0 0 1 21 10v2.35"}),
        (_Path, {"d": "M14.8 12.4a1 1 0 0 0-.8-.4h-4a1 1 0 0 0-1 1v8"}),
        (_Path, {"d": "M15 18h6"}),
        (_Path, {"d": "M18 15v6"}),
    ],
    "house-plus-center": [
        (_Path, {"d": "M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"}),
        (_Path, {"d": "M12 10v6"}),
        (_Path, {"d": "M9 13h6"}),
    ],
    "house-wifi": [
        (_Path, {"d": "M9.5 13.866a4 4 0 0 1 5 .01"}),
        (_Path, {"d": "M12 17h.01"}),
        (_Path, {"d": "M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"}),
        (_Path, {"d": "M7 10.754a8 8 0 0 1 10 0"}),
    ],
    "houses": [
        (_Path, {"d": "m12.681 4.24.834-.715a1.45 1.45 0 0 1 1.88 0l5.09 4.364A1.45 1.45 0 0 1 21 9v6.546a1.45 1.45 0 0 1-1 1.381"}),
        (_Path, {"d": "M15.485 11.889A1.45 1.45 0 0 1 16 13v6.546A1.454 1.454 0 0 1 14.546 21H4.364a1.454 1.454 0 0 1-1.454-1.454V13a1.45 1.45 0 0 1 .515-1.111l5.09-4.364a1.45 1.45 0 0 1 1.88 0z"}),
        (_Path, {"d": "M7.41 20.546v-4a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v4"}),
    ],
    "ice-cream": [
        (_Path, {"d": "m7 11 4.08 10.35a1 1 0 0 0 1.84 0L17 11"}),
        (_Path, {"d": "M17 7A5 5 0 0 0 7 7"}),
        (_Path, {"d": "M17 7a2 2 0 0 1 0 4H7a2 2 0 0 1 0-4"}),
    ],
    "ice-cream-2": [
        (_Path, {"d": "M12 17c5 0 8-2.69 8-6H4c0 3.31 3 6 8 6m-4 4h8m-4-3v3M5.14 11a3.5 3.5 0 1 1 6.71 0"}),
        (_Path, {"d": "M12.14 11a3.5 3.5 0 1 1 6.71 0"}),
        (_Path, {"d": "M15.5 6.5a3.5 3.5 0 1 0-7 0"}),
    ],
    "ice-cream-bowl": [
        (_Path, {"d": "M12 17c5 0 8-2.69 8-6H4c0 3.31 3 6 8 6m-4 4h8m-4-3v3M5.14 11a3.5 3.5 0 1 1 6.71 0"}),
        (_Path, {"d": "M12.14 11a3.5 3.5 0 1 1 6.71 0"}),
        (_Path, {"d": "M15.5 6.5a3.5 3.5 0 1 0-7 0"}),
    ],
    "ice-cream-cone": [
        (_Path, {"d": "m7 11 4.08 10.35a1 1 0 0 0 1.84 0L17 11"}),
        (_Path, {"d": "M17 7A5 5 0 0 0 7 7"}),
        (_Path, {"d": "M17 7a2 2 0 0 1 0 4H7a2 2 0 0 1 0-4"}),
    ],
    "ice-hockey": [
        (_Path, {"d": "M11 4v4c0 1.1-2.025 2-4.5 2S2 9.1 2 8V4"}),
        (_Path, {"d": "M18.21 3.106a2 2 0 0 1 3.579 1.789l-6.895 13.789A6 6 0 0 1 9.529 22H4.5a1 1 0 0 1 0-5h5.528a2 2 0 0 0 1.788-1.105z"}),
        (_Path, {"d": "m18.59 11.295-3.578-1.789"}),
        (_Path, {"d": "m20.79 6.895-3.578-1.789"}),
        (_Path, {"d": "M7 17v5"}),
        (_Ellipse, {"cx": 6.5, "cy": 4, "rx": 4.5, "ry": 2}),
    ],
    "ice-skate": [
        (_Path, {"d": "M12 3 6.45 4.585A2 2 0 0 0 5 6.51V16a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2 3 3 0 0 0-1.8-2.8L12 11l-3 1"}),
        (_Path, {"d": "M12 2v9"}),
        (_Path, {"d": "M12 7 9 8"}),
        (_Path, {"d": "M16 18v4"}),
        (_Path, {"d": "M3 22h14c2.1 0 3.9-1.1 5-2.7"}),
        (_Path, {"d": "M8 18v4"}),
    ],
    "id-card": [
        (_Path, {"d": "M13 19a4 4 0 0 0-8 0"}),
        (_Path, {"d": "M16 10h2"}),
        (_Path, {"d": "M16 14h2"}),
        (_Circle, {"cx": 9, "cy": 12, "r": 3}),
        (_Rect, {"x": 2, "y": 5, "width": 20, "height": 14, "rx": 2}),
    ],
    "id-card-lanyard": [
        (_Path, {"d": "M13.5 8h-3"}),
        (_Path, {"d": "m15 2-1 2h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h3"}),
        (_Path, {"d": "M16 22a4 4 0 0 0-8 0"}),
        (_Path, {"d": "m9 2 3 6"}),
        (_Circle, {"cx": 12, "cy": 15, "r": 3}),
    ],
    "identification": [
        (_Path, {"d": "M15 9h3.75M15 12h3.75M15 15h3.75M4.5 19.5h15a2.25 2.25 0 0 0 2.25-2.25V6.75A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25v10.5A2.25 2.25 0 0 0 4.5 19.5Zm6-10.125a1.875 1.875 0 1 1-3.75 0 1.875 1.875 0 0 1 3.75 0Zm1.294 6.336a6.721 6.721 0 0 1-3.17.789 6.721 6.721 0 0 1-3.168-.789 3.376 3.376 0 0 1 6.338 0Z"}),
    ],
    "image": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
        (_Path, {"d": "m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"}),
    ],
    "image-down": [
        (_Path, {"d": "M10.3 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10l-3.1-3.1a2 2 0 0 0-2.814.014L6 21"}),
        (_Path, {"d": "m14 19 3 3v-5.5"}),
        (_Path, {"d": "m17 22 3-3"}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
    ],
    "image-exclamation-point": [
        (_Path, {"d": "M16.99 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4"}),
        (_Path, {"d": "M17.286 11.49a2 2 0 0 0-2.2.424L6 21"}),
        (_Path, {"d": "M20.99 13v4"}),
        (_Path, {"d": "M20.99 21H21"}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
    ],
    "image-minus": [
        (_Path, {"d": "M21 9v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7"}),
        (_Line, {"x1": 16, "x2": 22, "y1": 5, "y2": 5}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
        (_Path, {"d": "m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"}),
    ],
    "image-off": [
        (_Line, {"x1": 2, "x2": 22, "y1": 2, "y2": 22}),
        (_Path, {"d": "M10.41 10.41a2 2 0 1 1-2.83-2.83"}),
        (_Line, {"x1": 13.5, "x2": 6, "y1": 13.5, "y2": 21}),
        (_Line, {"x1": 18, "x2": 21, "y1": 12, "y2": 15}),
        (_Path, {"d": "M3.59 3.59A2 2 0 0 0 3 5v14a2 2 0 0 0 2 2h14c.55 0 1.052-.22 1.41-.59"}),
        (_Path, {"d": "M21 15V5a2 2 0 0 0-2-2H9"}),
    ],
    "image-play": [
        (_Path, {"d": "M15 15.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997a1 1 0 0 1-1.517-.86z"}),
        (_Path, {"d": "M21 12.17V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h6"}),
        (_Path, {"d": "m6 21 5-5"}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
    ],
    "image-plus": [
        (_Path, {"d": "M16 5h6"}),
        (_Path, {"d": "M19 2v6"}),
        (_Path, {"d": "M21 11.5V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7.5"}),
        (_Path, {"d": "m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
    ],
    "image-sparkles": [
        (_Path, {"d": "M13 3h2"}),
        (_Path, {"d": "M14 2v2"}),
        (_Path, {"d": "M18 6h4"}),
        (_Path, {"d": "M20 4v4"}),
        (_Path, {"d": "M21 11.873V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"}),
        (_Path, {"d": "m6 21 9.086-9.086a2 2 0 0 1 2.828 0L21 15"}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
    ],
    "image-up": [
        (_Path, {"d": "M10.3 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10l-3.1-3.1a2 2 0 0 0-2.814.014L6 21"}),
        (_Path, {"d": "m14 19.5 3-3 3 3"}),
        (_Path, {"d": "M17 22v-5.5"}),
        (_Circle, {"cx": 9, "cy": 9, "r": 2}),
    ],
    "image-upscale": [
        (_Path, {"d": "M16 3h5v5"}),
        (_Path, {"d": "M17 21h2a2 2 0 0 0 2-2"}),
        (_Path, {"d": "M21 12v3"}),
        (_Path, {"d": "m21 3-5 5"}),
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2"}),
        (_Path, {"d": "m5 21 4.144-4.144a1.21 1.21 0 0 1 1.712 0L13 19"}),
        (_Path, {"d": "M9 3h3"}),
        (_Rect, {"x": 3, "y": 11, "width": 10, "height": 10, "rx": 1}),
    ],
    "images": [
        (_Path, {"d": "m22 11-1.296-1.296a2.4 2.4 0 0 0-3.408 0L11 16"}),
        (_Path, {"d": "M4 8a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2"}),
        (_Circle, {"cx": 13, "cy": 7, "r": 1, "fill": "currentColor"}),
        (_Rect, {"x": 8, "y": 2, "width": 14, "height": 14, "rx": 2}),
    ],
    "import": [
        (_Path, {"d": "M12 3v12"}),
        (_Path, {"d": "m8 11 4 4 4-4"}),
        (_Path, {"d": "M8 5H4a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-4"}),
    ],
    "inbox": [
        (_Polyline, {"points": "22 12 16 12 14 15 10 15 8 12 2 12"}),
        (_Path, {"d": "M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11"}),
    ],
    "inbox-arrow-down": [
        (_Path, {"d": "M9 3.75H6.912a2.25 2.25 0 0 0-2.15 1.588L2.35 13.177a2.25 2.25 0 0 0-.1.661V18a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 21.75 18v-4.162c0-.224-.034-.447-.1-.661L19.24 5.338a2.25 2.25 0 0 0-2.15-1.588H15M2.25 13.5h3.86a2.25 2.25 0 0 1 2.012 1.244l.256.512a2.25 2.25 0 0 0 2.013 1.244h3.218a2.25 2.25 0 0 0 2.013-1.244l.256-.512a2.25 2.25 0 0 1 2.013-1.244h3.859M12 3v8.25m0 0-3-3m3 3 3-3"}),
    ],
    "inbox-stack": [
        (_Path, {"d": "m7.875 14.25 1.214 1.942a2.25 2.25 0 0 0 1.908 1.058h2.006c.776 0 1.497-.4 1.908-1.058l1.214-1.942M2.41 9h4.636a2.25 2.25 0 0 1 1.872 1.002l.164.246a2.25 2.25 0 0 0 1.872 1.002h2.092a2.25 2.25 0 0 0 1.872-1.002l.164-.246A2.25 2.25 0 0 1 16.954 9h4.636M2.41 9a2.25 2.25 0 0 0-.16.832V12a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 21.75 12V9.832c0-.287-.055-.57-.16-.832M2.41 9a2.25 2.25 0 0 1 .382-.632l3.285-3.832a2.25 2.25 0 0 1 1.708-.786h8.43c.657 0 1.281.287 1.709.786l3.284 3.832c.163.19.291.404.382.632M4.5 20.25h15A2.25 2.25 0 0 0 21.75 18v-2.625c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125V18a2.25 2.25 0 0 0 2.25 2.25Z"}),
    ],
    "indent": [
        (_Path, {"d": "M21 5H11"}),
        (_Path, {"d": "M21 12H11"}),
        (_Path, {"d": "M21 19H11"}),
        (_Path, {"d": "m3 8 4 4-4 4"}),
    ],
    "indent-decrease": [
        (_Path, {"d": "M21 5H11"}),
        (_Path, {"d": "M21 12H11"}),
        (_Path, {"d": "M21 19H11"}),
        (_Path, {"d": "m7 8-4 4 4 4"}),
    ],
    "indent-increase": [
        (_Path, {"d": "M21 5H11"}),
        (_Path, {"d": "M21 12H11"}),
        (_Path, {"d": "M21 19H11"}),
        (_Path, {"d": "m3 8 4 4-4 4"}),
    ],
    "indian-rupee": [
        (_Path, {"d": "m14 20-8-8h4c5.333 0 5.333-8 0-8"}),
        (_Path, {"d": "M6 4h12"}),
        (_Path, {"d": "M6 8h12"}),
    ],
    "infinity": [
        (_Path, {"d": "M6 16c5 0 7-8 12-8a4 4 0 0 1 0 8c-5 0-7-8-12-8a4 4 0 1 0 0 8"}),
    ],
    "info": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 16v-4"}),
        (_Path, {"d": "M12 8h.01"}),
    ],
    "information-circle": [
        (_Path, {"d": "m11.25 11.25.041-.02a.75.75 0 0 1 1.063.852l-.708 2.836a.75.75 0 0 0 1.063.853l.041-.021M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9-3.75h.008v.008H12V8.25Z"}),
    ],
    "inspect": [
        (_Path, {"d": "M12.034 12.681a.498.498 0 0 1 .647-.647l9 3.5a.5.5 0 0 1-.033.943l-3.444 1.068a1 1 0 0 0-.66.66l-1.067 3.443a.5.5 0 0 1-.943.033z"}),
        (_Path, {"d": "M21 11V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h6"}),
    ],
    "inspection-panel": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 7h.01"}),
        (_Path, {"d": "M17 7h.01"}),
        (_Path, {"d": "M7 17h.01"}),
        (_Path, {"d": "M17 17h.01"}),
    ],
    "italic": [
        (_Line, {"x1": 19, "x2": 10, "y1": 4, "y2": 4}),
        (_Line, {"x1": 14, "x2": 5, "y1": 20, "y2": 20}),
        (_Line, {"x1": 15, "x2": 9, "y1": 4, "y2": 20}),
    ],
    "iteration-ccw": [
        (_Path, {"d": "m16 14 4 4-4 4"}),
        (_Path, {"d": "M20 10a8 8 0 1 0-8 8h8"}),
    ],
    "iteration-cw": [
        (_Path, {"d": "M4 10a8 8 0 1 1 8 8H4"}),
        (_Path, {"d": "m8 22-4-4 4-4"}),
    ],
    "iv-bag": [
        (_Path, {"d": "M12 18v2a2 2 0 0 0 2 2h6"}),
        (_Path, {"d": "M6 11c.72.5 1.44 1 3 1 3 0 3-2 6-2 1.56 0 2.28.5 3 1"}),
        (_Path, {"d": "M9.293 3c.453 0 .887-.18 1.207-.5s.754-.5 1.207-.5h.586c.453 0 .887.18 1.207.5s.754.5 1.207.5H16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"}),
    ],
    "jacket": [
        (_Path, {"d": "M11 2a3 3 0 0 0-3 3c0 2.6 4 4.4 4 7 0-2.6 4-4.4 4-7a3 3 0 0 0-3-3"}),
        (_Path, {"d": "M12 12v10"}),
        (_Path, {"d": "M18 10v10a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V10"}),
        (_Path, {"d": "M18 17h-2"}),
        (_Path, {"d": "M18 20h3a1 1 0 0 0 1-1V9a7 7 0 0 0-7-7H9a7 7 0 0 0-7 7v10a1 1 0 0 0 1 1h3"}),
        (_Path, {"d": "M6 17h2"}),
    ],
    "japanese-yen": [
        (_Path, {"d": "M12 12v8"}),
        (_Path, {"d": "m6 4 6 8 6-8"}),
        (_Path, {"d": "M8 13h8"}),
        (_Path, {"d": "M8 17h8"}),
    ],
    "joystick": [
        (_Path, {"d": "M21 17a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v2a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2z"}),
        (_Path, {"d": "M6 15v-2"}),
        (_Path, {"d": "M12 15V9"}),
        (_Circle, {"cx": 12, "cy": 6, "r": 3}),
    ],
    "kanban": [
        (_Path, {"d": "M5 3v14"}),
        (_Path, {"d": "M12 3v8"}),
        (_Path, {"d": "M19 3v18"}),
    ],
    "kanban-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 7v7"}),
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M16 7v9"}),
    ],
    "kanban-square-dashed": [
        (_Path, {"d": "M8 7v7"}),
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M16 7v9"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M9 3h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M21 14v1"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 9v1"}),
    ],
    "kayak": [
        (_Path, {"d": "M18 17a1 1 0 0 0-1 1v1a2 2 0 1 0 2-2z"}),
        (_Path, {"d": "M20.97 3.61a.45.45 0 0 0-.58-.58C10.2 6.6 6.6 10.2 3.03 20.39a.45.45 0 0 0 .58.58C13.8 17.4 17.4 13.8 20.97 3.61"}),
        (_Path, {"d": "m6.707 6.707 10.586 10.586"}),
        (_Path, {"d": "M7 5a2 2 0 1 0-2 2h1a1 1 0 0 0 1-1z"}),
    ],
    "kazakh-tenge": [
        (_Path, {"d": "M12 8v12"}),
        (_Path, {"d": "M6 4h12"}),
        (_Path, {"d": "M6 8h12"}),
    ],
    "key": [
        (_Path, {"d": "m2 21 9.6-9.6"}),
        (_Path, {"d": "m7.5 15.5 2.3 2.3a1 1 0 0 1 0 1.4l-2.1 2.1a1 1 0 0 1-1.4 0L4 19"}),
        (_Circle, {"cx": 15.5, "cy": 7.5, "r": 5.5}),
    ],
    "key-round": [
        (_Path, {"d": "M2.586 17.414A2 2 0 0 0 2 18.828V21a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h.172a2 2 0 0 0 1.414-.586l.814-.814a6.5 6.5 0 1 0-4-4z"}),
        (_Circle, {"cx": 16.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
    ],
    "key-square": [
        (_Path, {"d": "M12.4 2.7a2.5 2.5 0 0 1 3.4 0l5.5 5.5a2.5 2.5 0 0 1 0 3.4l-3.7 3.7a2.5 2.5 0 0 1-3.4 0L8.7 9.8a2.5 2.5 0 0 1 0-3.4z"}),
        (_Path, {"d": "m14 7 3 3"}),
        (_Path, {"d": "m9.4 10.6-6.814 6.814A2 2 0 0 0 2 18.828V21a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h.172a2 2 0 0 0 1.414-.586l.814-.814"}),
    ],
    "keyboard": [
        (_Path, {"d": "M10 8h.01"}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M14 8h.01"}),
        (_Path, {"d": "M16 12h.01"}),
        (_Path, {"d": "M18 8h.01"}),
        (_Path, {"d": "M6 8h.01"}),
        (_Path, {"d": "M7 16h10"}),
        (_Path, {"d": "M8 12h.01"}),
        (_Rect, {"width": 20, "height": 16, "x": 2, "y": 4, "rx": 2}),
    ],
    "keyboard-music": [
        (_Rect, {"width": 20, "height": 16, "x": 2, "y": 4, "rx": 2}),
        (_Path, {"d": "M6 8h4"}),
        (_Path, {"d": "M14 8h.01"}),
        (_Path, {"d": "M18 8h.01"}),
        (_Path, {"d": "M2 12h20"}),
        (_Path, {"d": "M6 12v4"}),
        (_Path, {"d": "M10 12v4"}),
        (_Path, {"d": "M14 12v4"}),
        (_Path, {"d": "M18 12v4"}),
    ],
    "keyboard-off": [
        (_Path, {"d": "M20 4a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M22 6v10.41"}),
        (_Path, {"d": "M7 16h9"}),
        (_Path, {"d": "M9.69 4H20"}),
        (_Path, {"d": "M14 8h.01"}),
        (_Path, {"d": "M18 8h.01"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2"}),
        (_Path, {"d": "M6 8h.01"}),
        (_Path, {"d": "M8 12h.01"}),
    ],
    "lambda": [
        (_Path, {"d": "M11.38 10 5 20"}),
        (_Path, {"d": "M19 18a2 2 0 0 1-2 2c-4.87-.003-5.052-16-10-16a2 2 0 0 0-2 2"}),
    ],
    "lamp": [
        (_Path, {"d": "M12 12v6"}),
        (_Path, {"d": "M4.077 10.615A1 1 0 0 0 5 12h14a1 1 0 0 0 .923-1.385l-3.077-7.384A2 2 0 0 0 15 2H9a2 2 0 0 0-1.846 1.23Z"}),
        (_Path, {"d": "M8 20a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1z"}),
    ],
    "lamp-ceiling": [
        (_Path, {"d": "M12 2v5"}),
        (_Path, {"d": "M14.829 15.998a3 3 0 1 1-5.658 0"}),
        (_Path, {"d": "M20.92 14.606A1 1 0 0 1 20 16H4a1 1 0 0 1-.92-1.394l3-7A1 1 0 0 1 7 7h10a1 1 0 0 1 .92.606z"}),
    ],
    "lamp-desk": [
        (_Path, {"d": "M10.293 2.293a1 1 0 0 1 1.414 0l2.5 2.5 5.994 1.227a1 1 0 0 1 .506 1.687l-7 7a1 1 0 0 1-1.687-.506l-1.227-5.994-2.5-2.5a1 1 0 0 1 0-1.414z"}),
        (_Path, {"d": "m14.207 4.793-3.414 3.414"}),
        (_Path, {"d": "M3 20a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "m9.086 6.5-4.793 4.793a1 1 0 0 0-.18 1.17L7 18"}),
    ],
    "lamp-floor": [
        (_Path, {"d": "M12 10v12"}),
        (_Path, {"d": "M17.929 7.629A1 1 0 0 1 17 9H7a1 1 0 0 1-.928-1.371l2-5A1 1 0 0 1 9 2h6a1 1 0 0 1 .928.629z"}),
        (_Path, {"d": "M9 22h6"}),
    ],
    "lamp-wall-down": [
        (_Path, {"d": "M19.929 18.629A1 1 0 0 1 19 20H9a1 1 0 0 1-.928-1.371l2-5A1 1 0 0 1 11 13h6a1 1 0 0 1 .928.629z"}),
        (_Path, {"d": "M6 3a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2H5a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M8 6h4a2 2 0 0 1 2 2v5"}),
    ],
    "lamp-wall-up": [
        (_Path, {"d": "M19.929 9.629A1 1 0 0 1 19 11H9a1 1 0 0 1-.928-1.371l2-5A1 1 0 0 1 11 4h6a1 1 0 0 1 .928.629z"}),
        (_Path, {"d": "M6 15a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2H5a1 1 0 0 1-1-1v-4a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M8 18h4a2 2 0 0 0 2-2v-5"}),
    ],
    "land-plot": [
        (_Path, {"d": "m12 8 6-3-6-3v10"}),
        (_Path, {"d": "m8 11.99-5.5 3.14a1 1 0 0 0 0 1.74l8.5 4.86a2 2 0 0 0 2 0l8.5-4.86a1 1 0 0 0 0-1.74L16 12"}),
        (_Path, {"d": "m6.49 12.85 11.02 6.3"}),
        (_Path, {"d": "M17.51 12.85 6.5 19.15"}),
    ],
    "landmark": [
        (_Path, {"d": "M10 18v-7"}),
        (_Path, {"d": "M11.119 2.205a2 2 0 0 1 1.762 0l7.84 3.846A.5.5 0 0 1 20.5 7h-17a.5.5 0 0 1-.22-.949z"}),
        (_Path, {"d": "M14 18v-7"}),
        (_Path, {"d": "M18 18v-7"}),
        (_Path, {"d": "M3 22h18"}),
        (_Path, {"d": "M6 18v-7"}),
    ],
    "language": [
        (_Path, {"d": "m10.5 21 5.25-11.25L21 21m-9-3h7.5M3 5.621a48.474 48.474 0 0 1 6-.371m0 0c1.12 0 2.233.038 3.334.114M9 5.25V3m3.334 2.364C11.176 10.658 7.69 15.08 3 17.502m9.334-12.138c.896.061 1.785.147 2.666.257m-4.589 8.495a18.023 18.023 0 0 1-3.827-5.802"}),
    ],
    "languages": [
        (_Path, {"d": "m5 8 6 6"}),
        (_Path, {"d": "m4 14 6-6 2-3"}),
        (_Path, {"d": "M2 5h12"}),
        (_Path, {"d": "M7 2h1"}),
        (_Path, {"d": "m22 22-5-10-5 10"}),
        (_Path, {"d": "M14 18h6"}),
    ],
    "laptop": [
        (_Path, {"d": "M18 5a2 2 0 0 1 2 2v8.526a2 2 0 0 0 .212.897l1.068 2.127a1 1 0 0 1-.9 1.45H3.62a1 1 0 0 1-.9-1.45l1.068-2.127A2 2 0 0 0 4 15.526V7a2 2 0 0 1 2-2z"}),
        (_Path, {"d": "M20.054 15.987H3.946"}),
    ],
    "laptop-2": [
        (_Rect, {"width": 18, "height": 12, "x": 3, "y": 4, "rx": 2, "ry": 2}),
        (_Line, {"x1": 2, "x2": 22, "y1": 20, "y2": 20}),
    ],
    "laptop-minimal": [
        (_Rect, {"width": 18, "height": 12, "x": 3, "y": 4, "rx": 2, "ry": 2}),
        (_Line, {"x1": 2, "x2": 22, "y1": 20, "y2": 20}),
    ],
    "laptop-minimal-check": [
        (_Path, {"d": "M2 20h20"}),
        (_Path, {"d": "m9 10 2 2 4-4"}),
        (_Rect, {"x": 3, "y": 4, "width": 18, "height": 12, "rx": 2}),
    ],
    "laser": [
        (_Path, {"d": "m13 8 .95-.95"}),
        (_Path, {"d": "M13.95 16.95 13 16"}),
        (_Path, {"d": "M22 12h-9"}),
        (_Path, {"d": "M4 12H2"}),
        (_Path, {"d": "M4.05 16.95 5 16"}),
        (_Path, {"d": "m5 8-.95-.95"}),
        (_Path, {"d": "M9 12h.01"}),
        (_Path, {"d": "M9 19v-2"}),
        (_Path, {"d": "M9 7V5"}),
    ],
    "lasso": [
        (_Path, {"d": "M3.704 14.467a10 8 0 1 1 3.115 2.375"}),
        (_Path, {"d": "M7 22a5 5 0 0 1-2-3.994"}),
        (_Circle, {"cx": 5, "cy": 16, "r": 2}),
    ],
    "lasso-select": [
        (_Path, {"d": "M7 22a5 5 0 0 1-2-4"}),
        (_Path, {"d": "M7 16.93c.96.43 1.96.74 2.99.91"}),
        (_Path, {"d": "M3.34 14A6.8 6.8 0 0 1 2 10c0-4.42 4.48-8 10-8s10 3.58 10 8a7.2 7.2 0 0 1-.33 2"}),
        (_Path, {"d": "M5 18a2 2 0 1 0 0-4 2 2 0 0 0 0 4"}),
        (_Path, {"d": "M14.33 22h-.09a.35.35 0 0 1-.24-.32v-10a.34.34 0 0 1 .33-.34c.08 0 .15.03.21.08l7.34 6a.33.33 0 0 1-.21.59h-4.49l-2.57 3.85a.35.35 0 0 1-.28.14"}),
    ],
    "laugh": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M7.084 14.302a5.12 5.12 0 0 0 9.833 0 .24.24 0 0 0-.235-.302H7.32a.24.24 0 0 0-.235.302"}),
        (_Path, {"d": "M9 10V9"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "layer-arrow-down": [
        (_Path, {"d": "M12 10v10"}),
        (_Path, {"d": "M22 10a1 1 0 0 1-.59.92l-5.077 2.308"}),
        (_Path, {"d": "M22.017 10.005a1 1 0 0 0-.597-.916l-8.59-3.91a2 2 0 0 0-1.66.001L2.6 9.08a1 1 0 0 0-.02 1.831l5.093 2.316"}),
        (_Path, {"d": "m9 17 3 3 3-3"}),
    ],
    "layer-arrow-up": [
        (_Path, {"d": "M12 14V4"}),
        (_Path, {"d": "M7.674 10.774 2.58 13.09a1 1 0 0 0 0 1.822l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9a1 1 0 0 0 .59-.92 1 1 0 0 0-.59-.922l-5.078-2.308"}),
        (_Path, {"d": "m9 7 3-3 3 3"}),
    ],
    "layers": [
        (_Path, {"d": "M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z"}),
        (_Path, {"d": "M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12"}),
        (_Path, {"d": "M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17"}),
    ],
    "layers-2": [
        (_Path, {"d": "M13 13.74a2 2 0 0 1-2 0L2.5 8.87a1 1 0 0 1 0-1.74L11 2.26a2 2 0 0 1 2 0l8.5 4.87a1 1 0 0 1 0 1.74z"}),
        (_Path, {"d": "m20 14.285 1.5.845a1 1 0 0 1 0 1.74L13 21.74a2 2 0 0 1-2 0l-8.5-4.87a1 1 0 0 1 0-1.74l1.5-.845"}),
    ],
    "layers-3": [
        (_Path, {"d": "M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z"}),
        (_Path, {"d": "M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12"}),
        (_Path, {"d": "M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17"}),
    ],
    "layers-arrow-down": [
        (_Path, {"d": "M12 7v15"}),
        (_Path, {"d": "M2 12a1 1 0 0 0 .58.91l5.093 2.316"}),
        (_Path, {"d": "M22 12a1 1 0 0 1-.59.92l-5.077 2.308"}),
        (_Path, {"d": "M8 10.37 2.6 7.91a1 1 0 0 1 0-1.831l8.57-3.9a2 2 0 0 1 1.66.001l8.59 3.91a1 1 0 0 1 0 1.831l-5.392 2.45"}),
        (_Path, {"d": "m9 19 3 3 3-3"}),
    ],
    "layers-arrow-up": [
        (_Path, {"d": "M12 12V2"}),
        (_Path, {"d": "M2 17.002a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9a1 1 0 0 0 .59-.92"}),
        (_Path, {"d": "M7.674 8.774 2.58 11.09a1 1 0 0 0 0 1.822l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9a1 1 0 0 0 .59-.92 1 1 0 0 0-.59-.922l-5.078-2.308"}),
        (_Path, {"d": "m9 5 3-3 3 3"}),
    ],
    "layers-minus": [
        (_Path, {"d": "M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 .83.18 2 2 0 0 0 .83-.18l8.58-3.9a1 1 0 0 0 0-1.832z"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M2.003 11.995a1 1 0 0 0 .597.915l8.58 3.91a2 2 0 0 0 .83.18"}),
        (_Path, {"d": "M2.003 16.995a1 1 0 0 0 .597.915l8.58 3.91a2 2 0 0 0 .83.18 2 2 0 0 0 .83-.18l2.11-.96"}),
        (_Path, {"d": "M22.018 12.004a1 1 0 0 1-.598.916l-.177.08"}),
    ],
    "layers-plus": [
        (_Path, {"d": "M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 .83.18 2 2 0 0 0 .83-.18l8.58-3.9a1 1 0 0 0 0-1.831z"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M19 14v6"}),
        (_Path, {"d": "M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 .825.178"}),
        (_Path, {"d": "M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l2.116-.962"}),
    ],
    "layout": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M9 21V9"}),
    ],
    "layout-arrow-down": [
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 14, "rx": 1}),
        (_Path, {"d": "M18 3v18"}),
        (_Path, {"d": "m21 18-3 3-3-3"}),
    ],
    "layout-arrow-right": [
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 14, "y": 3, "rx": 1}),
        (_Path, {"d": "M3 18h18"}),
        (_Path, {"d": "m18 21 3-3-3-3"}),
    ],
    "layout-dashboard": [
        (_Rect, {"width": 7, "height": 9, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 5, "x": 14, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 9, "x": 14, "y": 12, "rx": 1}),
        (_Rect, {"width": 7, "height": 5, "x": 3, "y": 16, "rx": 1}),
    ],
    "layout-freeform": [
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 14, "y": 4, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 4, "y": 14, "rx": 1}),
    ],
    "layout-grid": [
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 14, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 14, "y": 14, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 14, "rx": 1}),
    ],
    "layout-grid-circles": [
        (_Circle, {"cx": 17.5, "cy": 17.5, "r": 3.5}),
        (_Circle, {"cx": 17.5, "cy": 6.5, "r": 3.5}),
        (_Circle, {"cx": 6.5, "cy": 17.5, "r": 3.5}),
        (_Circle, {"cx": 6.5, "cy": 6.5, "r": 3.5}),
    ],
    "layout-grid-plus": [
        (_Path, {"d": "M15 18h6"}),
        (_Path, {"d": "M18 15v6"}),
        (_Rect, {"x": 14, "y": 3, "width": 7, "height": 7, "rx": 1}),
        (_Rect, {"x": 3, "y": 14, "width": 7, "height": 7, "rx": 1}),
        (_Rect, {"x": 3, "y": 3, "width": 7, "height": 7, "rx": 1}),
    ],
    "layout-list": [
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 14, "rx": 1}),
        (_Path, {"d": "M14 4h7"}),
        (_Path, {"d": "M14 9h7"}),
        (_Path, {"d": "M14 15h7"}),
        (_Path, {"d": "M14 20h7"}),
    ],
    "layout-panel-left": [
        (_Rect, {"width": 7, "height": 18, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 14, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 14, "y": 14, "rx": 1}),
    ],
    "layout-panel-top": [
        (_Rect, {"width": 18, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 3, "y": 14, "rx": 1}),
        (_Rect, {"width": 7, "height": 7, "x": 14, "y": 14, "rx": 1}),
    ],
    "layout-template": [
        (_Rect, {"width": 18, "height": 7, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 9, "height": 7, "x": 3, "y": 14, "rx": 1}),
        (_Rect, {"width": 5, "height": 7, "x": 16, "y": 14, "rx": 1}),
    ],
    "leaf": [
        (_Path, {"d": "M11 20a10 10 0 0 0 10-10 25.9 25.9 0 0 0-1.04-7.281 1 1 0 0 0-1.755-.325C15.833 5.5 13 5.5 9.8 6.1A7 7 0 0 0 11 20"}),
        (_Path, {"d": "M2 21a5 5 0 0 1 2.911-4.544C7.613 15.212 8.351 15.24 11 13"}),
    ],
    "leafy-green": [
        (_Path, {"d": "M2 22c1.25-.987 2.27-1.975 3.9-2.2a5.56 5.56 0 0 1 3.8 1.5 4 4 0 0 0 6.187-2.353 3.5 3.5 0 0 0 3.69-5.116A3.5 3.5 0 0 0 20.95 8 3.5 3.5 0 1 0 16 3.05a3.5 3.5 0 0 0-5.831 1.373 3.5 3.5 0 0 0-5.116 3.69 4 4 0 0 0-2.348 6.155C3.499 15.42 4.409 16.712 4.2 18.1 3.926 19.743 3.014 20.732 2 22"}),
        (_Path, {"d": "M2 22 17 7"}),
    ],
    "lectern": [
        (_Path, {"d": "M15 13h4a2 2 0 0 0 1.901-1.38l1.057-4.333A1 1 0 0 0 21 6H3a1 1 0 0 0-.958 1.287L3.1 11.621A2 2 0 0 0 5.001 13h4"}),
        (_Path, {"d": "M15 22V11a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v11"}),
        (_Path, {"d": "M18 22H6"}),
        (_Path, {"d": "M18 6V3a1 1 0 0 0-1-1h-3"}),
    ],
    "lens": [
        (_Path, {"d": "M15.725 7.296h.01"}),
        (_Path, {"d": "M6 12a6 6 0 0 1 6-6"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "lens-concave": [
        (_Path, {"d": "M7 2a1 1 0 0 0-.8 1.6 14 14 0 0 1 0 16.8A1 1 0 0 0 7 22h10a1 1 0 0 0 .8-1.6 14 14 0 0 1 0-16.8A1 1 0 0 0 17 2z"}),
    ],
    "lens-convex": [
        (_Path, {"d": "M13.433 2a1 1 0 0 1 .824.448 18 18 0 0 1 0 19.104 1 1 0 0 1-.824.448h-2.866a1 1 0 0 1-.824-.448 18 18 0 0 1 0-19.104A1 1 0 0 1 10.567 2z"}),
    ],
    "letter-a": [
        (_Path, {"d": "M17.117 14H6.883"}),
        (_Path, {"d": "m4 20 7.55-15.712a.5.5 0 0 1 .9 0L20 20"}),
    ],
    "letter-b": [
        (_Path, {"d": "M6 12h9a4 4 0 0 1 0 8H7a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h7a4 4 0 0 1 0 8"}),
    ],
    "letter-c": [
        (_Path, {"d": "M19 6.708a8 8 0 1 0 0 10.584"}),
    ],
    "letter-d": [
        (_Path, {"d": "M11 4a8 8 0 0 1 0 16H6.406A.406.406 0 0 1 6 19.594V4.406A.406.406 0 0 1 6.406 4z"}),
    ],
    "letter-e": [
        (_Path, {"d": "M18 4H7a1 1 0 0 0-1 1v14a1 1 0 0 0 1 1h11"}),
        (_Path, {"d": "M6 12h8"}),
    ],
    "letter-f": [
        (_Path, {"d": "M6 12h8"}),
        (_Path, {"d": "M6 20V5a1 1 0 0 1 1-1h11"}),
    ],
    "letter-g": [
        (_Path, {"d": "M19 6.708a8 8 0 1 0-.526 11.126c.355-.333.526-.811.526-1.299V13a1 1 0 0 0-1-1h-4"}),
    ],
    "letter-h": [
        (_Path, {"d": "M18 20V4"}),
        (_Path, {"d": "M6 12h12"}),
        (_Path, {"d": "M6 20V4"}),
    ],
    "letter-i": [
        (_Path, {"d": "M12 20V4"}),
    ],
    "letter-j": [
        (_Path, {"d": "M17 4v11a5 5 0 0 1-10 0"}),
    ],
    "letter-k": [
        (_Path, {"d": "M17 4 6 15"}),
        (_Path, {"d": "M6 20V4"}),
        (_Path, {"d": "m9 12 8 8"}),
    ],
    "letter-l": [
        (_Path, {"d": "M6 4v15a1 1 0 0 0 1 1h11"}),
    ],
    "letter-m": [
        (_Path, {"d": "M4 20V4.253a.25.25 0 0 1 .454-.144l6.727 9.467a1 1 0 0 0 1.63 0l6.735-9.468a.25.25 0 0 1 .454.145V20"}),
    ],
    "letter-n": [
        (_Path, {"d": "M6 20V4.25a.25.25 0 0 1 .455-.143l11.09 15.786a.25.25 0 0 0 .455-.144V4"}),
    ],
    "letter-o": [
        (_Circle, {"cx": 12, "cy": 12, "r": 8}),
    ],
    "letter-p": [
        (_Path, {"d": "M6 12h8a4 4 0 0 0 0-8H7a1 1 0 0 0-1 1v15"}),
    ],
    "letter-q": [
        (_Circle, {"cx": 12, "cy": 12, "r": 8}),
        (_Path, {"d": "m20 20-5-5"}),
    ],
    "letter-r": [
        (_Path, {"d": "m10 12 8 8"}),
        (_Path, {"d": "M6 12h8a4 4 0 0 0 0-8H7a1 1 0 0 0-1 1v15"}),
    ],
    "letter-s": [
        (_Path, {"d": "M17 4h-7a4 4 0 0 0 0 8h4a4 4 0 0 1 0 8H6"}),
    ],
    "letter-spacing": [
        (_Path, {"d": "M15 14H9"}),
        (_Path, {"d": "M21 3v18"}),
        (_Path, {"d": "M3 3v18"}),
        (_Path, {"d": "m8 16 3.453-7.648a.6.6 0 0 1 1.094.001L16 16"}),
    ],
    "letter-t": [
        (_Path, {"d": "M12 20V4"}),
        (_Path, {"d": "M5 4h14"}),
    ],
    "letter-text": [
        (_Path, {"d": "M15 5h6"}),
        (_Path, {"d": "M15 12h6"}),
        (_Path, {"d": "M3 19h18"}),
        (_Path, {"d": "m3 12 3.553-7.724a.5.5 0 0 1 .894 0L11 12"}),
        (_Path, {"d": "M3.92 10h6.16"}),
    ],
    "letter-u": [
        (_Path, {"d": "M6 4v10a6 6 0 0 0 12 0V4"}),
    ],
    "letter-v": [
        (_Path, {"d": "m6 4 5.765 15.835a.25.25 0 0 0 .47 0L18 4"}),
    ],
    "letter-w": [
        (_Path, {"d": "m21 4-4.794 15.821a.25.25 0 0 1-.471.021l-3.503-8.685a.25.25 0 0 0-.464 0l-3.503 8.685a.25.25 0 0 1-.47-.021L3 4"}),
    ],
    "letter-x": [
        (_Path, {"d": "M18 4 6 20"}),
        (_Path, {"d": "m6 4 12 16"}),
    ],
    "letter-y": [
        (_Path, {"d": "M12 12v8"}),
        (_Path, {"d": "m6 4 6 8 6-8"}),
    ],
    "letter-z": [
        (_Path, {"d": "M6 4h11.5a.5.5 0 0 1 .387.817L6.114 19.183a.5.5 0 0 0 .387.817H18"}),
    ],
    "letters": [
        (_Path, {"d": "M15 8H9"}),
        (_Path, {"d": "M21 15.354a4 4 0 1 0 0 5.292"}),
        (_Path, {"d": "M3 18h4a2 2 0 0 1 0 4H3.5a.5.5 0 0 1-.5-.5v-7a.5.5 0 0 1 .5-.5H6a2 2 0 0 1 0 4"}),
        (_Path, {"d": "m8 10 3.453-7.648a.6.6 0 0 1 1.094 0L16 10"}),
    ],
    "library": [
        (_Path, {"d": "m16 6 4 14"}),
        (_Path, {"d": "M12 6v14"}),
        (_Path, {"d": "M8 8v12"}),
        (_Path, {"d": "M4 4v16"}),
    ],
    "library-big": [
        (_Rect, {"width": 8, "height": 18, "x": 3, "y": 3, "rx": 1}),
        (_Path, {"d": "M7 3v18"}),
        (_Path, {"d": "M20.4 18.9c.2.5-.1 1.1-.6 1.3l-1.9.7c-.5.2-1.1-.1-1.3-.6L11.1 5.1c-.2-.5.1-1.1.6-1.3l1.9-.7c.5-.2 1.1.1 1.3.6Z"}),
    ],
    "library-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 7v10"}),
        (_Path, {"d": "M11 7v10"}),
        (_Path, {"d": "m15 7 2 10"}),
    ],
    "life-buoy": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m4.93 4.93 4.24 4.24"}),
        (_Path, {"d": "m14.83 9.17 4.24-4.24"}),
        (_Path, {"d": "m14.83 14.83 4.24 4.24"}),
        (_Path, {"d": "m9.17 14.83-4.24 4.24"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
    ],
    "lifebuoy": [
        (_Path, {"d": "M16.712 4.33a9.027 9.027 0 0 1 1.652 1.306c.51.51.944 1.064 1.306 1.652M16.712 4.33l-3.448 4.138m3.448-4.138a9.014 9.014 0 0 0-9.424 0M19.67 7.288l-4.138 3.448m4.138-3.448a9.014 9.014 0 0 1 0 9.424m-4.138-5.976a3.736 3.736 0 0 0-.88-1.388 3.737 3.737 0 0 0-1.388-.88m2.268 2.268a3.765 3.765 0 0 1 0 2.528m-2.268-4.796a3.765 3.765 0 0 0-2.528 0m4.796 4.796c-.181.506-.475.982-.88 1.388a3.736 3.736 0 0 1-1.388.88m2.268-2.268 4.138 3.448m0 0a9.027 9.027 0 0 1-1.306 1.652c-.51.51-1.064.944-1.652 1.306m0 0-3.448-4.138m3.448 4.138a9.014 9.014 0 0 1-9.424 0m5.976-4.138a3.765 3.765 0 0 1-2.528 0m0 0a3.736 3.736 0 0 1-1.388-.88 3.737 3.737 0 0 1-.88-1.388m2.268 2.268L7.288 19.67m0 0a9.024 9.024 0 0 1-1.652-1.306 9.027 9.027 0 0 1-1.306-1.652m0 0 4.138-3.448M4.33 16.712a9.014 9.014 0 0 1 0-9.424m4.138 5.976a3.765 3.765 0 0 1 0-2.528m0 0c.181-.506.475-.982.88-1.388a3.736 3.736 0 0 1 1.388-.88m-2.268 2.268L4.33 7.288m6.406 1.18L7.288 4.33m0 0a9.024 9.024 0 0 0-1.652 1.306A9.025 9.025 0 0 0 4.33 7.288"}),
    ],
    "ligature": [
        (_Path, {"d": "M14 12h2v8"}),
        (_Path, {"d": "M14 20h4"}),
        (_Path, {"d": "M6 12h4"}),
        (_Path, {"d": "M6 20h4"}),
        (_Path, {"d": "M8 20V8a4 4 0 0 1 7.464-2"}),
    ],
    "light-bulb": [
        (_Path, {"d": "M12 18v-5.25m0 0a6.01 6.01 0 0 0 1.5-.189m-1.5.189a6.01 6.01 0 0 1-1.5-.189m3.75 7.478a12.06 12.06 0 0 1-4.5 0m3.75 2.383a14.406 14.406 0 0 1-3 0M14.25 18v-.192c0-.983.658-1.823 1.508-2.316a7.5 7.5 0 1 0-7.517 0c.85.493 1.509 1.333 1.509 2.316V18"}),
    ],
    "lightbulb": [
        (_Path, {"d": "M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"}),
        (_Path, {"d": "M9 18h6"}),
        (_Path, {"d": "M10 22h4"}),
    ],
    "lightbulb-off": [
        (_Path, {"d": "M16.8 11.2c.8-.9 1.2-2 1.2-3.2a6 6 0 0 0-9.3-5"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M6.3 6.3a4.67 4.67 0 0 0 1.2 5.2c.7.7 1.3 1.5 1.5 2.5"}),
        (_Path, {"d": "M9 18h6"}),
        (_Path, {"d": "M10 22h4"}),
    ],
    "lighthouse": [
        (_Path, {"d": "M12 3V2"}),
        (_Path, {"d": "M16.066 16.865 7 22l2-11V6a3 3 0 0 1 6 0v5l2 11"}),
        (_Path, {"d": "m19.792 4.5.866-.5"}),
        (_Path, {"d": "m19.797 13.5.866.5"}),
        (_Path, {"d": "M21 9h1"}),
        (_Path, {"d": "M3 9H2"}),
        (_Path, {"d": "m4.203 13.5-.866.5"}),
        (_Path, {"d": "M4.208 4.5 3.342 4"}),
        (_Path, {"d": "M5.5 22h13"}),
        (_Path, {"d": "m7.932 16.875 7.377-4.178"}),
        (_Path, {"d": "M8 11h8"}),
        (_Path, {"d": "M8 7h8"}),
    ],
    "line-chart": [
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "m19 9-5 5-4-4-3 3"}),
    ],
    "line-dot-bottom-vertical": [
        (_Path, {"d": "M12 3v12"}),
        (_Circle, {"cx": 12, "cy": 18, "r": 3}),
    ],
    "line-dot-left-horizontal": [
        (_Path, {"d": "M9 12h12"}),
        (_Circle, {"cx": 6, "cy": 12, "r": 3}),
    ],
    "line-dot-right-horizontal": [
        (_Path, {"d": "M3 12h12"}),
        (_Circle, {"cx": 18, "cy": 12, "r": 3}),
    ],
    "line-dot-top-vertical": [
        (_Path, {"d": "M12 9v12"}),
        (_Circle, {"cx": 12, "cy": 6, "r": 3}),
    ],
    "line-height": [
        (_Path, {"d": "M15 14H9"}),
        (_Path, {"d": "M21 21H3"}),
        (_Path, {"d": "M21 3H3"}),
        (_Path, {"d": "m8 16 3.453-7.648a.6.6 0 0 1 1.094.001L16 16"}),
    ],
    "line-squiggle": [
        (_Path, {"d": "M7 3.5c5-2 7 2.5 3 4C1.5 10 2 15 5 16c5 2 9-10 14-7s.5 13.5-4 12c-5-2.5.5-11 6-2"}),
    ],
    "line-style": [
        (_Path, {"d": "M11 5h2"}),
        (_Path, {"d": "M15 12h6"}),
        (_Path, {"d": "M19 5h2"}),
        (_Path, {"d": "M3 12h6"}),
        (_Path, {"d": "M3 19h18"}),
        (_Path, {"d": "M3 5h2"}),
    ],
    "link": [
        (_Path, {"d": "m11 6 1.5-1.5a5 5 0 0 1 8.415 3.51A5 5 0 0 1 19.5 11.5L18 13"}),
        (_Path, {"d": "m13 18-1.5 1.5a5 5 0 0 1-8.415-3.51A5 5 0 0 1 4.5 12.5L6 11"}),
        (_Path, {"d": "m9 15 6-6"}),
    ],
    "link-2": [
        (_Path, {"d": "M9 17H7A5 5 0 0 1 7 7h2"}),
        (_Path, {"d": "M15 7h2a5 5 0 1 1 0 10h-2"}),
        (_Line, {"x1": 8, "x2": 16, "y1": 12, "y2": 12}),
    ],
    "link-2-off": [
        (_Path, {"d": "M9 17H7A5 5 0 0 1 7 7"}),
        (_Path, {"d": "M15 7h2a5 5 0 0 1 4 8"}),
        (_Line, {"x1": 8, "x2": 12, "y1": 12, "y2": 12}),
        (_Line, {"x1": 2, "x2": 22, "y1": 2, "y2": 22}),
    ],
    "link-broken": [
        (_Path, {"d": "m11 6 1.5-1.5a5 5 0 0 1 8.415 3.51A5 5 0 0 1 19.5 11.5L18 13"}),
        (_Path, {"d": "m13 18-1.5 1.5a5 5 0 0 1-8.415-3.51A5 5 0 0 1 4.5 12.5L6 11"}),
        (_Path, {"d": "M17 20v2"}),
        (_Path, {"d": "M2 7h2"}),
        (_Path, {"d": "M20 17h2"}),
        (_Path, {"d": "M7 2v2"}),
    ],
    "link-horizontal": [
        (_Path, {"d": "M9 17H7A5 5 0 0 1 7 7h2"}),
        (_Path, {"d": "M15 7h2a5 5 0 1 1 0 10h-2"}),
        (_Line, {"x1": 8, "x2": 16, "y1": 12, "y2": 12}),
    ],
    "link-horizontal-broken": [
        (_Path, {"d": "M15 7h2a5 5 0 0 1 0 10h-2m-6 0H7A5 5 0 0 1 7 7h2"}),
    ],
    "link-horizontal-off": [
        (_Path, {"d": "M9 17H7A5 5 0 0 1 7 7"}),
        (_Path, {"d": "M15 7h2a5 5 0 0 1 4 8"}),
        (_Line, {"x1": 8, "x2": 12, "y1": 12, "y2": 12}),
        (_Line, {"x1": 2, "x2": 22, "y1": 2, "y2": 22}),
    ],
    "link-interlocked": [
        (_Path, {"d": "M10 13a5 5 0 0 0 7.54.54l2-2a5 5 0 0 0-7.07-7.07l-.72.71"}),
        (_Path, {"d": "M14 11a5 5 0 0 0-7.54-.54l-2 2a5 5 0 0 0 7.07 7.07l.71-.71"}),
    ],
    "link-off": [
        (_Path, {"d": "M11.328 5.672 12.5 4.5a5 5 0 0 1 8.415 3.51A5 5 0 0 1 19.5 11.5l-1.172 1.172"}),
        (_Path, {"d": "m13 18-1.5 1.5a5 5 0 0 1-8.415-3.51A5 5 0 0 1 4.5 12.5L6 11"}),
        (_Path, {"d": "M14.828 9.172 15 9"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "m9 15 3-3"}),
    ],
    "link-slash": [
        (_Path, {"d": "M13.181 8.68a4.503 4.503 0 0 1 1.903 6.405m-9.768-2.782L3.56 14.06a4.5 4.5 0 0 0 6.364 6.365l3.129-3.129m5.614-5.615 1.757-1.757a4.5 4.5 0 0 0-6.364-6.365l-4.5 4.5c-.258.26-.479.541-.661.84m1.903 6.405a4.495 4.495 0 0 1-1.242-.88 4.483 4.483 0 0 1-1.062-1.683m6.587 2.345 5.907 5.907m-5.907-5.907L8.898 8.898M2.991 2.99 8.898 8.9"}),
    ],
    "list": [
        (_Path, {"d": "M3 5h.01"}),
        (_Path, {"d": "M3 12h.01"}),
        (_Path, {"d": "M3 19h.01"}),
        (_Path, {"d": "M8 5h13"}),
        (_Path, {"d": "M8 12h13"}),
        (_Path, {"d": "M8 19h13"}),
    ],
    "list-bullet": [
        (_Path, {"d": "M8.25 6.75h12M8.25 12h12m-12 5.25h12M3.75 6.75h.007v.008H3.75V6.75Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0ZM3.75 12h.007v.008H3.75V12Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm-.375 5.25h.007v.008H3.75v-.008Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"}),
    ],
    "list-check": [
        (_Path, {"d": "M16 5H3"}),
        (_Path, {"d": "M16 12H3"}),
        (_Path, {"d": "M11 19H3"}),
        (_Path, {"d": "m15 18 2 2 4-4"}),
    ],
    "list-checks": [
        (_Path, {"d": "M13 5h8"}),
        (_Path, {"d": "M13 12h8"}),
        (_Path, {"d": "M13 19h8"}),
        (_Path, {"d": "m3 17 2 2 4-4"}),
        (_Path, {"d": "m3 7 2 2 4-4"}),
    ],
    "list-chevrons-down-up": [
        (_Path, {"d": "M3 5h8"}),
        (_Path, {"d": "M3 12h8"}),
        (_Path, {"d": "M3 19h8"}),
        (_Path, {"d": "m15 5 3 3 3-3"}),
        (_Path, {"d": "m15 19 3-3 3 3"}),
    ],
    "list-chevrons-up-down": [
        (_Path, {"d": "M3 5h8"}),
        (_Path, {"d": "M3 12h8"}),
        (_Path, {"d": "M3 19h8"}),
        (_Path, {"d": "m15 8 3-3 3 3"}),
        (_Path, {"d": "m15 16 3 3 3-3"}),
    ],
    "list-clock": [
        (_Path, {"d": "M17 13.5v1.7l1 .625"}),
        (_Path, {"d": "M3 12h5.341"}),
        (_Path, {"d": "M3 19h5.462"}),
        (_Path, {"d": "M3 5h18"}),
        (_Circle, {"cx": 17, "cy": 15, "r": 5}),
    ],
    "list-collapse": [
        (_Path, {"d": "M10 5h11"}),
        (_Path, {"d": "M10 12h11"}),
        (_Path, {"d": "M10 19h11"}),
        (_Path, {"d": "m3 10 3-3-3-3"}),
        (_Path, {"d": "m3 20 3-3-3-3"}),
    ],
    "list-end": [
        (_Path, {"d": "M16 5H3"}),
        (_Path, {"d": "M16 12H3"}),
        (_Path, {"d": "M9 19H3"}),
        (_Path, {"d": "m16 16-3 3 3 3"}),
        (_Path, {"d": "M21 5v12a2 2 0 0 1-2 2h-6"}),
    ],
    "list-filter": [
        (_Path, {"d": "M2 5h20"}),
        (_Path, {"d": "M6 12h12"}),
        (_Path, {"d": "M9 19h6"}),
    ],
    "list-filter-plus": [
        (_Path, {"d": "M12 5H2"}),
        (_Path, {"d": "M6 12h12"}),
        (_Path, {"d": "M9 19h6"}),
        (_Path, {"d": "M16 5h6"}),
        (_Path, {"d": "M19 8V2"}),
    ],
    "list-indent-decrease": [
        (_Path, {"d": "M21 5H11"}),
        (_Path, {"d": "M21 12H11"}),
        (_Path, {"d": "M21 19H11"}),
        (_Path, {"d": "m7 8-4 4 4 4"}),
    ],
    "list-indent-increase": [
        (_Path, {"d": "M21 5H11"}),
        (_Path, {"d": "M21 12H11"}),
        (_Path, {"d": "M21 19H11"}),
        (_Path, {"d": "m3 8 4 4-4 4"}),
    ],
    "list-minus": [
        (_Path, {"d": "M16 5H3"}),
        (_Path, {"d": "M11 12H3"}),
        (_Path, {"d": "M16 19H3"}),
        (_Path, {"d": "M21 12h-6"}),
    ],
    "list-music": [
        (_Path, {"d": "M16 5H3"}),
        (_Path, {"d": "M11 12H3"}),
        (_Path, {"d": "M11 19H3"}),
        (_Path, {"d": "M21 16V5"}),
        (_Circle, {"cx": 18, "cy": 16, "r": 3}),
    ],
    "list-ordered": [
        (_Path, {"d": "M11 5h10"}),
        (_Path, {"d": "M11 12h10"}),
        (_Path, {"d": "M11 19h10"}),
        (_Path, {"d": "M4 4h1v5"}),
        (_Path, {"d": "M4 9h2"}),
        (_Path, {"d": "M6.5 20H3.4c0-1 2.6-1.925 2.6-3.5a1.5 1.5 0 0 0-2.6-1.02"}),
    ],
    "list-plus": [
        (_Path, {"d": "M16 5H3"}),
        (_Path, {"d": "M11 12H3"}),
        (_Path, {"d": "M16 19H3"}),
        (_Path, {"d": "M18 9v6"}),
        (_Path, {"d": "M21 12h-6"}),
    ],
    "list-restart": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M7 12H3"}),
        (_Path, {"d": "M7 19H3"}),
        (_Path, {"d": "M12 18a5 5 0 0 0 9-3 4.5 4.5 0 0 0-4.5-4.5c-1.33 0-2.54.54-3.41 1.41L11 14"}),
        (_Path, {"d": "M11 10v4h4"}),
    ],
    "list-sort-ascending": [
        (_Path, {"d": "M3 19h18"}),
        (_Path, {"d": "M15 12H3"}),
        (_Path, {"d": "M9 5H3"}),
    ],
    "list-sort-descending": [
        (_Path, {"d": "M15 12H3"}),
        (_Path, {"d": "M3 5h18"}),
        (_Path, {"d": "M9 19H3"}),
    ],
    "list-start": [
        (_Path, {"d": "M3 5h6"}),
        (_Path, {"d": "M3 12h13"}),
        (_Path, {"d": "M3 19h13"}),
        (_Path, {"d": "m16 8-3-3 3-3"}),
        (_Path, {"d": "M21 19V7a2 2 0 0 0-2-2h-6"}),
    ],
    "list-todo": [
        (_Path, {"d": "M13 5h8"}),
        (_Path, {"d": "M13 12h8"}),
        (_Path, {"d": "M13 19h8"}),
        (_Path, {"d": "m3 17 2 2 4-4"}),
        (_Rect, {"x": 3, "y": 4, "width": 6, "height": 6, "rx": 1}),
    ],
    "list-tree": [
        (_Path, {"d": "M8 5h13"}),
        (_Path, {"d": "M13 12h8"}),
        (_Path, {"d": "M13 19h8"}),
        (_Path, {"d": "M3 10a2 2 0 0 0 2 2h3"}),
        (_Path, {"d": "M3 5v12a2 2 0 0 0 2 2h3"}),
    ],
    "list-video": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M10 12H3"}),
        (_Path, {"d": "M10 19H3"}),
        (_Path, {"d": "M15 12.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997a1 1 0 0 1-1.517-.86z"}),
    ],
    "list-x": [
        (_Path, {"d": "M16 5H3"}),
        (_Path, {"d": "M11 12H3"}),
        (_Path, {"d": "M16 19H3"}),
        (_Path, {"d": "m15.5 9.5 5 5"}),
        (_Path, {"d": "m20.5 9.5-5 5"}),
    ],
    "list-x-corner": [
        (_Path, {"d": "m15 16 5 5"}),
        (_Path, {"d": "M16 12H3"}),
        (_Path, {"d": "M16 5H3"}),
        (_Path, {"d": "m20 16-5 5"}),
        (_Path, {"d": "M3 19h8.5"}),
    ],
    "loader": [
        (_Path, {"d": "M12 2v4"}),
        (_Path, {"d": "m16.2 7.8 2.9-2.9"}),
        (_Path, {"d": "M18 12h4"}),
        (_Path, {"d": "m16.2 16.2 2.9 2.9"}),
        (_Path, {"d": "M12 18v4"}),
        (_Path, {"d": "m4.9 19.1 2.9-2.9"}),
        (_Path, {"d": "M2 12h4"}),
        (_Path, {"d": "m4.9 4.9 2.9 2.9"}),
    ],
    "loader-2": [
        (_Path, {"d": "M21 12a9 9 0 1 1-6.219-8.56"}),
    ],
    "loader-circle": [
        (_Path, {"d": "M21 12a9 9 0 1 1-6.219-8.56"}),
    ],
    "loader-pinwheel": [
        (_Path, {"d": "M17 3.34A5 5 0 1 1 12 12a5 5 0 1 0-5 8.66"}),
        (_Path, {"d": "M22 12a5 5 0 0 1-10 0 5 5 0 0 0-10 0"}),
        (_Path, {"d": "M7 3.34A5 5 0 1 1 12 12a5 5 0 1 0 5 8.66"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "locate": [
        (_Line, {"x1": 2, "x2": 5, "y1": 12, "y2": 12}),
        (_Line, {"x1": 19, "x2": 22, "y1": 12, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12, "y1": 2, "y2": 5}),
        (_Line, {"x1": 12, "x2": 12, "y1": 19, "y2": 22}),
        (_Circle, {"cx": 12, "cy": 12, "r": 7}),
    ],
    "locate-fixed": [
        (_Line, {"x1": 2, "x2": 5, "y1": 12, "y2": 12}),
        (_Line, {"x1": 19, "x2": 22, "y1": 12, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12, "y1": 2, "y2": 5}),
        (_Line, {"x1": 12, "x2": 12, "y1": 19, "y2": 22}),
        (_Circle, {"cx": 12, "cy": 12, "r": 7}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
    ],
    "locate-off": [
        (_Path, {"d": "M12 19v3"}),
        (_Path, {"d": "M12 2v3"}),
        (_Path, {"d": "M18.89 13.24a7 7 0 0 0-8.13-8.13"}),
        (_Path, {"d": "M19 12h3"}),
        (_Path, {"d": "M2 12h3"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M7.05 7.05a7 7 0 0 0 9.9 9.9"}),
    ],
    "location-edit": [
        (_Path, {"d": "M17.97 9.304A8 8 0 0 0 2 10c0 4.69 4.887 9.562 7.022 11.468"}),
        (_Path, {"d": "M21.378 16.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
        (_Circle, {"cx": 10, "cy": 10, "r": 3}),
    ],
    "lock": [
        (_Rect, {"width": 18, "height": 11, "x": 3, "y": 11, "rx": 2, "ry": 2}),
        (_Path, {"d": "M7 11V7a5 5 0 0 1 10 0v4"}),
    ],
    "lock-closed": [
        (_Path, {"d": "M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"}),
    ],
    "lock-keyhole": [
        (_Circle, {"cx": 12, "cy": 16, "r": 1}),
        (_Rect, {"x": 3, "y": 10, "width": 18, "height": 12, "rx": 2}),
        (_Path, {"d": "M7 10V7a5 5 0 0 1 10 0v3"}),
    ],
    "lock-keyhole-open": [
        (_Circle, {"cx": 12, "cy": 16, "r": 1}),
        (_Rect, {"width": 18, "height": 12, "x": 3, "y": 10, "rx": 2}),
        (_Path, {"d": "M7 10V7a5 5 0 0 1 9.33-2.5"}),
    ],
    "lock-open": [
        (_Rect, {"width": 18, "height": 11, "x": 3, "y": 11, "rx": 2, "ry": 2}),
        (_Path, {"d": "M7 11V7a5 5 0 0 1 9.9-1"}),
    ],
    "log-in": [
        (_Path, {"d": "m10 17 5-5-5-5"}),
        (_Path, {"d": "M15 12H3"}),
        (_Path, {"d": "M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"}),
    ],
    "log-out": [
        (_Path, {"d": "m16 17 5-5-5-5"}),
        (_Path, {"d": "M21 12H9"}),
        (_Path, {"d": "M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"}),
    ],
    "logs": [
        (_Path, {"d": "M3 5h1"}),
        (_Path, {"d": "M3 12h1"}),
        (_Path, {"d": "M3 19h1"}),
        (_Path, {"d": "M8 5h1"}),
        (_Path, {"d": "M8 12h1"}),
        (_Path, {"d": "M8 19h1"}),
        (_Path, {"d": "M13 5h8"}),
        (_Path, {"d": "M13 12h8"}),
        (_Path, {"d": "M13 19h8"}),
    ],
    "lollipop": [
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
        (_Path, {"d": "m21 21-4.3-4.3"}),
        (_Path, {"d": "M11 11a2 2 0 0 0 4 0 4 4 0 0 0-8 0 6 6 0 0 0 12 0"}),
    ],
    "luggage": [
        (_Path, {"d": "M6 20a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M8 18V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v14"}),
        (_Path, {"d": "M10 20h4"}),
        (_Circle, {"cx": 16, "cy": 20, "r": 2}),
        (_Circle, {"cx": 8, "cy": 20, "r": 2}),
    ],
    "m-square": [
        (_Path, {"d": "M8 16.001v-7.5a.5.5 0 0 1 .9-.3l2.7 3.599a.5.5 0 0 0 .8 0l2.7-3.6a.5.5 0 0 1 .9.3v7.501"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "magnet": [
        (_Path, {"d": "m12 15 4 4"}),
        (_Path, {"d": "M2.352 10.648a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l6.029-6.029a1 1 0 1 1 3 3l-6.029 6.029a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l6.365-6.367A1 1 0 0 0 8.716 4.282z"}),
        (_Path, {"d": "m5 8 4 4"}),
    ],
    "magnifying-glass": [
        (_Path, {"d": "m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.607 10.607Z"}),
    ],
    "magnifying-glass-circle": [
        (_Path, {"d": "m15.75 15.75-2.489-2.489m0 0a3.375 3.375 0 1 0-4.773-4.773 3.375 3.375 0 0 0 4.774 4.774ZM21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"}),
    ],
    "magnifying-glass-minus": [
        (_Path, {"d": "m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.607 10.607ZM13.5 10.5h-6"}),
    ],
    "magnifying-glass-plus": [
        (_Path, {"d": "m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.607 10.607ZM10.5 7.5v6m3-3h-6"}),
    ],
    "mail": [
        (_Path, {"d": "m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"}),
        (_Rect, {"x": 2, "y": 4, "width": 20, "height": 16, "rx": 2}),
    ],
    "mail-alert": [
        (_Path, {"d": "M22 10.5V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12c0 1.1.9 2 2 2h12.5"}),
        (_Path, {"d": "m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "M20 14v4"}),
        (_Path, {"d": "M20 22v.01"}),
    ],
    "mail-badge": [
        (_Path, {"d": "M22 7.7V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h8.25"}),
        (_Path, {"d": "M12 12.996a1.94 1.94 0 0 1-1.03-.296L2 7"}),
        (_Path, {"d": "m20.69 16.479 1.29 4.88a.5.5 0 0 1-.698.591l-1.843-.849a1 1 0 0 0-.879.001l-1.846.85a.5.5 0 0 1-.692-.593l1.29-4.88"}),
        (_Circle, {"cx": 19, "cy": 14, "r": 3}),
    ],
    "mail-check": [
        (_Path, {"d": "M22 13V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12c0 1.1.9 2 2 2h8"}),
        (_Path, {"d": "m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
    ],
    "mail-clock": [
        (_Path, {"d": "M17 15.5v1.7l1 .625"}),
        (_Path, {"d": "m22 7-2.244 1.43"}),
        (_Path, {"d": "M22 9.516V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h4.512"}),
        (_Path, {"d": "M9.62 11.848 2 7"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 5}),
    ],
    "mail-dot": [
        (_Path, {"d": "M12.674 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-4.675"}),
        (_Path, {"d": "m2 7 9 5.701a2 2 0 0 0 2 0l1.084-.686"}),
        (_Circle, {"cx": 19, "cy": 7, "r": 3}),
    ],
    "mail-exclamation-point": [
        (_Path, {"d": "M22 10.5V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12c0 1.1.9 2 2 2h12.5"}),
        (_Path, {"d": "m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "M20 14v4"}),
        (_Path, {"d": "M20 22v.01"}),
    ],
    "mail-minus": [
        (_Path, {"d": "M22 15V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12c0 1.1.9 2 2 2h8"}),
        (_Path, {"d": "m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "M16 19h6"}),
    ],
    "mail-open": [
        (_Path, {"d": "M21.2 8.4c.5.38.8.97.8 1.6v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V10a2 2 0 0 1 .8-1.6l8-6a2 2 0 0 1 2.4 0z"}),
        (_Path, {"d": "m22 10-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 10"}),
    ],
    "mail-pen": [
        (_Path, {"d": "M15.363 17.634a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506l3.013-3.009a1 1 0 1 0-3.004-3.004z"}),
        (_Path, {"d": "M22 10.38V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h6.25"}),
        (_Path, {"d": "m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"}),
    ],
    "mail-plus": [
        (_Path, {"d": "M22 13V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12c0 1.1.9 2 2 2h8"}),
        (_Path, {"d": "m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M16 19h6"}),
    ],
    "mail-question": [
        (_Path, {"d": "M22 10.35V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12.3"}),
        (_Path, {"d": "m22 7-8.97 5.7a2 2 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "M20 18.5c.5-1 2-1 2-2.5a2 2 0 0 0-2-2 2.5 2.5 0 0 0-2 1"}),
        (_Path, {"d": "M20 22h.01"}),
    ],
    "mail-question-mark": [
        (_Path, {"d": "M22 10.35V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12.3"}),
        (_Path, {"d": "m22 7-8.97 5.7a2 2 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "M20 18.5c.5-1 2-1 2-2.5a2 2 0 0 0-2-2 2.5 2.5 0 0 0-2 1"}),
        (_Path, {"d": "M20 22h.01"}),
    ],
    "mail-search": [
        (_Path, {"d": "M22 12.5V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12c0 1.1.9 2 2 2h7.5"}),
        (_Path, {"d": "m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "M18 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Path, {"d": "m22 22-1.5-1.5"}),
    ],
    "mail-send": [
        (_Path, {"d": "M21.317 14.035a.5.5 0 0 1 .649.647l-2.75 7a.5.5 0 0 1-.928.01l-1.012-2.428a1 1 0 0 0-.54-.54l-2.427-1.008a.5.5 0 0 1 .008-.927z"}),
        (_Path, {"d": "M22 10V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h6.93"}),
        (_Path, {"d": "m22 7-8.97 5.7a2 2 0 0 1-2.06 0L2 7"}),
    ],
    "mail-warning": [
        (_Path, {"d": "M22 10.5V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12c0 1.1.9 2 2 2h12.5"}),
        (_Path, {"d": "m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"}),
        (_Path, {"d": "M20 14v4"}),
        (_Path, {"d": "M20 22v.01"}),
    ],
    "mail-x": [
        (_Path, {"d": "M22 12.532V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h8.792"}),
        (_Path, {"d": "m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"}),
        (_Path, {"d": "m16.5 16.5 5 5"}),
        (_Path, {"d": "m21.5 16.5-5 5"}),
    ],
    "mailbox": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9.5C2 7 4 5 6.5 5H18c2.2 0 4 1.8 4 4z"}),
        (_Polyline, {"points": "15,9 18,9 18,11"}),
        (_Path, {"d": "M6.5 5C9 5 11 7 11 9.5V17a2 2 0 0 1-2 2"}),
        (_Line, {"x1": 6, "x2": 7, "y1": 10, "y2": 10}),
    ],
    "mails": [
        (_Path, {"d": "M17 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 1-1.732"}),
        (_Path, {"d": "m22 5.5-6.419 4.179a2 2 0 0 1-2.162 0L7 5.5"}),
        (_Rect, {"x": 7, "y": 3, "width": 15, "height": 12, "rx": 2}),
    ],
    "mango": [
        (_Path, {"d": "m17 6 3-3"}),
        (_Path, {"d": "M7 22a4 4 0 0 1-2.62-7.023A2 2 0 0 0 5 13.383V10a8 8 0 1 1 16 0A12 12 0 0 1 9 22z"}),
    ],
    "map": [
        (_Path, {"d": "M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"}),
        (_Path, {"d": "M15 5.764v15"}),
        (_Path, {"d": "M9 3.236v15"}),
    ],
    "map-minus": [
        (_Path, {"d": "m11 19-1.106-.552a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0l4.212 2.106a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619V14"}),
        (_Path, {"d": "M15 5.764V14"}),
        (_Path, {"d": "M21 18h-6"}),
        (_Path, {"d": "M9 3.236v15"}),
    ],
    "map-pin": [
        (_Path, {"d": "M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
    ],
    "map-pin-check": [
        (_Path, {"d": "M19.43 12.935c.357-.967.57-1.955.57-2.935a8 8 0 0 0-16 0c0 4.993 5.539 10.193 7.399 11.799a1 1 0 0 0 1.202 0 32 32 0 0 0 .813-.728"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "m16 18 2 2 4-4"}),
    ],
    "map-pin-check-inside": [
        (_Path, {"d": "M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"}),
        (_Path, {"d": "m9 10 2 2 4-4"}),
    ],
    "map-pin-house": [
        (_Path, {"d": "M15 22a1 1 0 0 1-1-1v-4a1 1 0 0 1 .445-.832l3-2a1 1 0 0 1 1.11 0l3 2A1 1 0 0 1 22 17v4a1 1 0 0 1-1 1z"}),
        (_Path, {"d": "M18 10a8 8 0 0 0-16 0c0 4.993 5.539 10.193 7.399 11.799a1 1 0 0 0 .601.2"}),
        (_Path, {"d": "M18 22v-3"}),
        (_Circle, {"cx": 10, "cy": 10, "r": 3}),
    ],
    "map-pin-minus": [
        (_Path, {"d": "M18.977 14C19.6 12.701 20 11.343 20 10a8 8 0 0 0-16 0c0 4.993 5.539 10.193 7.399 11.799a1 1 0 0 0 1.202 0 32 32 0 0 0 .824-.738"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "M16 18h6"}),
    ],
    "map-pin-minus-inside": [
        (_Path, {"d": "M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"}),
        (_Path, {"d": "M9 10h6"}),
    ],
    "map-pin-off": [
        (_Path, {"d": "M12.75 7.09a3 3 0 0 1 2.16 2.16"}),
        (_Path, {"d": "M17.072 17.072c-1.634 2.17-3.527 3.912-4.471 4.727a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 1.432-4.568"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8.475 2.818A8 8 0 0 1 20 10c0 1.183-.31 2.377-.81 3.533"}),
        (_Path, {"d": "M9.13 9.13a3 3 0 0 0 3.74 3.74"}),
    ],
    "map-pin-pen": [
        (_Path, {"d": "M17.97 9.304A8 8 0 0 0 2 10c0 4.69 4.887 9.562 7.022 11.468"}),
        (_Path, {"d": "M21.378 16.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
        (_Circle, {"cx": 10, "cy": 10, "r": 3}),
    ],
    "map-pin-plus": [
        (_Path, {"d": "M19.914 11.105A7 7 0 0 0 20 10a8 8 0 0 0-16 0c0 4.993 5.539 10.193 7.399 11.799a1 1 0 0 0 1.202 0 32 32 0 0 0 .824-.738"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "M16 18h6"}),
        (_Path, {"d": "M19 15v6"}),
    ],
    "map-pin-plus-inside": [
        (_Path, {"d": "M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"}),
        (_Path, {"d": "M12 7v6"}),
        (_Path, {"d": "M9 10h6"}),
    ],
    "map-pin-search": [
        (_Path, {"d": "M12.248 21.969a1 1 0 0 1-.849-.17C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0q-.001.63-.112 1.262"}),
        (_Path, {"d": "m22 22-1.88-1.88"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "map-pin-x": [
        (_Path, {"d": "M19.752 11.901A7.8 7.8 0 0 0 20 10a8 8 0 0 0-16 0c0 4.993 5.539 10.193 7.399 11.799a1 1 0 0 0 1.202 0l.09-.077"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "m21.5 15.5-5 5"}),
        (_Path, {"d": "m21.5 20.5-5-5"}),
    ],
    "map-pin-x-inside": [
        (_Path, {"d": "M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"}),
        (_Path, {"d": "m14.5 7.5-5 5"}),
        (_Path, {"d": "m9.5 7.5 5 5"}),
    ],
    "map-pinned": [
        (_Path, {"d": "M18 8c0 3.613-3.869 7.429-5.393 8.795a1 1 0 0 1-1.214 0C9.87 15.429 6 11.613 6 8a6 6 0 0 1 12 0"}),
        (_Path, {"d": "M4.474 15h-.197a1 1 0 0 0-.969.753l-1.097 4.35a1.5 1.5 0 0 0 1.444 1.898L20.344 22a1.5 1.5 0 0 0 1.446-1.897l-1.098-4.35a1 1 0 0 0-.969-.753h-.197"}),
        (_Circle, {"cx": 12, "cy": 8, "r": 2}),
    ],
    "map-plus": [
        (_Path, {"d": "m11 19-1.106-.552a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0l4.212 2.106a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619V12"}),
        (_Path, {"d": "M15 5.764V12"}),
        (_Path, {"d": "M18 15v6"}),
        (_Path, {"d": "M21 18h-6"}),
        (_Path, {"d": "M9 3.236v15"}),
    ],
    "margin": [
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
        (_Path, {"d": "M21 6v12"}),
        (_Path, {"d": "M3 6v12"}),
        (_Path, {"d": "M6 21h12"}),
        (_Path, {"d": "M6 3h12"}),
    ],
    "margin-bottom": [
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
        (_Path, {"d": "M3 21h18"}),
    ],
    "margin-horizontal": [
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
        (_Path, {"d": "M21 3v18"}),
        (_Path, {"d": "M3 3v18"}),
    ],
    "margin-left": [
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
        (_Path, {"d": "M3 3v18"}),
    ],
    "margin-right": [
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
        (_Path, {"d": "M21 3v18"}),
    ],
    "margin-top": [
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
        (_Path, {"d": "M3 3h18"}),
    ],
    "margin-vertical": [
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
        (_Path, {"d": "M3 21h18"}),
        (_Path, {"d": "M3 3h18"}),
    ],
    "mars": [
        (_Path, {"d": "M16 3h5v5"}),
        (_Path, {"d": "m21 3-6.75 6.75"}),
        (_Circle, {"cx": 10, "cy": 14, "r": 6}),
    ],
    "mars-stroke": [
        (_Path, {"d": "m14 6 4 4"}),
        (_Path, {"d": "M17 3h4v4"}),
        (_Path, {"d": "m21 3-7.75 7.75"}),
        (_Circle, {"cx": 9, "cy": 15, "r": 6}),
    ],
    "martini": [
        (_Path, {"d": "M12 12 4.207 4.207A.707.707 0 0 1 4.707 3h14.586a.707.707 0 0 1 .5 1.207z"}),
        (_Path, {"d": "M12 12v10"}),
        (_Path, {"d": "M7 22h10"}),
    ],
    "maximize": [
        (_Path, {"d": "M8 3H5a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M21 8V5a2 2 0 0 0-2-2h-3"}),
        (_Path, {"d": "M3 16v3a2 2 0 0 0 2 2h3"}),
        (_Path, {"d": "M16 21h3a2 2 0 0 0 2-2v-3"}),
    ],
    "maximize-2": [
        (_Path, {"d": "M15 3h6v6"}),
        (_Path, {"d": "m21 3-7 7"}),
        (_Path, {"d": "m3 21 7-7"}),
        (_Path, {"d": "M9 21H3v-6"}),
    ],
    "medal": [
        (_Path, {"d": "M7.21 15 2.66 7.14a2 2 0 0 1 .13-2.2L4.4 2.8A2 2 0 0 1 6 2h12a2 2 0 0 1 1.6.8l1.6 2.14a2 2 0 0 1 .14 2.2L16.79 15"}),
        (_Path, {"d": "M11 12 5.12 2.2"}),
        (_Path, {"d": "m13 12 5.88-9.8"}),
        (_Path, {"d": "M8 7h8"}),
        (_Circle, {"cx": 12, "cy": 17, "r": 5}),
        (_Path, {"d": "M12 18v-2h-.5"}),
    ],
    "megaphone": [
        (_Path, {"d": "M11 6a13 13 0 0 0 8.4-2.8A1 1 0 0 1 21 4v12a1 1 0 0 1-1.6.8A13 13 0 0 0 11 14H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"}),
        (_Path, {"d": "M6 14a12 12 0 0 0 2.4 7.2 2 2 0 0 0 3.2-2.4A8 8 0 0 1 10 14"}),
        (_Path, {"d": "M8 6v8"}),
    ],
    "megaphone-off": [
        (_Path, {"d": "M11.636 6A13 13 0 0 0 19.4 3.2 1 1 0 0 1 21 4v11.344"}),
        (_Path, {"d": "M14.378 14.357A13 13 0 0 0 11 14H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h1"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M6 14a12 12 0 0 0 2.4 7.2 2 2 0 0 0 3.2-2.4A8 8 0 0 1 10 14"}),
        (_Path, {"d": "M8 8v6"}),
    ],
    "meh": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M8 16h8"}),
        (_Path, {"d": "M9 10V9"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "memory-stick": [
        (_Path, {"d": "M12 12v-2"}),
        (_Path, {"d": "M12 18v-2"}),
        (_Path, {"d": "M16 12v-2"}),
        (_Path, {"d": "M16 18v-2"}),
        (_Path, {"d": "M2 11h1.5"}),
        (_Path, {"d": "M20 18v-2"}),
        (_Path, {"d": "M20.5 11H22"}),
        (_Path, {"d": "M4 18v-2"}),
        (_Path, {"d": "M8 12v-2"}),
        (_Path, {"d": "M8 18v-2"}),
        (_Rect, {"x": 2, "y": 6, "width": 20, "height": 10, "rx": 2}),
    ],
    "menu": [
        (_Path, {"d": "M4 5h16"}),
        (_Path, {"d": "M4 12h16"}),
        (_Path, {"d": "M4 19h16"}),
    ],
    "menu-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 8h10"}),
        (_Path, {"d": "M7 12h10"}),
        (_Path, {"d": "M7 16h10"}),
    ],
    "merge": [
        (_Path, {"d": "m8 6 4-4 4 4"}),
        (_Path, {"d": "M12 2v10.3a4 4 0 0 1-1.172 2.872L4 22"}),
        (_Path, {"d": "m20 22-5-5"}),
    ],
    "message-circle": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
    ],
    "message-circle-alert": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M12 8v4"}),
        (_Path, {"d": "M12 16h.01"}),
    ],
    "message-circle-check": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
    ],
    "message-circle-code": [
        (_Path, {"d": "m10 9-3 3 3 3"}),
        (_Path, {"d": "m14 15 3-3-3-3"}),
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
    ],
    "message-circle-dashed": [
        (_Path, {"d": "M10.1 2.182a10 10 0 0 1 3.8 0"}),
        (_Path, {"d": "M13.9 21.818a10 10 0 0 1-3.8 0"}),
        (_Path, {"d": "M17.609 3.72a10 10 0 0 1 2.69 2.7"}),
        (_Path, {"d": "M2.182 13.9a10 10 0 0 1 0-3.8"}),
        (_Path, {"d": "M20.28 17.61a10 10 0 0 1-2.7 2.69"}),
        (_Path, {"d": "M21.818 10.1a10 10 0 0 1 0 3.8"}),
        (_Path, {"d": "M3.721 6.391a10 10 0 0 1 2.7-2.69"}),
        (_Path, {"d": "m6.163 21.117-2.906.85a1 1 0 0 1-1.236-1.169l.965-2.98"}),
    ],
    "message-circle-dashed-check": [
        (_Path, {"d": "M10.1 2.182a10 10 0 0 1 3.8 0"}),
        (_Path, {"d": "M13.9 21.818a10 10 0 0 1-3.8 0"}),
        (_Path, {"d": "M17.609 3.72a10 10 0 0 1 2.69 2.7"}),
        (_Path, {"d": "M2.182 13.9a10 10 0 0 1 0-3.8"}),
        (_Path, {"d": "M20.28 17.61a10 10 0 0 1-2.7 2.69"}),
        (_Path, {"d": "M21.818 10.1a10 10 0 0 1 0 3.8"}),
        (_Path, {"d": "M3.721 6.391a10 10 0 0 1 2.7-2.69"}),
        (_Path, {"d": "m6.163 21.117-2.906.85a1 1 0 0 1-1.236-1.169l.965-2.98"}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
    ],
    "message-circle-exclamation-point": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M12 8v4"}),
        (_Path, {"d": "M12 16h.01"}),
    ],
    "message-circle-heart": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M7.828 13.07A3 3 0 0 1 12 8.764a3 3 0 0 1 5.004 2.224 3 3 0 0 1-.832 2.083l-3.447 3.62a1 1 0 0 1-1.45-.001z"}),
    ],
    "message-circle-more": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M8 12h.01"}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M16 12h.01"}),
    ],
    "message-circle-off": [
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M4.93 4.929a10 10 0 0 0-1.938 11.412 2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 0 0 11.302-1.989"}),
        (_Path, {"d": "M8.35 2.69A10 10 0 0 1 21.3 15.65"}),
    ],
    "message-circle-plus": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "M12 8v8"}),
    ],
    "message-circle-question": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "message-circle-question-mark": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "message-circle-reply": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M8 12h6a2 2 0 0 1 2 2v1"}),
        (_Path, {"d": "m11 15-3-3 3-3"}),
    ],
    "message-circle-text": [
        (_Path, {"d": "M3.086 17.509a2 2 0 0 0-.094-1.167 10 10 0 1 1 4.777 4.719 2 2 0 0 0-1.099-.092l-3.413.998a1 1 0 0 1-1.236-1.168z"}),
        (_Path, {"d": "M8 12h9"}),
        (_Path, {"d": "M8 16h5"}),
        (_Path, {"d": "M8 8h7"}),
    ],
    "message-circle-warning": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "M12 8v4"}),
        (_Path, {"d": "M12 16h.01"}),
    ],
    "message-circle-x": [
        (_Path, {"d": "M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "message-square": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
    ],
    "message-square-alert": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M12 15h.01"}),
        (_Path, {"d": "M12 7v4"}),
    ],
    "message-square-check": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.7.7 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "m9 11 2 2 4-4"}),
    ],
    "message-square-code": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "m10 8-3 3 3 3"}),
        (_Path, {"d": "m14 14 3-3-3-3"}),
    ],
    "message-square-dashed": [
        (_Path, {"d": "M14 3h2"}),
        (_Path, {"d": "M16 19h-2"}),
        (_Path, {"d": "M2 12v-2"}),
        (_Path, {"d": "M2 16v5.286a.71.71 0 0 0 1.212.502l1.149-1.149"}),
        (_Path, {"d": "M20 19a2 2 0 0 0 2-2v-1"}),
        (_Path, {"d": "M22 10v2"}),
        (_Path, {"d": "M22 6V5a2 2 0 0 0-2-2"}),
        (_Path, {"d": "M4 3a2 2 0 0 0-2 2v1"}),
        (_Path, {"d": "M8 19h2"}),
        (_Path, {"d": "M8 3h2"}),
    ],
    "message-square-diff": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M10 15h4"}),
        (_Path, {"d": "M10 9h4"}),
        (_Path, {"d": "M12 7v4"}),
    ],
    "message-square-dot": [
        (_Path, {"d": "M12.7 3H4a2 2 0 0 0-2 2v16.286a.71.71 0 0 0 1.212.502l2.202-2.202A2 2 0 0 1 6.828 19H20a2 2 0 0 0 2-2v-4.7"}),
        (_Circle, {"cx": 19, "cy": 6, "r": 3}),
    ],
    "message-square-exclamation-point": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M12 15h.01"}),
        (_Path, {"d": "M12 7v4"}),
    ],
    "message-square-heart": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M7.5 9.5c0 .687.265 1.383.697 1.844l3.009 3.264a1.14 1.14 0 0 0 .407.314 1 1 0 0 0 .783-.004 1.14 1.14 0 0 0 .398-.31l3.008-3.264A2.77 2.77 0 0 0 16.5 9.5 2.5 2.5 0 0 0 12 8a2.5 2.5 0 0 0-4.5 1.5"}),
    ],
    "message-square-lock": [
        (_Path, {"d": "M22 8.5V5a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v16.286a.71.71 0 0 0 1.212.502l2.202-2.202A2 2 0 0 1 6.828 19H10"}),
        (_Path, {"d": "M20 15v-2a2 2 0 0 0-4 0v2"}),
        (_Rect, {"x": 14, "y": 15, "width": 8, "height": 5, "rx": 1}),
    ],
    "message-square-more": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M12 11h.01"}),
        (_Path, {"d": "M16 11h.01"}),
        (_Path, {"d": "M8 11h.01"}),
    ],
    "message-square-off": [
        (_Path, {"d": "M19 19H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.7.7 0 0 1 2 21.286V5a2 2 0 0 1 1.184-1.826"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8.656 3H20a2 2 0 0 1 2 2v11.344"}),
    ],
    "message-square-plus": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M12 8v6"}),
        (_Path, {"d": "M9 11h6"}),
    ],
    "message-square-quote": [
        (_Path, {"d": "M14 14a2 2 0 0 0 2-2V8h-2"}),
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M8 14a2 2 0 0 0 2-2V8H8"}),
    ],
    "message-square-reply": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.7.7 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M16 14v-1a2 2 0 0 0-2-2H8"}),
        (_Path, {"d": "m11 8-3 3 3 3"}),
    ],
    "message-square-share": [
        (_Path, {"d": "M12 3H4a2 2 0 0 0-2 2v16.286a.71.71 0 0 0 1.212.502l2.202-2.202A2 2 0 0 1 6.828 19H20a2 2 0 0 0 2-2v-4"}),
        (_Path, {"d": "M16 3h6v6"}),
        (_Path, {"d": "m16 9 6-6"}),
    ],
    "message-square-text": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M7 11h10"}),
        (_Path, {"d": "M7 15h6"}),
        (_Path, {"d": "M7 7h8"}),
    ],
    "message-square-warning": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M12 15h.01"}),
        (_Path, {"d": "M12 7v4"}),
    ],
    "message-square-x": [
        (_Path, {"d": "M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "m14.5 8.5-5 5"}),
        (_Path, {"d": "m9.5 8.5 5 5"}),
    ],
    "messages-circle": [
        (_Path, {"d": "M19.95 10.05a7 7 0 0 1 1.412 7.872 1 1 0 0 0-.058.787l.675 2.089a1 1 0 0 1-1.236 1.168l-2.155-.631a1 1 0 0 0-.745.06 7 7 0 0 1-7.793-1.445"}),
        (_Path, {"d": "M2.696 12.708a1 1 0 0 0-.058-.785 7 7 0 1 1 3.518 3.473 1 1 0 0 0-.744-.061l-2.155.63a1 1 0 0 1-1.236-1.167z"}),
    ],
    "messages-square": [
        (_Path, {"d": "M16 10a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 14.286V4a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"}),
        (_Path, {"d": "M20 9a2 2 0 0 1 2 2v10.286a.71.71 0 0 1-1.212.502l-2.202-2.202A2 2 0 0 0 17.172 19H10a2 2 0 0 1-2-2v-1"}),
    ],
    "metronome": [
        (_Path, {"d": "M12 11.4V9.1"}),
        (_Path, {"d": "m12 17 6.59-6.59"}),
        (_Path, {"d": "m15.05 5.7-.218-.691a3 3 0 0 0-5.663 0L4.418 19.695A1 1 0 0 0 5.37 21h13.253a1 1 0 0 0 .951-1.31L18.45 16.2"}),
        (_Circle, {"cx": 20, "cy": 9, "r": 2}),
    ],
    "mic": [
        (_Path, {"d": "M12 19v3"}),
        (_Path, {"d": "M19 10v2a7 7 0 0 1-14 0v-2"}),
        (_Rect, {"x": 9, "y": 2, "width": 6, "height": 13, "rx": 3}),
    ],
    "mic-2": [
        (_Path, {"d": "m11 7.601-5.994 8.19a1 1 0 0 0 .1 1.298l.817.818a1 1 0 0 0 1.314.087L15.09 12"}),
        (_Path, {"d": "M16.5 21.174C15.5 20.5 14.372 20 13 20c-2.058 0-3.928 2.356-6 2s-2.775-3.369-1.5-4.5"}),
        (_Circle, {"cx": 16, "cy": 7, "r": 5}),
    ],
    "mic-audio-lines": [
        (_Path, {"d": "M10 3v2.341"}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M14 5v.341"}),
        (_Path, {"d": "M18 5v13"}),
        (_Path, {"d": "M2 10v3"}),
        (_Path, {"d": "M22 10v3"}),
        (_Path, {"d": "M6 6v11"}),
        (_Path, {"d": "M9 21h6"}),
        (_Rect, {"width": 4, "height": 8, "x": 10, "y": 9, "rx": 2}),
    ],
    "mic-off": [
        (_Path, {"d": "M12 19v3"}),
        (_Path, {"d": "M15 9.34V5a3 3 0 0 0-5.68-1.33"}),
        (_Path, {"d": "M16.95 16.95A7 7 0 0 1 5 12v-2"}),
        (_Path, {"d": "M18.89 13.23A7 7 0 0 0 19 12v-2"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M9 9v3a3 3 0 0 0 5.12 2.12"}),
    ],
    "mic-signal": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M18 11a6 6 0 0 0-3-5.197"}),
        (_Path, {"d": "M2 11a10 10 0 0 1 5-8.662"}),
        (_Path, {"d": "M22 11a10 10 0 0 0-5-8.662"}),
        (_Path, {"d": "M6 11a6 6 0 0 1 3-5.197"}),
        (_Path, {"d": "M9 21h6"}),
        (_Rect, {"x": 10, "y": 9, "width": 4, "height": 8, "rx": 2}),
    ],
    "mic-vocal": [
        (_Path, {"d": "m11 7.601-5.994 8.19a1 1 0 0 0 .1 1.298l.817.818a1 1 0 0 0 1.314.087L15.09 12"}),
        (_Path, {"d": "M16.5 21.174C15.5 20.5 14.372 20 13 20c-2.058 0-3.928 2.356-6 2s-2.775-3.369-1.5-4.5"}),
        (_Circle, {"cx": 16, "cy": 7, "r": 5}),
    ],
    "microchip": [
        (_Path, {"d": "M10 12h4"}),
        (_Path, {"d": "M10 17h4"}),
        (_Path, {"d": "M10 7h4"}),
        (_Path, {"d": "M18 12h2"}),
        (_Path, {"d": "M18 18h2"}),
        (_Path, {"d": "M18 6h2"}),
        (_Path, {"d": "M4 12h2"}),
        (_Path, {"d": "M4 18h2"}),
        (_Path, {"d": "M4 6h2"}),
        (_Rect, {"x": 6, "y": 2, "width": 12, "height": 20, "rx": 2}),
    ],
    "microphone": [
        (_Path, {"d": "M12 18.75a6 6 0 0 0 6-6v-1.5m-6 7.5a6 6 0 0 1-6-6v-1.5m6 7.5v3.75m-3.75 0h7.5M12 15.75a3 3 0 0 1-3-3V4.5a3 3 0 1 1 6 0v8.25a3 3 0 0 1-3 3Z"}),
    ],
    "microscope": [
        (_Path, {"d": "M6 18h8"}),
        (_Path, {"d": "M3 22h18"}),
        (_Path, {"d": "M14 22a7 7 0 1 0 0-14h-1"}),
        (_Path, {"d": "M9 14h2"}),
        (_Path, {"d": "M9 12a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2Z"}),
        (_Path, {"d": "M12 6V3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"}),
    ],
    "microwave": [
        (_Rect, {"width": 20, "height": 15, "x": 2, "y": 4, "rx": 2}),
        (_Rect, {"width": 8, "height": 7, "x": 6, "y": 8, "rx": 1}),
        (_Path, {"d": "M18 8v7"}),
        (_Path, {"d": "M6 19v2"}),
        (_Path, {"d": "M18 19v2"}),
    ],
    "midi-port": [
        (_Path, {"d": "M12 18h.01"}),
        (_Path, {"d": "M15 2.458V5a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1V2.458"}),
        (_Path, {"d": "M16 16h.01"}),
        (_Path, {"d": "M18 12h.01"}),
        (_Path, {"d": "M6 12h.01"}),
        (_Path, {"d": "M8 16h.01"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "milestone": [
        (_Path, {"d": "M12 13v8"}),
        (_Path, {"d": "M12 3v3"}),
        (_Path, {"d": "M18.172 6a2 2 0 0 1 1.414.586l2.06 2.06a1.207 1.207 0 0 1 0 1.708l-2.06 2.06a2 2 0 0 1-1.414.586H4a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1z"}),
    ],
    "milk": [
        (_Path, {"d": "M8 2h8"}),
        (_Path, {"d": "M9 2v2.789a4 4 0 0 1-.672 2.219l-.656.984A4 4 0 0 0 7 10.212V20a2 2 0 0 0 2 2h6a2 2 0 0 0 2-2v-9.789a4 4 0 0 0-.672-2.219l-.656-.984A4 4 0 0 1 15 4.788V2"}),
        (_Path, {"d": "M7 15a6.47 6.47 0 0 1 5 0 6.47 6.47 0 0 0 5 0"}),
    ],
    "milk-off": [
        (_Path, {"d": "M8 2h8"}),
        (_Path, {"d": "M9 2v1.343M15 2v2.789a4 4 0 0 0 .672 2.219l.656.984a4 4 0 0 1 .672 2.22v1.131M7.8 7.8l-.128.192A4 4 0 0 0 7 10.212V20a2 2 0 0 0 2 2h6a2 2 0 0 0 2-2v-3"}),
        (_Path, {"d": "M7 15a6.47 6.47 0 0 1 5 0 6.47 6.47 0 0 0 3.435.435"}),
        (_Line, {"x1": 2, "x2": 22, "y1": 2, "y2": 22}),
    ],
    "minimize": [
        (_Path, {"d": "M8 3v3a2 2 0 0 1-2 2H3"}),
        (_Path, {"d": "M21 8h-3a2 2 0 0 1-2-2V3"}),
        (_Path, {"d": "M3 16h3a2 2 0 0 1 2 2v3"}),
        (_Path, {"d": "M16 21v-3a2 2 0 0 1 2-2h3"}),
    ],
    "minimize-2": [
        (_Path, {"d": "m14 10 7-7"}),
        (_Path, {"d": "M20 10h-6V4"}),
        (_Path, {"d": "m3 21 7-7"}),
        (_Path, {"d": "M4 14h6v6"}),
    ],
    "minus": [
        (_Path, {"d": "M5 12h14"}),
    ],
    "minus-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "minus-small": [
        (_Path, {"d": "M18 12H6"}),
    ],
    "minus-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "mirror-rectangular": [
        (_Path, {"d": "M11 6 8 9"}),
        (_Path, {"d": "m16 7-8 8"}),
        (_Rect, {"x": 4, "y": 2, "width": 16, "height": 20, "rx": 2}),
    ],
    "mirror-round": [
        (_Path, {"d": "M10 6.6 8.6 8"}),
        (_Path, {"d": "M12 18v4"}),
        (_Path, {"d": "M15 7.5 9.5 13"}),
        (_Path, {"d": "M7 22h10"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 8}),
    ],
    "monitor": [
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
        (_Line, {"x1": 8, "x2": 16, "y1": 21, "y2": 21}),
        (_Line, {"x1": 12, "x2": 12, "y1": 17, "y2": 21}),
    ],
    "monitor-activity": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M18 10h-2.315a1 1 0 0 0-.932.64l-.787 2.034a.5.5 0 0 1-.932 0l-2.068-5.348a.5.5 0 0 0-.932 0l-.787 2.035a1 1 0 0 1-.932.639H6"}),
        (_Path, {"d": "M8 21h8"}),
        (_Rect, {"x": 2, "y": 3, "width": 20, "height": 14, "rx": 2}),
    ],
    "monitor-check": [
        (_Path, {"d": "m9 10 2 2 4-4"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
    ],
    "monitor-cloud": [
        (_Path, {"d": "M11 13a3 3 0 1 1 2.83-4H14a2 2 0 0 1 0 4z"}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
        (_Rect, {"x": 2, "y": 3, "width": 20, "height": 14, "rx": 2}),
    ],
    "monitor-cog": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "m14.305 7.53.923-.382"}),
        (_Path, {"d": "m15.228 4.852-.923-.383"}),
        (_Path, {"d": "m16.852 3.228-.383-.924"}),
        (_Path, {"d": "m16.852 8.772-.383.923"}),
        (_Path, {"d": "m19.148 3.228.383-.924"}),
        (_Path, {"d": "m19.53 9.696-.382-.924"}),
        (_Path, {"d": "m20.772 4.852.924-.383"}),
        (_Path, {"d": "m20.772 7.148.924.383"}),
        (_Path, {"d": "M22 13v2a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7"}),
        (_Path, {"d": "M8 21h8"}),
        (_Circle, {"cx": 18, "cy": 6, "r": 3}),
    ],
    "monitor-dot": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M22 12.307V15a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h8.693"}),
        (_Path, {"d": "M8 21h8"}),
        (_Circle, {"cx": 19, "cy": 6, "r": 3}),
    ],
    "monitor-down": [
        (_Path, {"d": "M12 13V7"}),
        (_Path, {"d": "m15 10-3 3-3-3"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
    ],
    "monitor-off": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M17 17H4a2 2 0 0 1-2-2V5a2 2 0 0 1 1.184-1.826"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8 21h8"}),
        (_Path, {"d": "M8.656 3H20a2 2 0 0 1 2 2v10a2 2 0 0 1-.293 1.042"}),
    ],
    "monitor-pause": [
        (_Path, {"d": "M10 13V7"}),
        (_Path, {"d": "M14 13V7"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
    ],
    "monitor-pc": [
        (_Path, {"d": "M10 15H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2h6"}),
        (_Path, {"d": "M10 19H5"}),
        (_Path, {"d": "M14 11h8"}),
        (_Path, {"d": "M14 7h8"}),
        (_Path, {"d": "M18 17h.01"}),
        (_Path, {"d": "M9 19v-4"}),
        (_Rect, {"x": 14, "y": 3, "width": 8, "height": 18, "rx": 1}),
    ],
    "monitor-play": [
        (_Path, {"d": "M15.033 9.44a.647.647 0 0 1 0 1.12l-4.065 2.352a.645.645 0 0 1-.968-.56V7.648a.645.645 0 0 1 .967-.56z"}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
        (_Rect, {"x": 2, "y": 3, "width": 20, "height": 14, "rx": 2}),
    ],
    "monitor-smartphone": [
        (_Path, {"d": "M10 14v4"}),
        (_Path, {"d": "M18 5a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h7"}),
        (_Path, {"d": "M7 18h4"}),
        (_Rect, {"x": 15, "y": 9, "width": 7, "height": 12, "rx": 2}),
    ],
    "monitor-speaker": [
        (_Path, {"d": "M5.5 20H8"}),
        (_Path, {"d": "M17 9h.01"}),
        (_Rect, {"width": 10, "height": 16, "x": 12, "y": 4, "rx": 2}),
        (_Path, {"d": "M8 6H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h4"}),
        (_Circle, {"cx": 17, "cy": 15, "r": 1}),
    ],
    "monitor-stop": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
        (_Rect, {"x": 2, "y": 3, "width": 20, "height": 14, "rx": 2}),
        (_Rect, {"x": 9, "y": 7, "width": 6, "height": 6, "rx": 1}),
    ],
    "monitor-up": [
        (_Path, {"d": "m9 10 3-3 3 3"}),
        (_Path, {"d": "M12 13V7"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
    ],
    "monitor-x": [
        (_Path, {"d": "m14.5 12.5-5-5"}),
        (_Path, {"d": "m9.5 12.5 5-5"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
    ],
    "moon": [
        (_Path, {"d": "M20.985 12.486a9 9 0 1 1-9.473-9.472c.405-.022.617.46.402.803a6 6 0 0 0 8.268 8.268c.344-.215.825-.004.803.401"}),
    ],
    "moon-star": [
        (_Path, {"d": "M18 5h4"}),
        (_Path, {"d": "M20 3v4"}),
        (_Path, {"d": "M20.985 12.486a9 9 0 1 1-9.473-9.472c.405-.022.617.46.402.803a6 6 0 0 0 8.268 8.268c.344-.215.825-.004.803.401"}),
    ],
    "mop": [
        (_Path, {"d": "M10 22c2.761 0 5-1.79 5-4-4.42 0-4.08-5-8.5-5a1 1 0 1 0 0 9za3 3 0 0 1-3-3"}),
        (_Path, {"d": "M12.5 11.5 22 2"}),
        (_Path, {"d": "m6.98 13.02 2.665-2.664a1.21 1.21 0 0 1 1.71 0l2.29 2.288a1.21 1.21 0 0 1 0 1.712l-2.088 2.087"}),
    ],
    "mop-sparkles": [
        (_Path, {"d": "M10 22a3 3 0 0 1-3-3"}),
        (_Path, {"d": "M10 22c2.761 0 5-1.79 5-4-4.42 0-4.08-5-8.5-5a4.501 4.501 0 0 0 0 9z"}),
        (_Path, {"d": "M10 3H8"}),
        (_Path, {"d": "M12.5 11.5 22 2"}),
        (_Path, {"d": "M20 13v4"}),
        (_Path, {"d": "M22 15h-4"}),
        (_Path, {"d": "M4 5v4"}),
        (_Path, {"d": "M6 7H2"}),
        (_Path, {"d": "m6.98 13.02 2.665-2.664a1.21 1.21 0 0 1 1.71 0l2.29 2.288a1.21 1.21 0 0 1 0 1.712l-2.088 2.087"}),
        (_Path, {"d": "M9 2v2"}),
    ],
    "moped": [
        (_Path, {"d": "m18.16 14.12-2.927-8.447A1 1 0 0 0 14.288 5H13"}),
        (_Path, {"d": "M19 10a7 7 0 0 0-6.928 6"}),
        (_Path, {"d": "M2 10h5.5a3 3 0 0 1 2.747 1.795l1.669 3.803A1 1 0 0 1 11.01 17H8"}),
        (_Circle, {"cx": 19, "cy": 17, "r": 3}),
        (_Circle, {"cx": 5, "cy": 17, "r": 3}),
    ],
    "more-horizontal": [
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Circle, {"cx": 19, "cy": 12, "r": 1}),
        (_Circle, {"cx": 5, "cy": 12, "r": 1}),
    ],
    "more-vertical": [
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Circle, {"cx": 12, "cy": 5, "r": 1}),
        (_Circle, {"cx": 12, "cy": 19, "r": 1}),
    ],
    "mosque": [
        (_Path, {"d": "M12.268 2a2 2 0 0 0 3.465 2"}),
        (_Path, {"d": "M14 5v3"}),
        (_Path, {"d": "M16 22v-3a2 2 0 0 0-4 0v3"}),
        (_Path, {"d": "M21 13c-.662-1.497-1.666-2.753-2.9-3.63C16.825 8.47 15.422 8 14 8s-2.826.47-4.1 1.37C8.668 10.248 7.663 11.504 7 13z"}),
        (_Path, {"d": "M3 9h4"}),
        (_Path, {"d": "M7 22V6a5 5 0 0 0-2-4 5 5 0 0 0-2 4v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"}),
    ],
    "motorbike": [
        (_Path, {"d": "m18 14-1-3"}),
        (_Path, {"d": "m3 9 6 2a2 2 0 0 1 2-2h2a2 2 0 0 1 1.99 1.81"}),
        (_Path, {"d": "M8 17h3a1 1 0 0 0 1-1 6 6 0 0 1 6-6 1 1 0 0 0 1-1v-.75A5 5 0 0 0 17 5"}),
        (_Circle, {"cx": 19, "cy": 17, "r": 3}),
        (_Circle, {"cx": 5, "cy": 17, "r": 3}),
    ],
    "mound-shovel": [
        (_Path, {"d": "m16 16 1.553-3.106a1 1 0 0 0-.447-1.341l-2.212-1.106a1 1 0 0 0-1.341.447l-1.193 2.387"}),
        (_Path, {"d": "m20 3-4 8"}),
        (_Path, {"d": "M21 21a1 1 0 0 0 .599-1.801c-1.333-.998-.992-4.21-3.599-4.199-1.271.006-1.5 1-2 1-2.5 0-3.209-4-6.5-4-5.106 0-4 5.107-7.059 7.17A1 1 0 0 0 3 21z"}),
        (_Path, {"d": "m22 4-4-2"}),
    ],
    "mountain": [
        (_Path, {"d": "M9.895 2.553a1 1 0 0 0-1.777-.021l-.061.135-6 17A1 1 0 0 0 3 21h18a1 1 0 0 0 .942-1.336l-5-14a1 1 0 0 0-1.717-.296l-1.208 1.993a1 1 0 0 1-1.752-.067z"}),
    ],
    "mountain-snow": [
        (_Path, {"d": "m4.557 12.585 3.161 3.1a1 1 0 0 0 1.475-.082l1.835-2.248a1 1 0 0 1 1.49-.068l1.407 1.438a1 1 0 0 0 1.347.076l3.821-3.114"}),
        (_Path, {"d": "M9.895 2.553a1 1 0 0 0-1.777-.021l-.06.135-6 17A1 1 0 0 0 3.001 21h18a1 1 0 0 0 .941-1.336l-5-14a1 1 0 0 0-1.717-.296l-1.208 1.993a1 1 0 0 1-1.752-.067z"}),
    ],
    "mouse": [
        (_Rect, {"x": 5, "y": 2, "width": 14, "height": 20, "rx": 7}),
        (_Path, {"d": "M12 6v4"}),
    ],
    "mouse-left": [
        (_Path, {"d": "M12 7.318V10"}),
        (_Path, {"d": "M5 10v5a7 7 0 0 0 14 0V9c0-3.527-2.608-6.515-6-7"}),
        (_Circle, {"cx": 7, "cy": 4, "r": 2}),
    ],
    "mouse-off": [
        (_Path, {"d": "M12 6v.343"}),
        (_Path, {"d": "M18.218 18.218A7 7 0 0 1 5 15V9a7 7 0 0 1 .782-3.218"}),
        (_Path, {"d": "M19 13.343V9A7 7 0 0 0 8.56 2.902"}),
        (_Path, {"d": "M22 22 2 2"}),
    ],
    "mouse-pointer": [
        (_Path, {"d": "M12.79 14.52a3 3 0 0 1 1.73-1.73l4.98-1.92a1 1 0 0 0-.13-1.8l-15-6a1 1 0 0 0-1.3 1.3l6 15a1 1 0 0 0 1.86-.01z"}),
        (_Path, {"d": "M13.47 13.47 21 21"}),
    ],
    "mouse-pointer-2": [
        (_Path, {"d": "M13.97 15.76a3 3 0 0 1 1.8-1.8l5.71-2.08a1 1 0 0 0-.1-1.8l-17-7a1 1 0 0 0-1.3 1.3l7 17a1 1 0 0 0 1.86-.04z"}),
    ],
    "mouse-pointer-2-off": [
        (_Path, {"d": "M12.1 6.25 4.38 3.07a1 1 0 0 0-1.3 1.31l3.17 7.71"}),
        (_Path, {"d": "M22 2 2 22"}),
        (_Path, {"d": "m7.9 16.1 2.17 5.28a1 1 0 0 0 1.87-.04l2.03-5.58a3 3 0 0 1 1.8-1.8l5.71-2.08a1 1 0 0 0-.1-1.8L16.1 7.9"}),
    ],
    "mouse-pointer-ban": [
        (_Path, {"d": "M2.034 2.681a.498.498 0 0 1 .647-.647l9 3.5a.5.5 0 0 1-.033.944L8.204 7.545a1 1 0 0 0-.66.66l-1.066 3.443a.5.5 0 0 1-.944.033z"}),
        (_Circle, {"cx": 16, "cy": 16, "r": 6}),
        (_Path, {"d": "m11.8 11.8 8.4 8.4"}),
    ],
    "mouse-pointer-click": [
        (_Path, {"d": "M14 4.1 12 6"}),
        (_Path, {"d": "m5.1 8-2.9-.8"}),
        (_Path, {"d": "m6 12-1.9 2"}),
        (_Path, {"d": "M7.2 2.2 8 5.1"}),
        (_Path, {"d": "M9.037 9.69a.498.498 0 0 1 .653-.653l11 4.5a.5.5 0 0 1-.074.949l-4.349 1.041a1 1 0 0 0-.74.739l-1.04 4.35a.5.5 0 0 1-.95.074z"}),
    ],
    "mouse-pointer-square-dashed": [
        (_Path, {"d": "M12.034 12.681a.498.498 0 0 1 .647-.647l9 3.5a.5.5 0 0 1-.033.943l-3.444 1.068a1 1 0 0 0-.66.66l-1.067 3.443a.5.5 0 0 1-.943.033z"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M9 3h1"}),
        (_Path, {"d": "M9 21h2"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M21 9v2"}),
        (_Path, {"d": "M3 14v1"}),
    ],
    "mouse-right": [
        (_Path, {"d": "M12 7.318V10"}),
        (_Path, {"d": "M19 10v5a7 7 0 0 1-14 0V9c0-3.527 2.608-6.515 6-7"}),
        (_Circle, {"cx": 17, "cy": 4, "r": 2}),
    ],
    "mouth": [
        (_Path, {"d": "M2 12a50.5 50.5 0 0 0 20 0 1 1 0 0 0-1-1"}),
        (_Path, {"d": "M2.457 11.159a1 1 0 0 0-.307 1.369 11.59 11.59 0 0 0 19.7 0 1 1 0 0 0-.308-1.368c-2.426-1.568-3.65-2.284-5.479-3.644a2.6 2.6 0 0 0-3.373.208 1 1 0 0 1-1.38 0 2.62 2.62 0 0 0-3.373-.208c-1.83 1.36-3.053 2.076-5.48 3.643"}),
    ],
    "mouth-off": [
        (_Path, {"d": "M13.074 7.417a2.6 2.6 0 0 1 2.989.099c1.829 1.36 3.053 2.076 5.479 3.644a1 1 0 0 1 .308 1.368 11.6 11.6 0 0 1-1.617 2.05"}),
        (_Path, {"d": "M2 12a50.5 50.5 0 0 0 10.99.99"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21 11a1 1 0 0 1 1 1 51 51 0 0 1-3.734.61"}),
        (_Path, {"d": "M7.695 7.695c-1.7 1.247-2.92 1.967-5.238 3.464a1 1 0 0 0-.307 1.369 11.6 11.6 0 0 0 14.766 4.388"}),
    ],
    "move": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "m15 19-3 3-3-3"}),
        (_Path, {"d": "m19 9 3 3-3 3"}),
        (_Path, {"d": "M2 12h20"}),
        (_Path, {"d": "m5 9-3 3 3 3"}),
        (_Path, {"d": "m9 5 3-3 3 3"}),
    ],
    "move-3-d": [
        (_Path, {"d": "M5 3v16h16"}),
        (_Path, {"d": "m5 19 6-6"}),
        (_Path, {"d": "m2 6 3-3 3 3"}),
        (_Path, {"d": "m18 16 3 3-3 3"}),
    ],
    "move-3d": [
        (_Path, {"d": "M5 3v16h16"}),
        (_Path, {"d": "m5 19 6-6"}),
        (_Path, {"d": "m2 6 3-3 3 3"}),
        (_Path, {"d": "m18 16 3 3-3 3"}),
    ],
    "move-diagonal": [
        (_Path, {"d": "M11 19H5v-6"}),
        (_Path, {"d": "M13 5h6v6"}),
        (_Path, {"d": "M19 5 5 19"}),
    ],
    "move-diagonal-2": [
        (_Path, {"d": "M19 13v6h-6"}),
        (_Path, {"d": "M5 11V5h6"}),
        (_Path, {"d": "m5 5 14 14"}),
    ],
    "move-down": [
        (_Path, {"d": "m8 18 4 4 4-4"}),
        (_Path, {"d": "M12 2v20"}),
    ],
    "move-down-left": [
        (_Path, {"d": "M11 19H5v-6"}),
        (_Path, {"d": "M19 5 5 19"}),
    ],
    "move-down-right": [
        (_Path, {"d": "M19 13v6h-6"}),
        (_Path, {"d": "m5 5 14 14"}),
    ],
    "move-horizontal": [
        (_Path, {"d": "m18 8 4 4-4 4"}),
        (_Path, {"d": "M2 12h20"}),
        (_Path, {"d": "m6 8-4 4 4 4"}),
    ],
    "move-left": [
        (_Path, {"d": "m6 8-4 4 4 4"}),
        (_Path, {"d": "M2 12h20"}),
    ],
    "move-right": [
        (_Path, {"d": "m18 8 4 4-4 4"}),
        (_Path, {"d": "M2 12h20"}),
    ],
    "move-up": [
        (_Path, {"d": "m8 6 4-4 4 4"}),
        (_Path, {"d": "M12 2v20"}),
    ],
    "move-up-left": [
        (_Path, {"d": "M5 11V5h6"}),
        (_Path, {"d": "m5 5 14 14"}),
    ],
    "move-up-right": [
        (_Path, {"d": "M13 5h6v6"}),
        (_Path, {"d": "M19 5 5 19"}),
    ],
    "move-vertical": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "m8 18 4 4 4-4"}),
        (_Path, {"d": "m8 6 4-4 4 4"}),
    ],
    "music": [
        (_Path, {"d": "M21 16V3a1 1 0 0 0-1.28-.96l-10 2.917a1 1 0 0 0-.72.96V19"}),
        (_Circle, {"cx": 18, "cy": 16, "r": 3}),
        (_Circle, {"cx": 6, "cy": 19, "r": 3}),
    ],
    "music-2": [
        (_Path, {"d": "m19 6-5.2-3.9a.5.5 0 0 0-.8.4V18"}),
        (_Circle, {"cx": 9, "cy": 18, "r": 4}),
    ],
    "music-3": [
        (_Circle, {"cx": 12, "cy": 18, "r": 4}),
        (_Path, {"d": "M16 18V2"}),
    ],
    "music-4": [
        (_Path, {"d": "M21 16V3a1 1 0 0 0-1.28-.96l-10 2.917a1 1 0 0 0-.72.96V19"}),
        (_Path, {"d": "M21 6 9 9.5"}),
        (_Circle, {"cx": 18, "cy": 16, "r": 3}),
        (_Circle, {"cx": 6, "cy": 19, "r": 3}),
    ],
    "musical-note": [
        (_Path, {"d": "m9 9 10.5-3m0 6.553v3.75a2.25 2.25 0 0 1-1.632 2.163l-1.32.377a1.803 1.803 0 1 1-.99-3.467l2.31-.66a2.25 2.25 0 0 0 1.632-2.163Zm0 0V2.25L9 5.25v10.303m0 0v3.75a2.25 2.25 0 0 1-1.632 2.163l-1.32.377a1.803 1.803 0 0 1-.99-3.467l2.31-.66A2.25 2.25 0 0 0 9 15.553Z"}),
    ],
    "navigation": [
        (_Path, {"d": "M10.03 15.76a3 3 0 0 0-1.8-1.8l-5.71-2.08a1 1 0 0 1 .1-1.8l17-7a1 1 0 0 1 1.3 1.3l-7 17a1 1 0 0 1-1.86-.04z"}),
    ],
    "navigation-2": [
        (_Path, {"d": "M5.43 20.9a1 1 0 0 1-1.36-1.28l7-17a1 1 0 0 1 1.85 0l7 17a1 1 0 0 1-1.35 1.28l-5.28-2.5a3 3 0 0 0-2.58 0z"}),
    ],
    "navigation-2-off": [
        (_Path, {"d": "m10.26 4.6.81-1.98a1 1 0 0 1 1.86 0l3.25 7.9"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20 19.97a1 1 0 0 1-1.43.93l-5.28-2.5a3 3 0 0 0-2.58 0l-5.28 2.5a1 1 0 0 1-1.36-1.28L8.61 8.61"}),
    ],
    "navigation-off": [
        (_Path, {"d": "m11.9 6.25 7.72-3.18a1 1 0 0 1 1.3 1.31l-3.17 7.71"}),
        (_Path, {"d": "m16.1 16.1-2.17 5.28a1 1 0 0 1-1.87-.04l-2.03-5.58a3 3 0 0 0-1.8-1.8l-5.71-2.08a1 1 0 0 1 .1-1.8L7.9 7.9"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "navigation-vertical": [
        (_Path, {"d": "M5.43 20.9a1 1 0 0 1-1.36-1.28l7-17a1 1 0 0 1 1.85 0l7 17a1 1 0 0 1-1.35 1.28l-5.28-2.5a3 3 0 0 0-2.58 0z"}),
    ],
    "navigation-vertical-off": [
        (_Path, {"d": "m10.26 4.6.81-1.98a1 1 0 0 1 1.86 0l3.25 7.9"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20 19.97a1 1 0 0 1-1.43.93l-5.28-2.5a3 3 0 0 0-2.58 0l-5.28 2.5a1 1 0 0 1-1.36-1.28L8.61 8.61"}),
    ],
    "nepali-rupee": [
        (_Path, {"d": "m14 20-8-8h4c5.333 0 5.333-8 0-8"}),
        (_Path, {"d": "M14 8c4.078 0 5.038 4.678 2.88 6.88"}),
        (_Path, {"d": "M6 4h12"}),
    ],
    "network": [
        (_Rect, {"x": 16, "y": 16, "width": 6, "height": 6, "rx": 1}),
        (_Rect, {"x": 2, "y": 16, "width": 6, "height": 6, "rx": 1}),
        (_Rect, {"x": 9, "y": 2, "width": 6, "height": 6, "rx": 1}),
        (_Path, {"d": "M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"}),
        (_Path, {"d": "M12 12V8"}),
    ],
    "newspaper": [
        (_Path, {"d": "M15 18h-5"}),
        (_Path, {"d": "M18 14h-8"}),
        (_Path, {"d": "M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-4 0v-9a2 2 0 0 1 2-2h2"}),
        (_Rect, {"width": 8, "height": 4, "x": 10, "y": 6, "rx": 1}),
    ],
    "nfc": [
        (_Path, {"d": "M6 8.32a7.43 7.43 0 0 1 0 7.36"}),
        (_Path, {"d": "M9.46 6.21a11.76 11.76 0 0 1 0 11.58"}),
        (_Path, {"d": "M12.91 4.1a15.91 15.91 0 0 1 .01 15.8"}),
        (_Path, {"d": "M16.37 2a20.16 20.16 0 0 1 0 20"}),
    ],
    "nigerian-naira": [
        (_Path, {"d": "M4 10h16"}),
        (_Path, {"d": "M4 14h16"}),
        (_Path, {"d": "M6 20V4.25a.25.25 0 0 1 .455-.143l11.09 15.786a.25.25 0 0 0 .455-.144V4"}),
    ],
    "no-symbol": [
        (_Path, {"d": "M18.364 18.364A9 9 0 0 0 5.636 5.636m12.728 12.728A9 9 0 0 1 5.636 5.636m12.728 12.728L5.636 5.636"}),
    ],
    "non-binary": [
        (_Path, {"d": "M12 2v10"}),
        (_Path, {"d": "m8.5 4 7 4"}),
        (_Path, {"d": "m8.5 8 7-4"}),
        (_Circle, {"cx": 12, "cy": 17, "r": 5}),
    ],
    "notebook": [
        (_Path, {"d": "M2 6h4"}),
        (_Path, {"d": "M2 10h4"}),
        (_Path, {"d": "M2 14h4"}),
        (_Path, {"d": "M2 18h4"}),
        (_Rect, {"width": 16, "height": 20, "x": 4, "y": 2, "rx": 2}),
        (_Path, {"d": "M16 2v20"}),
    ],
    "notebook-dot": [
        (_Path, {"d": "M16 11.75V22"}),
        (_Path, {"d": "M2 10h4"}),
        (_Path, {"d": "M2 14h4"}),
        (_Path, {"d": "M2 18h4"}),
        (_Path, {"d": "M2 6h4"}),
        (_Path, {"d": "M20 11.75V20a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h5.65"}),
        (_Circle, {"cx": 18, "cy": 5, "r": 3}),
    ],
    "notebook-pen": [
        (_Path, {"d": "M13.4 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7.4"}),
        (_Path, {"d": "M2 6h4"}),
        (_Path, {"d": "M2 10h4"}),
        (_Path, {"d": "M2 14h4"}),
        (_Path, {"d": "M2 18h4"}),
        (_Path, {"d": "M21.378 5.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
    ],
    "notebook-tabs": [
        (_Path, {"d": "M2 6h4"}),
        (_Path, {"d": "M2 10h4"}),
        (_Path, {"d": "M2 14h4"}),
        (_Path, {"d": "M2 18h4"}),
        (_Rect, {"width": 16, "height": 20, "x": 4, "y": 2, "rx": 2}),
        (_Path, {"d": "M15 2v20"}),
        (_Path, {"d": "M15 7h5"}),
        (_Path, {"d": "M15 12h5"}),
        (_Path, {"d": "M15 17h5"}),
    ],
    "notebook-text": [
        (_Path, {"d": "M2 6h4"}),
        (_Path, {"d": "M2 10h4"}),
        (_Path, {"d": "M2 14h4"}),
        (_Path, {"d": "M2 18h4"}),
        (_Rect, {"width": 16, "height": 20, "x": 4, "y": 2, "rx": 2}),
        (_Path, {"d": "M9.5 8h5"}),
        (_Path, {"d": "M9.5 12H16"}),
        (_Path, {"d": "M9.5 16H14"}),
    ],
    "notepad-text": [
        (_Path, {"d": "M8 2v4"}),
        (_Path, {"d": "M12 2v4"}),
        (_Path, {"d": "M16 2v4"}),
        (_Rect, {"width": 16, "height": 18, "x": 4, "y": 4, "rx": 2}),
        (_Path, {"d": "M8 10h6"}),
        (_Path, {"d": "M8 14h8"}),
        (_Path, {"d": "M8 18h5"}),
    ],
    "notepad-text-dashed": [
        (_Path, {"d": "M8 2v4"}),
        (_Path, {"d": "M12 2v4"}),
        (_Path, {"d": "M16 2v4"}),
        (_Path, {"d": "M16 4h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M20 12v2"}),
        (_Path, {"d": "M20 18v2a2 2 0 0 1-2 2h-1"}),
        (_Path, {"d": "M13 22h-2"}),
        (_Path, {"d": "M7 22H6a2 2 0 0 1-2-2v-2"}),
        (_Path, {"d": "M4 14v-2"}),
        (_Path, {"d": "M4 8V6a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M8 10h6"}),
        (_Path, {"d": "M8 14h8"}),
        (_Path, {"d": "M8 18h5"}),
    ],
    "numbered-list": [
        (_Path, {"d": "M8.242 5.992h12m-12 6.003H20.24m-12 5.999h12M4.117 7.495v-3.75H2.99m1.125 3.75H2.99m1.125 0H5.24m-1.92 2.577a1.125 1.125 0 1 1 1.591 1.59l-1.83 1.83h2.16M2.99 15.745h1.125a1.125 1.125 0 0 1 0 2.25H3.74m0-.002h.375a1.125 1.125 0 0 1 0 2.25H2.99"}),
    ],
    "numbers": [
        (_Path, {"d": "m10 4 2.6-1.95a.25.25 0 0 1 .4.2V10"}),
        (_Path, {"d": "M16 14.535A4 4 0 0 1 18 14a2 2 0 0 1 0 4 2 2 0 0 1 0 4 4 4 0 0 1-2-.535"}),
        (_Path, {"d": "M8 22H4.5a.5.5 0 0 1-.5-.5c0-2.68 4-2.932 4-5.5a2 2 0 0 0-2-2 2.5 2.5 0 0 0-2 1"}),
    ],
    "nut": [
        (_Path, {"d": "M16.847 5.847 20 9a7.23 7.23 0 0 1 1.551 7.516C21.241 17.352 21 17.932 21 19v1a1 1 0 0 1-1 1h-1c-1.069 0-1.648.242-2.485.552A7.2 7.2 0 0 1 9.002 20l-3.155-3.153"}),
        (_Path, {"d": "M18.21 5.43c-1.71.69-5.07 1.07-6.71 1.07.46 1.38.91 2.74.61 4.88a.88.88 0 0 1-.73.74c-1.78.28-3.54-.17-4.88-.62 0 1.64-.38 5-1.07 6.71-.21.52-.82.55-1.17.12A10 10 0 0 1 18.33 4.26c.43.35.4.97-.12 1.17"}),
        (_Path, {"d": "M4.93 4.93 3 3a.7.7 0 0 1 0-1"}),
    ],
    "nut-off": [
        (_Path, {"d": "M11.868 11.868a.88.88 0 0 1-.488.252c-1.78.28-3.54-.17-4.88-.62 0 1.272-.229 3.578-.653 5.347a10 10 0 0 1-.417 1.363c-.21.52-.82.55-1.17.12a10 10 0 0 1 .677-13.393"}),
        (_Path, {"d": "M12.14 6.485a27.4 27.4 0 0 0 4.707-.638L20 9a7.23 7.23 0 0 1 1.706 7.05"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20.707 20.707A1 1 0 0 1 20 21h-1c-1.069 0-1.648.242-2.485.552A7.2 7.2 0 0 1 9.002 20l-3.155-3.153"}),
        (_Path, {"d": "M8.356 2.7a10 10 0 0 1 9.974 1.56c.43.35.4.97-.12 1.17a10 10 0 0 1-1.363.417"}),
    ],
    "octagon": [
        (_Path, {"d": "M2.586 16.726A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2h6.624a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586z"}),
    ],
    "octagon-alert": [
        (_Path, {"d": "M12 16h.01"}),
        (_Path, {"d": "M12 8v4"}),
        (_Path, {"d": "M15.312 2a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586l-4.688-4.688A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2z"}),
    ],
    "octagon-exclamation-point": [
        (_Path, {"d": "M12 16h.01"}),
        (_Path, {"d": "M12 8v4"}),
        (_Path, {"d": "M15.312 2a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586l-4.688-4.688A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2z"}),
    ],
    "octagon-minus": [
        (_Path, {"d": "M2.586 16.726A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2h6.624a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586z"}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "octagon-pause": [
        (_Path, {"d": "M10 15V9"}),
        (_Path, {"d": "M14 15V9"}),
        (_Path, {"d": "M2.586 16.726A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2h6.624a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586z"}),
    ],
    "octagon-x": [
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "M2.586 16.726A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2h6.624a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586z"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "omega": [
        (_Path, {"d": "M3 20h4.5a.5.5 0 0 0 .5-.5v-.282a.52.52 0 0 0-.247-.437 8 8 0 1 1 8.494-.001.52.52 0 0 0-.247.438v.282a.5.5 0 0 0 .5.5H21"}),
    ],
    "opacity": [
        (_Path, {"d": "M12 3h.01"}),
        (_Path, {"d": "M12 9h.01"}),
        (_Path, {"d": "M15 6h.01"}),
        (_Path, {"d": "M18 3h.01"}),
        (_Path, {"d": "M21 6v13a2 2 0 0 1-2 2H6"}),
        (_Path, {"d": "M3 12h.01"}),
        (_Path, {"d": "M3 18h.01"}),
        (_Path, {"d": "M3 6h.01"}),
        (_Path, {"d": "M6 15h.01"}),
        (_Path, {"d": "M6 3h.01"}),
        (_Path, {"d": "M6 9h.01"}),
        (_Path, {"d": "M9 12h.01"}),
        (_Path, {"d": "M9 6h.01"}),
    ],
    "option": [
        (_Path, {"d": "M14 3h7"}),
        (_Path, {"d": "M3 3h5.28a1 1 0 0 1 .948.684l5.544 16.632a1 1 0 0 0 .949.684H21"}),
    ],
    "orbit": [
        (_Path, {"d": "M20.341 6.484A10 10 0 0 1 10.266 21.85"}),
        (_Path, {"d": "M3.659 17.516A10 10 0 0 1 13.74 2.152"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
        (_Circle, {"cx": 19, "cy": 5, "r": 2}),
        (_Circle, {"cx": 5, "cy": 19, "r": 2}),
    ],
    "origami": [
        (_Path, {"d": "M12 12V4a1 1 0 0 1 1-1h6.297a1 1 0 0 1 .651 1.759l-4.696 4.025"}),
        (_Path, {"d": "m12 21-7.414-7.414A2 2 0 0 1 4 12.172V6.415a1.002 1.002 0 0 1 1.707-.707L20 20.009"}),
        (_Path, {"d": "m12.214 3.381 8.414 14.966a1 1 0 0 1-.167 1.199l-1.168 1.163a1 1 0 0 1-.706.291H6.351a1 1 0 0 1-.625-.219L3.25 18.8a1 1 0 0 1 .631-1.781l4.165.027"}),
    ],
    "outdent": [
        (_Path, {"d": "M21 5H11"}),
        (_Path, {"d": "M21 12H11"}),
        (_Path, {"d": "M21 19H11"}),
        (_Path, {"d": "m7 8-4 4 4 4"}),
    ],
    "package": [
        (_Path, {"d": "M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"}),
        (_Path, {"d": "M12 22V12"}),
        (_Polyline, {"points": "3.29 7 12 12 20.71 7"}),
        (_Path, {"d": "m7.5 4.27 9 5.15"}),
    ],
    "package-2": [
        (_Path, {"d": "M12 3v6"}),
        (_Path, {"d": "M16.76 3a2 2 0 0 1 1.8 1.1l2.23 4.479a2 2 0 0 1 .21.891V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V9.472a2 2 0 0 1 .211-.894L5.45 4.1A2 2 0 0 1 7.24 3z"}),
        (_Path, {"d": "M3.054 9.013h17.893"}),
    ],
    "package-arrow-bend-up-left": [
        (_Path, {"d": "M12 15.343V12l8.71-5"}),
        (_Path, {"d": "m17 22-3-3 3-3"}),
        (_Path, {"d": "M21 15V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4"}),
        (_Path, {"d": "M22 22v-1a2 2 0 0 0-2-2h-6"}),
        (_Path, {"d": "M3.29 7 12 12"}),
        (_Path, {"d": "m7.5 4.27 9 5.15"}),
    ],
    "package-check": [
        (_Path, {"d": "M12 22V12"}),
        (_Path, {"d": "m16 17 2 2 4-4"}),
        (_Path, {"d": "M21 11.127V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.729l7 4a2 2 0 0 0 2 .001l1.32-.753"}),
        (_Path, {"d": "M3.29 7 12 12l8.71-5"}),
        (_Path, {"d": "m7.5 4.27 8.997 5.148"}),
    ],
    "package-minus": [
        (_Path, {"d": "M12 22V12"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M21 13V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.729l7 4a2 2 0 0 0 2 .001l1.675-.955"}),
        (_Path, {"d": "M3.29 7 12 12l8.71-5"}),
        (_Path, {"d": "m7.5 4.27 8.997 5.148"}),
    ],
    "package-open": [
        (_Path, {"d": "M12 22v-9"}),
        (_Path, {"d": "M15.17 2.21a1.67 1.67 0 0 1 1.63 0L21 4.57a1.93 1.93 0 0 1 0 3.36L8.82 14.79a1.66 1.66 0 0 1-1.64 0L3 12.43a1.93 1.93 0 0 1 0-3.36z"}),
        (_Path, {"d": "M20 13v3.87a2.06 2.06 0 0 1-1.11 1.83l-6 3.08a1.93 1.93 0 0 1-1.78 0l-6-3.08A2.06 2.06 0 0 1 4 16.87V13"}),
        (_Path, {"d": "M21 12.43a1.93 1.93 0 0 0 0-3.36L8.83 2.2a1.64 1.64 0 0 0-1.63 0L3 4.57a1.93 1.93 0 0 0 0 3.36l12.18 6.86a1.64 1.64 0 0 0 1.63 0z"}),
    ],
    "package-pen": [
        (_Path, {"d": "M12 14.34V12l8.71-5"}),
        (_Path, {"d": "M16.511 21.141a2 2 0 0 0 .854-.506l4.013-4.009a1 1 0 1 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .599.626z"}),
        (_Path, {"d": "M21 9.114V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l5.087 2.907"}),
        (_Path, {"d": "M3.29 7 12 12"}),
        (_Path, {"d": "m7.5 4.27 9 5.15"}),
    ],
    "package-plus": [
        (_Path, {"d": "M12 22V12"}),
        (_Path, {"d": "M16 17h6"}),
        (_Path, {"d": "M19 14v6"}),
        (_Path, {"d": "M21 10.535V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.729l7 4a2 2 0 0 0 2 .001l1.675-.955"}),
        (_Path, {"d": "M3.29 7 12 12l8.71-5"}),
        (_Path, {"d": "m7.5 4.27 8.997 5.148"}),
    ],
    "package-question-mark": [
        (_Path, {"d": "M12 22V12l8.71-5"}),
        (_Path, {"d": "M21 10.342V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l2.33-1.332"}),
        (_Path, {"d": "M3.29 7 12 12"}),
        (_Path, {"d": "m7.5 4.27 9 5.15"}),
        (_Path, {"d": "M19 18.5c.5-1 2-1 2-2.5a2 2 0 0 0-2-2 2.5 2.5 0 0 0-2 1"}),
        (_Path, {"d": "M19 22h.01"}),
    ],
    "package-search": [
        (_Path, {"d": "M12 22V12"}),
        (_Path, {"d": "M20.27 18.27 22 20"}),
        (_Path, {"d": "M21 10.498V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.729l7 4a2 2 0 0 0 2 .001l.98-.559"}),
        (_Path, {"d": "M3.29 7 12 12l8.71-5"}),
        (_Path, {"d": "m7.5 4.27 8.997 5.148"}),
        (_Circle, {"cx": 18.5, "cy": 16.5, "r": 2.5}),
    ],
    "package-x": [
        (_Path, {"d": "M12 22V12"}),
        (_Path, {"d": "m16.5 14.5 5 5"}),
        (_Path, {"d": "m16.5 19.5 5-5"}),
        (_Path, {"d": "M21 10.5V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.729l7 4a2 2 0 0 0 2 .001l.13-.074"}),
        (_Path, {"d": "M3.29 7 12 12l8.71-5"}),
        (_Path, {"d": "m7.5 4.27 8.997 5.148"}),
    ],
    "paint-brush": [
        (_Path, {"d": "M9.53 16.122a3 3 0 0 0-5.78 1.128 2.25 2.25 0 0 1-2.4 2.245 4.5 4.5 0 0 0 8.4-2.245c0-.399-.078-.78-.22-1.128Zm0 0a15.998 15.998 0 0 0 3.388-1.62m-5.043-.025a15.994 15.994 0 0 1 1.622-3.395m3.42 3.42a15.995 15.995 0 0 0 4.764-4.648l3.876-5.814a1.151 1.151 0 0 0-1.597-1.597L14.146 6.32a15.996 15.996 0 0 0-4.649 4.763m3.42 3.42a6.776 6.776 0 0 0-3.42-3.42"}),
    ],
    "paint-bucket": [
        (_Path, {"d": "M11 7 6 2"}),
        (_Path, {"d": "M18.992 12H2.041"}),
        (_Path, {"d": "M21.145 18.38A3.34 3.34 0 0 1 20 16.5a3.3 3.3 0 0 1-1.145 1.88c-.575.46-.855 1.02-.855 1.595A2 2 0 0 0 20 22a2 2 0 0 0 2-2.025c0-.58-.285-1.13-.855-1.595"}),
        (_Path, {"d": "m8.5 4.5 2.148-2.148a1.205 1.205 0 0 1 1.704 0l7.296 7.296a1.205 1.205 0 0 1 0 1.704l-7.592 7.592a3.615 3.615 0 0 1-5.112 0l-3.888-3.888a3.615 3.615 0 0 1 0-5.112L5.67 7.33"}),
    ],
    "paint-gun": [
        (_Path, {"d": "M11 10v-.172a2 2 0 0 1 .586-1.414l.828-.828A2 2 0 0 0 13 6.172V3a1 1 0 0 0-1-1H6a1 1 0 0 0-1 1v3.172a2 2 0 0 0 .586 1.414l.828.828A2 2 0 0 1 7 9.828V10"}),
        (_Path, {"d": "m12 14-.81 3.242a1 1 0 0 1-.97.758H7"}),
        (_Path, {"d": "M13 12h1"}),
        (_Path, {"d": "M18.01 10h.01"}),
        (_Path, {"d": "M18.01 14h.01"}),
        (_Path, {"d": "M22.01 12h.01"}),
        (_Path, {"d": "M22.01 16h.01"}),
        (_Path, {"d": "M22.01 8h.01"}),
        (_Path, {"d": "m4 14-1.845 7.379A.5.5 0 0 0 2.64 22h2.58a1 1 0 0 0 .97-.758L8 14"}),
        (_Rect, {"x": 2, "y": 10, "width": 11, "height": 4, "rx": 1}),
    ],
    "paint-roller": [
        (_Rect, {"width": 16, "height": 6, "x": 2, "y": 2, "rx": 2}),
        (_Path, {"d": "M10 16v-2a2 2 0 0 1 2-2h8a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"}),
        (_Rect, {"width": 4, "height": 6, "x": 8, "y": 16, "rx": 1}),
    ],
    "paintbrush": [
        (_Path, {"d": "m14.622 17.897-10.68-2.913"}),
        (_Path, {"d": "M18.376 2.622a1 1 0 1 1 3.002 3.002L17.36 9.643a.5.5 0 0 0 0 .707l.944.944a2.41 2.41 0 0 1 0 3.408l-.944.944a.5.5 0 0 1-.707 0L8.354 7.348a.5.5 0 0 1 0-.707l.944-.944a2.41 2.41 0 0 1 3.408 0l.944.944a.5.5 0 0 0 .707 0z"}),
        (_Path, {"d": "M9 8c-1.804 2.71-3.97 3.46-6.583 3.948a.507.507 0 0 0-.302.819l7.32 8.883a1 1 0 0 0 1.185.204C12.735 20.405 16 16.792 16 15"}),
    ],
    "paintbrush-2": [
        (_Path, {"d": "M10 2v2"}),
        (_Path, {"d": "M14 2v4"}),
        (_Path, {"d": "M17 2a1 1 0 0 1 1 1v9H6V3a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M6 12a1 1 0 0 0-1 1v1a2 2 0 0 0 2 2h2a1 1 0 0 1 1 1v2.9a2 2 0 1 0 4 0V17a1 1 0 0 1 1-1h2a2 2 0 0 0 2-2v-1a1 1 0 0 0-1-1"}),
    ],
    "paintbrush-vertical": [
        (_Path, {"d": "M10 2v2"}),
        (_Path, {"d": "M14 2v4"}),
        (_Path, {"d": "M17 2a1 1 0 0 1 1 1v9H6V3a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M6 12a1 1 0 0 0-1 1v1a2 2 0 0 0 2 2h2a1 1 0 0 1 1 1v2.9a2 2 0 1 0 4 0V17a1 1 0 0 1 1-1h2a2 2 0 0 0 2-2v-1a1 1 0 0 0-1-1"}),
    ],
    "palette": [
        (_Path, {"d": "M12 22a1 1 0 0 1 0-20 10 9 0 0 1 10 9 5 5 0 0 1-5 5h-2.25a1.75 1.75 0 0 0-1.4 2.8l.3.4a1.75 1.75 0 0 1-1.4 2.8z"}),
        (_Circle, {"cx": 13.5, "cy": 6.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 17.5, "cy": 10.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 6.5, "cy": 12.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 8.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
    ],
    "palmtree": [
        (_Path, {"d": "M13 8c0-2.76-2.46-5-5.5-5S2 5.24 2 8h2l1-1 1 1h4"}),
        (_Path, {"d": "M13 7.14A5.82 5.82 0 0 1 16.5 6c3.04 0 5.5 2.24 5.5 5h-3l-1-1-1 1h-3"}),
        (_Path, {"d": "M5.89 9.71c-2.15 2.15-2.3 5.47-.35 7.43l4.24-4.25.7-.7.71-.71 2.12-2.12c-1.95-1.96-5.27-1.8-7.42.35"}),
        (_Path, {"d": "M11 15.5c.5 2.5-.17 4.5-1 6.5h4c2-5.5-.5-12-1-14"}),
    ],
    "panda": [
        (_Path, {"d": "M11.25 17.25h1.5L12 18z"}),
        (_Path, {"d": "m15 12 2 2"}),
        (_Path, {"d": "M17.902 6.599a8 8 0 0 0-.5-.5"}),
        (_Path, {"d": "M2 14.5C2 19.47 6.48 22 12 22s10-2.53 10-7.5a10 10 0 0 0-1.3-4.83 4.5 4.5 0 1 0-7.05-5.5 8 8 0 0 0-3.3 0 4.5 4.5 0 1 0-7.04 5.5A10 10 0 0 0 2 14.5"}),
        (_Path, {"d": "M6.099 6.599a8 8 0 0 1 .5-.5"}),
        (_Path, {"d": "m9 12-2 2"}),
    ],
    "panel-bottom": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 15h18"}),
    ],
    "panel-bottom-close": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "m15 8-3 3-3-3"}),
    ],
    "panel-bottom-dashed": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M14 15h1"}),
        (_Path, {"d": "M19 15h2"}),
        (_Path, {"d": "M3 15h2"}),
        (_Path, {"d": "M9 15h1"}),
    ],
    "panel-bottom-inactive": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M14 15h1"}),
        (_Path, {"d": "M19 15h2"}),
        (_Path, {"d": "M3 15h2"}),
        (_Path, {"d": "M9 15h1"}),
    ],
    "panel-bottom-open": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "m9 10 3-3 3 3"}),
    ],
    "panel-left": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
    ],
    "panel-left-close": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "m16 15-3-3 3-3"}),
    ],
    "panel-left-dashed": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 14v1"}),
        (_Path, {"d": "M9 19v2"}),
        (_Path, {"d": "M9 3v2"}),
        (_Path, {"d": "M9 9v1"}),
    ],
    "panel-left-inactive": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 14v1"}),
        (_Path, {"d": "M9 19v2"}),
        (_Path, {"d": "M9 3v2"}),
        (_Path, {"d": "M9 9v1"}),
    ],
    "panel-left-open": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "m14 9 3 3-3 3"}),
    ],
    "panel-left-right-dashed": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M15 15v-1"}),
        (_Path, {"d": "M15 21v-2"}),
        (_Path, {"d": "M15 5V3"}),
        (_Path, {"d": "M9 10V9"}),
        (_Path, {"d": "M9 15v-1"}),
        (_Path, {"d": "M9 21v-2"}),
        (_Path, {"d": "M9 5V3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "panel-right": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "panel-right-close": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M15 3v18"}),
        (_Path, {"d": "m8 9 3 3-3 3"}),
    ],
    "panel-right-dashed": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M15 14v1"}),
        (_Path, {"d": "M15 19v2"}),
        (_Path, {"d": "M15 3v2"}),
        (_Path, {"d": "M15 9v1"}),
    ],
    "panel-right-inactive": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M15 14v1"}),
        (_Path, {"d": "M15 19v2"}),
        (_Path, {"d": "M15 3v2"}),
        (_Path, {"d": "M15 9v1"}),
    ],
    "panel-right-open": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M15 3v18"}),
        (_Path, {"d": "m10 15-3-3 3-3"}),
    ],
    "panel-top": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
    ],
    "panel-top-bottom-dashed": [
        (_Path, {"d": "M14 15h1"}),
        (_Path, {"d": "M14 9h1"}),
        (_Path, {"d": "M19 15h2"}),
        (_Path, {"d": "M19 9h2"}),
        (_Path, {"d": "M3 15h2"}),
        (_Path, {"d": "M3 9h2"}),
        (_Path, {"d": "M9 15h1"}),
        (_Path, {"d": "M9 9h1"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "panel-top-close": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "m9 16 3-3 3 3"}),
    ],
    "panel-top-dashed": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M14 9h1"}),
        (_Path, {"d": "M19 9h2"}),
        (_Path, {"d": "M3 9h2"}),
        (_Path, {"d": "M9 9h1"}),
    ],
    "panel-top-inactive": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M14 9h1"}),
        (_Path, {"d": "M19 9h2"}),
        (_Path, {"d": "M3 9h2"}),
        (_Path, {"d": "M9 9h1"}),
    ],
    "panel-top-open": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "m15 14-3 3-3-3"}),
    ],
    "panels-left-bottom": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "M9 15h12"}),
    ],
    "panels-left-right": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "panels-right-bottom": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 15h12"}),
        (_Path, {"d": "M15 3v18"}),
    ],
    "panels-top-bottom": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M21 9H3"}),
        (_Path, {"d": "M21 15H3"}),
    ],
    "panels-top-left": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M9 21V9"}),
    ],
    "paper-airplane": [
        (_Path, {"d": "M6 12 3.269 3.125A59.769 59.769 0 0 1 21.485 12 59.768 59.768 0 0 1 3.27 20.875L5.999 12Zm0 0h7.5"}),
    ],
    "paper-bag": [
        (_Path, {"d": "M5.364 3.848C4 6 3 9.652 3 12.652V19a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-5c0-2.334-1.816-4.668-2.622-7.002"}),
        (_Path, {"d": "M7 3h11.379a2 2 0 0 1 1.789 1.106l.723 1.447A1 1 0 0 1 19.997 7h-8.525a2 2 0 0 1-1.789-1.106L8.79 4.105a2 2 0 1 0-3.579 1.789l2.261 4.522A5 5 0 0 1 8 12.652V21"}),
    ],
    "paper-clip": [
        (_Path, {"d": "m18.375 12.739-7.693 7.693a4.5 4.5 0 0 1-6.364-6.364l10.94-10.94A3 3 0 1 1 19.5 7.372L8.552 18.32m.009-.01-.01.01m5.699-9.941-7.81 7.81a1.5 1.5 0 0 0 2.112 2.13"}),
    ],
    "paperclip": [
        (_Path, {"d": "m16 6-8.414 8.586a2 2 0 0 0 2.829 2.829l8.414-8.586a4 4 0 1 0-5.657-5.657l-8.379 8.551a6 6 0 1 0 8.485 8.485l8.379-8.551"}),
    ],
    "parasol": [
        (_Path, {"d": "M12.5 11.134 18.196 21"}),
        (_Path, {"d": "M20.425 5.299a10 10 0 0 0-16.941 9.78c.183.563.843.774 1.355.478L20.16 6.711c.512-.296.66-.973.264-1.413"}),
        (_Path, {"d": "M21 21H3"}),
    ],
    "parentheses": [
        (_Path, {"d": "M8 21s-4-3-4-9 4-9 4-9"}),
        (_Path, {"d": "M16 3s4 3 4 9-4 9-4 9"}),
    ],
    "park": [
        (_Path, {"d": "M12 18h10"}),
        (_Path, {"d": "M13.248 9.998A4.5 4.5 0 0 0 11.75 8.6V8a1 1 0 0 0-7.5 0 4.9 4.9 0 0 0 2.25 9H8"}),
        (_Path, {"d": "m15 14-2 6"}),
        (_Path, {"d": "m19 14 2 6"}),
        (_Path, {"d": "M21 14h-8"}),
        (_Path, {"d": "M8 20v-5.922a2 2 0 0 0-.586-1.414L6.5 11.75"}),
        (_Path, {"d": "M9.205 12.795 8 14"}),
        (_Circle, {"cx": 19, "cy": 6, "r": 2}),
    ],
    "parking-circle": [
        (_Path, {"d": "M9 12h4a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V16"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "parking-circle-off": [
        (_Path, {"d": "M12 12h1a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V9"}),
        (_Path, {"d": "M15.652 21.31A10 10 0 0 1 2.691 8.348"}),
        (_Path, {"d": "M22 22 2 2"}),
        (_Path, {"d": "M4.929 4.929a10 10 0 0 1 16.729 4.483 10 10 0 0 1-2.588 9.658"}),
        (_Path, {"d": "M9 14.657V16"}),
    ],
    "parking-meter": [
        (_Path, {"d": "M11 15h2"}),
        (_Path, {"d": "M12 12v3"}),
        (_Path, {"d": "M12 19v3"}),
        (_Path, {"d": "M15.282 19a1 1 0 0 0 .948-.68l2.37-6.988a7 7 0 1 0-13.2 0l2.37 6.988a1 1 0 0 0 .948.68z"}),
        (_Path, {"d": "M9 9a3 3 0 1 1 6 0"}),
    ],
    "parking-square": [
        (_Path, {"d": "M9 12h4a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V16"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "parking-square-off": [
        (_Path, {"d": "M12 12h1a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V9"}),
        (_Path, {"d": "M15.343 21H5a2 2 0 0 1-2-2V8.657"}),
        (_Path, {"d": "M22 22 2 2"}),
        (_Path, {"d": "M3.586 3.586A2 2 0 0 1 5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-.586 1.414"}),
        (_Path, {"d": "M9 14.657V16"}),
    ],
    "party-popper": [
        (_Path, {"d": "M10 2.015a3 3 0 0 1 .836 3.216"}),
        (_Path, {"d": "M14.53 8.849c0-.798.37-1.596 1.755-1.596 1.126 0 1.855-.515 1.855-1.684C18.153 2.948 20.6 2 22 2"}),
        (_Path, {"d": "M15 2h.01"}),
        (_Path, {"d": "M21 16h.01"}),
        (_Path, {"d": "M22 11.764a3 3 0 0 0-4.246.247"}),
        (_Path, {"d": "M22 7h.01"}),
        (_Path, {"d": "M3.828 15.828 8.13 20.13"}),
        (_Path, {"d": "m5.46 11.462 7.001 7"}),
        (_Path, {"d": "M6 3h.01"}),
        (_Path, {"d": "M6.591 8.465a1 1 0 0 1 1.585-.249l7.595 7.454a1 1 0 0 1-.341 1.646l-12.134 4.68A1 1 0 0 1 2 20.713L6.54 8.579z"}),
    ],
    "pause": [
        (_Rect, {"x": 14, "y": 3, "width": 5, "height": 18, "rx": 1}),
        (_Rect, {"x": 5, "y": 3, "width": 5, "height": 18, "rx": 1}),
    ],
    "pause-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Line, {"x1": 10, "x2": 10, "y1": 15, "y2": 9}),
        (_Line, {"x1": 14, "x2": 14, "y1": 15, "y2": 9}),
    ],
    "pause-octagon": [
        (_Path, {"d": "M10 15V9"}),
        (_Path, {"d": "M14 15V9"}),
        (_Path, {"d": "M2.586 16.726A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2h6.624a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586z"}),
    ],
    "paw-print": [
        (_Circle, {"cx": 11, "cy": 4, "r": 2}),
        (_Circle, {"cx": 18, "cy": 8, "r": 2}),
        (_Circle, {"cx": 20, "cy": 16, "r": 2}),
        (_Path, {"d": "M9 10a5 5 0 0 1 5 5v3.5a3.5 3.5 0 0 1-6.84 1.045q-.64-2.065-2.7-2.705A3.5 3.5 0 0 1 5.5 10Z"}),
    ],
    "pc-case": [
        (_Rect, {"width": 14, "height": 20, "x": 5, "y": 2, "rx": 2}),
        (_Path, {"d": "M15 14h.01"}),
        (_Path, {"d": "M9 6h6"}),
        (_Path, {"d": "M9 10h6"}),
    ],
    "pen": [
        (_Path, {"d": "M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"}),
    ],
    "pen-box": [
        (_Path, {"d": "M12 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"}),
        (_Path, {"d": "M18.375 2.625a1 1 0 0 1 3 3l-9.013 9.014a2 2 0 0 1-.853.505l-2.873.84a.5.5 0 0 1-.62-.62l.84-2.873a2 2 0 0 1 .506-.852z"}),
    ],
    "pen-line": [
        (_Path, {"d": "M13 21h8"}),
        (_Path, {"d": "M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"}),
    ],
    "pen-off": [
        (_Path, {"d": "m10 10-6.157 6.162a2 2 0 0 0-.5.833l-1.322 4.36a.5.5 0 0 0 .622.624l4.358-1.323a2 2 0 0 0 .83-.5L14 13.982"}),
        (_Path, {"d": "m12.829 7.172 4.359-4.346a1 1 0 1 1 3.986 3.986l-4.353 4.353"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "pen-square": [
        (_Path, {"d": "M12 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"}),
        (_Path, {"d": "M18.375 2.625a1 1 0 0 1 3 3l-9.013 9.014a2 2 0 0 1-.853.505l-2.873.84a.5.5 0 0 1-.62-.62l.84-2.873a2 2 0 0 1 .506-.852z"}),
    ],
    "pen-tool": [
        (_Path, {"d": "m18 13-.654-4.736a4 4 0 0 0-2.756-3.266l-9.163-2.9a2 2 0 0 0-2.017.493l-.82.819a2 2 0 0 0-.492 2.017l2.9 9.163a4 4 0 0 0 3.266 2.756L13 18"}),
        (_Path, {"d": "M18.648 12.352a1.205 1.205 0 0 1 1.704 0l1.296 1.296a1.205 1.205 0 0 1 0 1.704l-6.296 6.296a1.205 1.205 0 0 1-1.704 0l-1.296-1.296a1.205 1.205 0 0 1 0-1.704z"}),
        (_Path, {"d": "m3 3 6.586 6.586"}),
        (_Circle, {"cx": 11, "cy": 11, "r": 2}),
    ],
    "pencil": [
        (_Path, {"d": "M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"}),
        (_Path, {"d": "m15 5 4 4"}),
    ],
    "pencil-line": [
        (_Path, {"d": "M13 21h8"}),
        (_Path, {"d": "m15 5 4 4"}),
        (_Path, {"d": "M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"}),
    ],
    "pencil-off": [
        (_Path, {"d": "m10 10-6.157 6.162a2 2 0 0 0-.5.833l-1.322 4.36a.5.5 0 0 0 .622.624l4.358-1.323a2 2 0 0 0 .83-.5L14 13.982"}),
        (_Path, {"d": "m12.829 7.172 4.359-4.346a1 1 0 1 1 3.986 3.986l-4.353 4.353"}),
        (_Path, {"d": "m15 5 4 4"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "pencil-ruler": [
        (_Path, {"d": "M13 7 8.7 2.7a2.41 2.41 0 0 0-3.4 0L2.7 5.3a2.41 2.41 0 0 0 0 3.4L7 13"}),
        (_Path, {"d": "m8 6 2-2"}),
        (_Path, {"d": "m18 16 2-2"}),
        (_Path, {"d": "m17 11 4.3 4.3c.94.94.94 2.46 0 3.4l-2.6 2.6c-.94.94-2.46.94-3.4 0L11 17"}),
        (_Path, {"d": "M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"}),
        (_Path, {"d": "m15 5 4 4"}),
    ],
    "pencil-sparkles": [
        (_Path, {"d": "M10 3H8"}),
        (_Path, {"d": "m15.007 5.008 3.987 3.986"}),
        (_Path, {"d": "M20 15v4"}),
        (_Path, {"d": "M21.174 6.813a2.82 2.82 0 0 0-3.986-3.987L3.842 16.175a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"}),
        (_Path, {"d": "M22 17h-4"}),
        (_Path, {"d": "M4 5v4"}),
        (_Path, {"d": "M6 7H2"}),
        (_Path, {"d": "M9 2v2"}),
    ],
    "pencil-square": [
        (_Path, {"d": "m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Zm0 0L19.5 7.125M18 14v4.75A2.25 2.25 0 0 1 15.75 21H5.25A2.25 2.25 0 0 1 3 18.75V8.25A2.25 2.25 0 0 1 5.25 6H10"}),
    ],
    "pentagon": [
        (_Path, {"d": "M10.83 2.38a2 2 0 0 1 2.34 0l8 5.74a2 2 0 0 1 .73 2.25l-3.04 9.26a2 2 0 0 1-1.9 1.37H7.04a2 2 0 0 1-1.9-1.37L2.1 10.37a2 2 0 0 1 .73-2.25z"}),
    ],
    "percent": [
        (_Line, {"x1": 19, "x2": 5, "y1": 5, "y2": 19}),
        (_Circle, {"cx": 6.5, "cy": 6.5, "r": 2.5}),
        (_Circle, {"cx": 17.5, "cy": 17.5, "r": 2.5}),
    ],
    "percent-badge": [
        (_Path, {"d": "m8.99 14.993 6-6m6 3.001c0 1.268-.63 2.39-1.593 3.069a3.746 3.746 0 0 1-1.043 3.296 3.745 3.745 0 0 1-3.296 1.043 3.745 3.745 0 0 1-3.068 1.593c-1.268 0-2.39-.63-3.068-1.593a3.745 3.745 0 0 1-3.296-1.043 3.746 3.746 0 0 1-1.043-3.297 3.746 3.746 0 0 1-1.593-3.068c0-1.268.63-2.39 1.593-3.068a3.746 3.746 0 0 1 1.043-3.297 3.745 3.745 0 0 1 3.296-1.042 3.745 3.745 0 0 1 3.068-1.594c1.268 0 2.39.63 3.068 1.593a3.745 3.745 0 0 1 3.296 1.043 3.746 3.746 0 0 1 1.043 3.297 3.746 3.746 0 0 1 1.593 3.068ZM9.74 9.743h.008v.007H9.74v-.007Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm4.125 4.5h.008v.008h-.008v-.008Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"}),
    ],
    "percent-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "M9 9h.01"}),
        (_Path, {"d": "M15 15h.01"}),
    ],
    "percent-diamond": [
        (_Path, {"d": "M2.7 10.3a2.41 2.41 0 0 0 0 3.41l7.59 7.59a2.41 2.41 0 0 0 3.41 0l7.59-7.59a2.41 2.41 0 0 0 0-3.41L13.7 2.71a2.41 2.41 0 0 0-3.41 0Z"}),
        (_Path, {"d": "M9.2 9.2h.01"}),
        (_Path, {"d": "m14.5 9.5-5 5"}),
        (_Path, {"d": "M14.7 14.8h.01"}),
    ],
    "percent-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "M9 9h.01"}),
        (_Path, {"d": "M15 15h.01"}),
    ],
    "perfume-bottle": [
        (_Path, {"d": "M5 22h6.072"}),
        (_Path, {"d": "M15 5c8-1 8.328 7.676 5 9.536"}),
        (_Path, {"d": "M15.802 10.308C14.776 9.465 14 8.496 14 7"}),
        (_Path, {"d": "M2 2h.01"}),
        (_Path, {"d": "M2 7h.01"}),
        (_Path, {"d": "M5 4.5h.01"}),
        (_Path, {"d": "M8.127 22A8 8 0 0 1 4 15a3 3 0 0 1 .879-2.121C6.879 10.879 10 10 10 7"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 4}),
        (_Rect, {"x": 9, "y": 2, "width": 6, "height": 5, "rx": 1}),
    ],
    "person": [
        (_Path, {"d": "M12 8v6"}),
        (_Path, {"d": "m15 21-.578-1.734A26.6 26.6 0 0 0 12 14a26.6 26.6 0 0 0-2.422 5.266L9 21"}),
        (_Path, {"d": "M7 13s2.415-5 5-5 5 5 5 5"}),
        (_Circle, {"cx": 12, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-arms-spread": [
        (_Path, {"d": "M12 8v6"}),
        (_Path, {"d": "m16 21-.59-1.27A32.6 32.6 0 0 0 12 14a32.6 32.6 0 0 0-3.41 5.73L8 21"}),
        (_Path, {"d": "M5 6s3.5 2 7 2 7-2 7-2"}),
        (_Circle, {"cx": 12, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-cycling": [
        (_Path, {"d": "M12 17.5v-2.672a2 2 0 0 0-.586-1.414l-2.006-2.006a.5.5 0 0 1 .053-.754l3.116-2.337a.5.5 0 0 1 .716.123l1.113 1.67a2 2 0 0 0 1.664.89H17"}),
        (_Circle, {"cx": 16, "cy": 5, "r": 1, "fill": "currentColor"}),
        (_Circle, {"cx": 18.5, "cy": 17.5, "r": 3.5}),
        (_Circle, {"cx": 5.5, "cy": 17.5, "r": 3.5}),
    ],
    "person-ellipse": [
        (_Path, {"d": "M12 7v5.077"}),
        (_Path, {"d": "m14 18-.097-.679A13.6 13.6 0 0 0 12 12.077a13.6 13.6 0 0 0-1.903 5.244L10 18"}),
        (_Path, {"d": "M6.43 14.678C3.758 15.396 2 16.616 2 18c0 2.21 4.477 4 10 4s10-1.79 10-4c0-1.384-1.758-2.604-4.43-3.322"}),
        (_Path, {"d": "M8 11s1.932-4 4-4 4 4 4 4"}),
        (_Circle, {"cx": 12, "cy": 3, "r": 1, "fill": "currentColor"}),
    ],
    "person-height": [
        (_Path, {"d": "m11 21-.578-1.734A26.6 26.6 0 0 0 8 14a26.6 26.6 0 0 0-2.422 5.266L5 21"}),
        (_Path, {"d": "M21 12h-4"}),
        (_Path, {"d": "M21 16h-2"}),
        (_Path, {"d": "M21 20h-4"}),
        (_Path, {"d": "M21 4h-4"}),
        (_Path, {"d": "M21 8h-2"}),
        (_Path, {"d": "M3 13s2.415-5 5-5 5 5 5 5"}),
        (_Path, {"d": "M8 8v6"}),
        (_Circle, {"cx": 8, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-running": [
        (_Path, {"d": "M14 21v-3.599a2 2 0 0 0-.857-1.64l-1.886-1.314a2 2 0 0 1-.74-2.317L12 8"}),
        (_Path, {"d": "M19 11h-2.173a1 1 0 0 1-.835-.45L14.904 8.9a2 2 0 0 0-1.67-.9H9.597a2 2 0 0 0-1.485.66L6 11"}),
        (_Path, {"d": "M4 19h2.354a2 2 0 0 0 1.725-.988l.58-.988"}),
        (_Circle, {"cx": 13, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-sitting": [
        (_Path, {"d": "M13 18h-2.959a3 3 0 0 1-2.959-2.507L6 9"}),
        (_Path, {"d": "M17 21v-6a1 1 0 0 0-1-1h-4.153a1 1 0 0 1-.986-.836L10 8"}),
        (_Circle, {"cx": 10, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-standing": [
        (_Path, {"d": "M12 8v6"}),
        (_Path, {"d": "m16 21-.59-1.27A32.6 32.6 0 0 0 12 14a32.6 32.6 0 0 0-3.41 5.73L8 21"}),
        (_Path, {"d": "M5 6s3.5 2 7 2 7-2 7-2"}),
        (_Circle, {"cx": 12, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-swimming": [
        (_Path, {"d": "m11 10-4 5"}),
        (_Path, {"d": "M2 15q2.5 2 5 0t5 0 5 0 5 0"}),
        (_Path, {"d": "M2 20q2.5 2 5 0t5 0 5 0 5 0"}),
        (_Path, {"d": "M6 4s.17 4.706 5 6c.978.262 2.092.617 2.745 1C16.315 12.507 17 15 17 15"}),
        (_Circle, {"cx": 14.914, "cy": 6.414, "r": 1, "fill": "currentColor"}),
    ],
    "person-walking": [
        (_Path, {"d": "m17 21-1.774-4.119a2 2 0 0 0-.694-.85l-2.275-1.584a2 2 0 0 1-.74-2.317L13 8"}),
        (_Path, {"d": "m6 21 2.429-1.62a2 2 0 0 0 .788-1.031l.442-1.325"}),
        (_Path, {"d": "m7 12 1.16-2.32a2 2 0 0 1 1.046-.962l1.436-.575A2 2 0 0 1 11.385 8h2.174a2 2 0 0 1 1.897 1.367l.282.847a2 2 0 0 0 1.003 1.156L18 12"}),
        (_Circle, {"cx": 14, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-walking-cane": [
        (_Path, {"d": "m12 21-1.796-5.069a2 2 0 0 0-.693-.937l-1.56-1.16a1 1 0 0 1-.4-.893L8 8"}),
        (_Path, {"d": "m21 21-6-9h-1.392a2 2 0 0 1-1.696-.94l-1.325-2.12A2 2 0 0 0 8.893 8H7.385a2 2 0 0 0-.743.143l-1.436.575a2 2 0 0 0-1.046.962L3 12"}),
        (_Path, {"d": "m3 21 2.035-1.645a2 2 0 0 0 .696-1.122l.384-1.733"}),
        (_Circle, {"cx": 9, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-walking-stick": [
        (_Path, {"d": "m15 21-1.774-4.119a2 2 0 0 0-.694-.85l-2.275-1.584a2 2 0 0 1-.74-2.317L11 8"}),
        (_Path, {"d": "M19 21v-9"}),
        (_Path, {"d": "m4 21 2.429-1.62a2 2 0 0 0 .788-1.031l.442-1.325"}),
        (_Path, {"d": "m5 12 1.16-2.32a2 2 0 0 1 1.046-.962l1.436-.575A2 2 0 0 1 9.385 8h2.379a2 2 0 0 1 1.789 1.106l1.036 2.071a2 2 0 0 0 1.303 1.046L19 13"}),
        (_Circle, {"cx": 12, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-wheelchair": [
        (_Path, {"d": "M5 13a5 5 0 0 0 8 6"}),
        (_Path, {"d": "M9 11h4"}),
        (_Path, {"d": "M9 8v6a1 1 0 0 0 1 1h5.256a1 1 0 0 1 .958.713l1.072 3.574a1 1 0 0 0 .958.713H19"}),
        (_Circle, {"cx": 9, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "person-wheelchair-mobility": [
        (_Path, {"d": "M13.76 17.5a5 5 0 0 0-6.88-6"}),
        (_Path, {"d": "M18 19v-5.78a1 1 0 0 0-1.196-.98L13 13"}),
        (_Path, {"d": "M4.24 14.5a5 5 0 0 0 6.88 6"}),
        (_Path, {"d": "m5 8 2.527-2.527a1 1 0 0 1 1.091-.215l4.802 2a.5.5 0 0 1 .215.753L11.14 11.5"}),
        (_Circle, {"cx": 16, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "persons-holding-hands": [
        (_Path, {"d": "m10 21-.578-1.734A26.6 26.6 0 0 0 7 14a26.6 26.6 0 0 0-2.422 5.266L4 21"}),
        (_Path, {"d": "M17 8v6"}),
        (_Path, {"d": "M2 13s2.415-5 5-5 5 5 5 5 2.415-5 5-5 5 5 5 5"}),
        (_Path, {"d": "m20 21-.578-1.734A26.6 26.6 0 0 0 17 14a26.6 26.6 0 0 0-2.422 5.266L14 21"}),
        (_Path, {"d": "M7 8v6"}),
        (_Circle, {"cx": 17, "cy": 4, "r": 1, "fill": "currentColor"}),
        (_Circle, {"cx": 7, "cy": 4, "r": 1, "fill": "currentColor"}),
    ],
    "phi": [
        (_Path, {"d": "M12 2v20"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 7}),
    ],
    "philippine-peso": [
        (_Path, {"d": "M4 12h16"}),
        (_Path, {"d": "M4 8h16"}),
        (_Path, {"d": "M6 20V5a1 1 0 0 1 1-1h5a6 6 0 0 1 0 12H6"}),
    ],
    "phone": [
        (_Path, {"d": "M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"}),
    ],
    "phone-arrow-down-left": [
        (_Path, {"d": "M14.25 9.75v-4.5m0 4.5h4.5m-4.5 0 6-6m-3 18c-8.284 0-15-6.716-15-15V4.5A2.25 2.25 0 0 1 4.5 2.25h1.372c.516 0 .966.351 1.091.852l1.106 4.423c.11.44-.054.902-.417 1.173l-1.293.97a1.062 1.062 0 0 0-.38 1.21 12.035 12.035 0 0 0 7.143 7.143c.441.162.928-.004 1.21-.38l.97-1.293a1.125 1.125 0 0 1 1.173-.417l4.423 1.106c.5.125.852.575.852 1.091V19.5a2.25 2.25 0 0 1-2.25 2.25h-2.25Z"}),
    ],
    "phone-arrow-up-right": [
        (_Path, {"d": "M20.25 3.75v4.5m0-4.5h-4.5m4.5 0-6 6m3 12c-8.284 0-15-6.716-15-15V4.5A2.25 2.25 0 0 1 4.5 2.25h1.372c.516 0 .966.351 1.091.852l1.106 4.423c.11.44-.054.902-.417 1.173l-1.293.97a1.062 1.062 0 0 0-.38 1.21 12.035 12.035 0 0 0 7.143 7.143c.441.162.928-.004 1.21-.38l.97-1.293a1.125 1.125 0 0 1 1.173-.417l4.423 1.106c.5.125.852.575.852 1.091V19.5a2.25 2.25 0 0 1-2.25 2.25h-2.25Z"}),
    ],
    "phone-call": [
        (_Path, {"d": "M13 2a9 9 0 0 1 9 9"}),
        (_Path, {"d": "M13 6a5 5 0 0 1 5 5"}),
        (_Path, {"d": "M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"}),
    ],
    "phone-forwarded": [
        (_Path, {"d": "M14 6h8"}),
        (_Path, {"d": "m18 2 4 4-4 4"}),
        (_Path, {"d": "M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"}),
    ],
    "phone-incoming": [
        (_Path, {"d": "M16 2v6h6"}),
        (_Path, {"d": "m22 2-6 6"}),
        (_Path, {"d": "M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"}),
    ],
    "phone-log": [
        (_Path, {"d": "M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"}),
        (_Path, {"d": "M14.396 4.171h7.171"}),
        (_Path, {"d": "M17.343 8.17h4.224"}),
    ],
    "phone-missed": [
        (_Path, {"d": "m16 2 6 6"}),
        (_Path, {"d": "m22 2-6 6"}),
        (_Path, {"d": "M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"}),
    ],
    "phone-off": [
        (_Path, {"d": "M10.1 13.9a14 14 0 0 0 3.732 2.668 1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2 18 18 0 0 1-12.728-5.272"}),
        (_Path, {"d": "M22 2 2 22"}),
        (_Path, {"d": "M4.76 13.582A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 .244.473"}),
    ],
    "phone-outgoing": [
        (_Path, {"d": "m16 8 6-6"}),
        (_Path, {"d": "M22 8V2h-6"}),
        (_Path, {"d": "M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"}),
    ],
    "phone-x-mark": [
        (_Path, {"d": "M15.75 3.75 18 6m0 0 2.25 2.25M18 6l2.25-2.25M18 6l-2.25 2.25m1.5 13.5c-8.284 0-15-6.716-15-15V4.5A2.25 2.25 0 0 1 4.5 2.25h1.372c.516 0 .966.351 1.091.852l1.106 4.423c.11.44-.054.902-.417 1.173l-1.293.97a1.062 1.062 0 0 0-.38 1.21 12.035 12.035 0 0 0 7.143 7.143c.441.162.928-.004 1.21-.38l.97-1.293a1.125 1.125 0 0 1 1.173-.417l4.423 1.106c.5.125.852.575.852 1.091V19.5a2.25 2.25 0 0 1-2.25 2.25h-2.25Z"}),
    ],
    "photo": [
        (_Path, {"d": "m2.25 15.75 5.159-5.159a2.25 2.25 0 0 1 3.182 0l5.159 5.159m-1.5-1.5 1.409-1.409a2.25 2.25 0 0 1 3.182 0l2.909 2.909m-18 3.75h16.5a1.5 1.5 0 0 0 1.5-1.5V6a1.5 1.5 0 0 0-1.5-1.5H3.75A1.5 1.5 0 0 0 2.25 6v12a1.5 1.5 0 0 0 1.5 1.5Zm10.5-11.25h.008v.008h-.008V8.25Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"}),
    ],
    "pi": [
        (_Line, {"x1": 9, "x2": 9, "y1": 4, "y2": 20}),
        (_Path, {"d": "M4 7c0-1.7 1.3-3 3-3h13"}),
        (_Path, {"d": "M18 20c-1.7 0-3-1.3-3-3V4"}),
    ],
    "pi-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 7h10"}),
        (_Path, {"d": "M10 7v10"}),
        (_Path, {"d": "M16 17a2 2 0 0 1-2-2V7"}),
    ],
    "piano": [
        (_Path, {"d": "M10 13v4"}),
        (_Path, {"d": "M14 13v4"}),
        (_Path, {"d": "M18 13v4"}),
        (_Path, {"d": "M2 13h20"}),
        (_Path, {"d": "M22 11.5A3.5 3.5 0 0 0 18.5 8a3.52 3.52 0 0 1-3.173-2A7 7 0 0 0 2 9v10a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2z"}),
        (_Path, {"d": "M6 13v4"}),
    ],
    "pickaxe": [
        (_Path, {"d": "m14 13-8.381 8.38a1 1 0 0 1-3.001-3L11 9.999"}),
        (_Path, {"d": "M15.973 4.027A13 13 0 0 0 5.902 2.373c-1.398.342-1.092 2.158.277 2.601a19.9 19.9 0 0 1 5.822 3.024"}),
        (_Path, {"d": "M16.001 11.999a19.9 19.9 0 0 1 3.024 5.824c.444 1.369 2.26 1.676 2.603.278A13 13 0 0 0 20 8.069"}),
        (_Path, {"d": "M18.352 3.352a1.205 1.205 0 0 0-1.704 0l-5.296 5.296a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l5.296-5.296a1.205 1.205 0 0 0 0-1.704z"}),
    ],
    "picture-in-picture": [
        (_Path, {"d": "M2 10h6V4"}),
        (_Path, {"d": "m2 4 6 6"}),
        (_Path, {"d": "M21 10V7a2 2 0 0 0-2-2h-7"}),
        (_Path, {"d": "M3 14v2a2 2 0 0 0 2 2h3"}),
        (_Rect, {"x": 12, "y": 14, "width": 10, "height": 7, "rx": 1}),
    ],
    "picture-in-picture-2": [
        (_Path, {"d": "M21 9V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v10c0 1.1.9 2 2 2h4"}),
        (_Rect, {"width": 10, "height": 7, "x": 12, "y": 13, "rx": 2}),
    ],
    "pie-chart": [
        (_Path, {"d": "M21 12c.552 0 1.005-.449.95-.998a10 10 0 0 0-8.953-8.951c-.55-.055-.998.398-.998.95v8a1 1 0 0 0 1 1z"}),
        (_Path, {"d": "M21.21 15.89A10 10 0 1 1 8 2.83"}),
    ],
    "piggy-bank": [
        (_Path, {"d": "M11 17h3v2a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-3a3.16 3.16 0 0 0 2-2h1a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1h-1a5 5 0 0 0-2-4V3a4 4 0 0 0-3.2 1.6l-.3.4H11a6 6 0 0 0-6 6v1a5 5 0 0 0 2 4v3a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1z"}),
        (_Path, {"d": "M16 10h.01"}),
        (_Path, {"d": "M2 8v1a2 2 0 0 0 2 2h1"}),
    ],
    "pilcrow": [
        (_Path, {"d": "M13 4v16"}),
        (_Path, {"d": "M17 4v16"}),
        (_Path, {"d": "M19 4H9.5a4.5 4.5 0 0 0 0 9H13"}),
    ],
    "pilcrow-left": [
        (_Path, {"d": "M14 3v11"}),
        (_Path, {"d": "M14 9h-3a3 3 0 0 1 0-6h9"}),
        (_Path, {"d": "M18 3v11"}),
        (_Path, {"d": "M22 18H2l4-4"}),
        (_Path, {"d": "m6 22-4-4"}),
    ],
    "pilcrow-right": [
        (_Path, {"d": "M10 3v11"}),
        (_Path, {"d": "M10 9H7a1 1 0 0 1 0-6h8"}),
        (_Path, {"d": "M14 3v11"}),
        (_Path, {"d": "m18 14 4 4H2"}),
        (_Path, {"d": "m22 18-4 4"}),
    ],
    "pilcrow-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 12H9.5a2.5 2.5 0 0 1 0-5H17"}),
        (_Path, {"d": "M12 7v10"}),
        (_Path, {"d": "M16 7v10"}),
    ],
    "pill": [
        (_Path, {"d": "m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7"}),
        (_Path, {"d": "m8.5 8.5 7 7"}),
    ],
    "pill-bottle": [
        (_Path, {"d": "M18 11h-4a1 1 0 0 0-1 1v5a1 1 0 0 0 1 1h4"}),
        (_Path, {"d": "M6 7v13a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V7"}),
        (_Rect, {"width": 16, "height": 5, "x": 4, "y": 2, "rx": 1}),
    ],
    "pin": [
        (_Path, {"d": "M12 17v5"}),
        (_Path, {"d": "M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z"}),
    ],
    "pin-off": [
        (_Path, {"d": "M12 17v5"}),
        (_Path, {"d": "M15 9.34V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H7.89"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M9 9v1.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h11"}),
    ],
    "pipette": [
        (_Path, {"d": "m12 9-8.414 8.414A2 2 0 0 0 3 18.828v1.344a2 2 0 0 1-.586 1.414A2 2 0 0 1 3.828 21h1.344a2 2 0 0 0 1.414-.586L15 12"}),
        (_Path, {"d": "m18 9 .4.4a1 1 0 1 1-3 3l-3.8-3.8a1 1 0 1 1 3-3l.4.4 3.4-3.4a1 1 0 1 1 3 3z"}),
        (_Path, {"d": "m2 22 .414-.414"}),
    ],
    "pizza": [
        (_Path, {"d": "m12 14-1 1"}),
        (_Path, {"d": "m13.75 18.25-1.25 1.42"}),
        (_Path, {"d": "M17.775 5.654a15.68 15.68 0 0 0-12.121 12.12"}),
        (_Path, {"d": "M18.8 9.3a1 1 0 0 0 2.1 7.7"}),
        (_Path, {"d": "M21.964 20.732a1 1 0 0 1-1.232 1.232l-18-5a1 1 0 0 1-.695-1.232A19.68 19.68 0 0 1 15.732 2.037a1 1 0 0 1 1.232.695z"}),
    ],
    "plane": [
        (_Path, {"d": "M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2"}),
    ],
    "plane-landing": [
        (_Path, {"d": "M2 22h20"}),
        (_Path, {"d": "M3.77 10.77 2 9l2-4.5 1.1.55c.55.28.9.84.9 1.45s.35 1.17.9 1.45L8 8.5l3-6 1.05.53a2 2 0 0 1 1.09 1.52l.72 5.4a2 2 0 0 0 1.09 1.52l4.4 2.2c.42.22.78.55 1.01.96l.6 1.03c.49.88-.06 1.98-1.06 2.1l-1.18.15c-.47.06-.95-.02-1.37-.24L4.29 11.15a2 2 0 0 1-.52-.38"}),
    ],
    "plane-off": [
        (_Path, {"d": "M16.328 10.672 19.5 7.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5l-3.172 3.172"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M6.594 6.594 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2l-.394-1.794"}),
    ],
    "plane-takeoff": [
        (_Path, {"d": "M2 22h20"}),
        (_Path, {"d": "M6.36 17.4 4 17l-2-4 1.1-.55a2 2 0 0 1 1.8 0l.17.1a2 2 0 0 0 1.8 0L8 12 5 6l.9-.45a2 2 0 0 1 2.09.2l4.02 3a2 2 0 0 0 2.1.2l4.19-2.06a2.4 2.4 0 0 1 1.73-.17L21 7a1.4 1.4 0 0 1 .87 1.99l-.38.76c-.23.46-.6.84-1.07 1.08L7.58 17.2a2 2 0 0 1-1.22.18Z"}),
    ],
    "plant-pot": [
        (_Path, {"d": "M14 8.536V6a4 4 0 0 1 4-4h1.5a.5.5 0 0 1 .5.5V4a4 4 0 0 1-4 4 4 4 0 0 0-4 4 5 5 0 0 1-8-4 5 5 0 0 1 8 4c0 2 1 3 1 5"}),
        (_Path, {"d": "m18 17-1.085 3.58A2 2 0 0 1 15 22H9.002a2 2 0 0 1-1.913-1.418L6 17"}),
        (_Path, {"d": "M5 17h14"}),
    ],
    "play": [
        (_Path, {"d": "M5 5a2 2 0 0 1 3.008-1.728l11.997 6.998a2 2 0 0 1 .003 3.458l-12 7A2 2 0 0 1 5 19z"}),
    ],
    "play-circle": [
        (_Path, {"d": "M9 9.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997A1 1 0 0 1 9 14.996z"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "play-off": [
        (_Path, {"d": "m10.215 4.56 9.79 5.71a2 2 0 0 1 .003 3.458l-.393.23"}),
        (_Path, {"d": "m16.042 16.042-8.034 4.686A2 2 0 0 1 5 19V5"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "play-pause": [
        (_Path, {"d": "M21 7.5V18M15 7.5V18M3 16.811V8.69c0-.864.933-1.406 1.683-.977l7.108 4.061a1.125 1.125 0 0 1 0 1.954l-7.108 4.061A1.125 1.125 0 0 1 3 16.811Z"}),
    ],
    "play-square": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M9 9.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997A1 1 0 0 1 9 14.996z"}),
    ],
    "playing-card": [
        (_Path, {"d": "M12.832 8.445a1 1 0 0 0-1.589-.098l-2.075 3.098a1 1 0 0 0 0 1.11l2 3a1 1 0 0 0 1.664 0l2-3a1 1 0 0 0 0-1.11z"}),
        (_Rect, {"x": 5, "y": 2, "width": 14, "height": 20, "rx": 2}),
    ],
    "playing-cards": [
        (_Path, {"d": "M14.832 8.445a1 1 0 0 0-1.589-.098l-2.075 3.098a1 1 0 0 0 0 1.11l2 3a1 1 0 0 0 1.664 0l2-3a1 1 0 0 0 0-1.11z"}),
        (_Path, {"d": "m7.18 20.827-5-11a2 2 0 0 1 .993-2.647L7 5.44"}),
        (_Rect, {"x": 7, "y": 2, "width": 14, "height": 20, "rx": 2}),
    ],
    "playing-cards-fan": [
        (_Path, {"d": "M12.65 7.65a2 2 0 0 1 2.629-1.046l5.51 2.374a2 2 0 0 1 1.046 2.628l-3.957 9.184a2 2 0 0 1-2.628 1.046l-5.51-2.374a2 2 0 0 1-1.046-2.628z"}),
        (_Path, {"d": "M18 7.777V4a2 2 0 0 0-2-2h-6a2 2 0 0 0-2 2v10a2 2 0 0 0 1.137 1.805"}),
        (_Path, {"d": "m8 4.389-4.364.809a2 2 0 0 0-1.602 2.33l1.822 9.833a2 2 0 0 0 2.331 1.602l2.542-.47"}),
    ],
    "plug": [
        (_Path, {"d": "M12 22v-5"}),
        (_Path, {"d": "M15 8V2"}),
        (_Path, {"d": "M17 8a1 1 0 0 1 1 1v4a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V9a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M9 8V2"}),
    ],
    "plug-2": [
        (_Path, {"d": "M9 2v6"}),
        (_Path, {"d": "M15 2v6"}),
        (_Path, {"d": "M12 17v5"}),
        (_Path, {"d": "M5 8h14"}),
        (_Path, {"d": "M6 11V8h12v3a6 6 0 1 1-12 0"}),
    ],
    "plug-zap": [
        (_Path, {"d": "M6.3 20.3a2.4 2.4 0 0 0 3.4 0L12 18l-6-6-2.3 2.3a2.4 2.4 0 0 0 0 3.4Z"}),
        (_Path, {"d": "m2 22 3-3"}),
        (_Path, {"d": "M7.5 13.5 10 11"}),
        (_Path, {"d": "M10.5 16.5 13 14"}),
        (_Path, {"d": "m18 3-4 4h6l-4 4"}),
    ],
    "plug-zap-2": [
        (_Path, {"d": "M6.3 20.3a2.4 2.4 0 0 0 3.4 0L12 18l-6-6-2.3 2.3a2.4 2.4 0 0 0 0 3.4Z"}),
        (_Path, {"d": "m2 22 3-3"}),
        (_Path, {"d": "M7.5 13.5 10 11"}),
        (_Path, {"d": "M10.5 16.5 13 14"}),
        (_Path, {"d": "m18 3-4 4h6l-4 4"}),
    ],
    "plus": [
        (_Path, {"d": "M5 12h14"}),
        (_Path, {"d": "M12 5v14"}),
    ],
    "plus-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "M12 8v8"}),
    ],
    "plus-small": [
        (_Path, {"d": "M12 6v12m6-6H6"}),
    ],
    "plus-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "M12 8v8"}),
    ],
    "pocket-knife": [
        (_Path, {"d": "M3 2v1c0 1 2 1 2 2S3 6 3 7s2 1 2 2-2 1-2 2 2 1 2 2"}),
        (_Path, {"d": "M18 6h.01"}),
        (_Path, {"d": "M6 18h.01"}),
        (_Path, {"d": "M20.83 8.83a4 4 0 0 0-5.66-5.66l-12 12a4 4 0 1 0 5.66 5.66Z"}),
        (_Path, {"d": "M18 11.66V22a4 4 0 0 0 4-4V6"}),
    ],
    "podcast": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M18 11a6 6 0 0 0-3-5.197"}),
        (_Path, {"d": "M2 11a10 10 0 0 1 5-8.662"}),
        (_Path, {"d": "M22 11a10 10 0 0 0-5-8.662"}),
        (_Path, {"d": "M6 11a6 6 0 0 1 3-5.197"}),
        (_Path, {"d": "M9 21h6"}),
        (_Rect, {"x": 10, "y": 9, "width": 4, "height": 8, "rx": 2}),
    ],
    "podium": [
        (_Path, {"d": "M12 6V2h-1"}),
        (_Path, {"d": "M9 15a1 1 0 0 0-1-1H4a1 1 0 0 0-1 1v5a1 1 0 0 0 1 1h16a1 1 0 0 0 1-1v-3a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1"}),
        (_Path, {"d": "M9 21V11a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v10"}),
    ],
    "pointer": [
        (_Path, {"d": "M22 14a8 8 0 0 1-8 8"}),
        (_Path, {"d": "M18 11v-1a2 2 0 0 0-2-2 2 2 0 0 0-2 2"}),
        (_Path, {"d": "M14 10V9a2 2 0 0 0-2-2 2 2 0 0 0-2 2v1"}),
        (_Path, {"d": "M10 9.5V4a2 2 0 0 0-2-2 2 2 0 0 0-2 2v10"}),
        (_Path, {"d": "M18 11a2 2 0 1 1 4 0v3a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"}),
    ],
    "pointer-off": [
        (_Path, {"d": "M10 4.5V4a2 2 0 0 0-2.41-1.957"}),
        (_Path, {"d": "M13.9 8.4a2 2 0 0 0-1.26-1.295"}),
        (_Path, {"d": "M21.7 16.2A8 8 0 0 0 22 14v-3a2 2 0 1 0-4 0v-1a2 2 0 0 0-3.63-1.158"}),
        (_Path, {"d": "m7 15-1.8-1.8a2 2 0 0 0-2.79 2.86L6 19.7a7.74 7.74 0 0 0 6 2.3h2a8 8 0 0 0 5.657-2.343"}),
        (_Path, {"d": "M6 6v8"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "popcorn": [
        (_Path, {"d": "M18 8a2 2 0 0 0 0-4 2 2 0 0 0-4 0 2 2 0 0 0-4 0 2 2 0 0 0-4 0 2 2 0 0 0 0 4"}),
        (_Path, {"d": "M10 22 9 8"}),
        (_Path, {"d": "m14 22 1-14"}),
        (_Path, {"d": "M20 8c.5 0 .9.4.8 1l-2.6 12c-.1.5-.7 1-1.2 1H7c-.6 0-1.1-.4-1.2-1L3.2 9c-.1-.6.3-1 .8-1Z"}),
    ],
    "popsicle": [
        (_Path, {"d": "M18.6 14.4c.8-.8.8-2 0-2.8l-8.1-8.1a4.95 4.95 0 1 0-7.1 7.1l8.1 8.1c.9.7 2.1.7 2.9-.1Z"}),
        (_Path, {"d": "m22 22-5.5-5.5"}),
    ],
    "pound-sterling": [
        (_Path, {"d": "M17 18a2 2 0 0 1-2 2H5a3 3 0 0 0 3-3V8a4 4 0 0 1 8 0"}),
        (_Path, {"d": "M6 12h7"}),
    ],
    "power": [
        (_Path, {"d": "M12 2v10"}),
        (_Path, {"d": "M18.4 6.6a9 9 0 1 1-12.77.04"}),
    ],
    "power-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M7.998 9.003a5 5 0 1 0 8-.005"}),
    ],
    "power-off": [
        (_Path, {"d": "M18.36 6.64A9 9 0 0 1 20.77 15"}),
        (_Path, {"d": "M6.16 6.16a9 9 0 1 0 12.68 12.68"}),
        (_Path, {"d": "M12 2v4"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "power-square": [
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M7.998 9.003a5 5 0 1 0 8-.005"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "presentation": [
        (_Path, {"d": "M2 3h20"}),
        (_Path, {"d": "M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"}),
        (_Path, {"d": "m7 21 5-5 5 5"}),
    ],
    "presentation-chart-bar": [
        (_Path, {"d": "M3.75 3v11.25A2.25 2.25 0 0 0 6 16.5h2.25M3.75 3h-1.5m1.5 0h16.5m0 0h1.5m-1.5 0v11.25A2.25 2.25 0 0 1 18 16.5h-2.25m-7.5 0h7.5m-7.5 0-1 3m8.5-3 1 3m0 0 .5 1.5m-.5-1.5h-9.5m0 0-.5 1.5M9 11.25v1.5M12 9v3.75m3-6v6"}),
    ],
    "presentation-chart-line": [
        (_Path, {"d": "M3.75 3v11.25A2.25 2.25 0 0 0 6 16.5h2.25M3.75 3h-1.5m1.5 0h16.5m0 0h1.5m-1.5 0v11.25A2.25 2.25 0 0 1 18 16.5h-2.25m-7.5 0h7.5m-7.5 0-1 3m8.5-3 1 3m0 0 .5 1.5m-.5-1.5h-9.5m0 0-.5 1.5m.75-9 3-3 2.148 2.148A12.061 12.061 0 0 1 16.5 7.605"}),
    ],
    "printer": [
        (_Path, {"d": "M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"}),
        (_Rect, {"x": 6, "y": 14, "width": 12, "height": 8, "rx": 1}),
    ],
    "printer-3-d": [
        (_Path, {"d": "M10 11v1"}),
        (_Path, {"d": "M12 8h8"}),
        (_Path, {"d": "M15 20v-3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M4 20h16"}),
        (_Path, {"d": "M4 22V4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v18"}),
        (_Path, {"d": "M4 8h4"}),
        (_Path, {"d": "M8.635 10.093A2 2 0 0 1 8 8.631V7a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v2a1 1 0 0 1-.293.707l-1 1a1 1 0 0 1-1.414 0z"}),
    ],
    "printer-3d": [
        (_Path, {"d": "M10 11v1"}),
        (_Path, {"d": "M12 8h8"}),
        (_Path, {"d": "M15 20v-3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M4 20h16"}),
        (_Path, {"d": "M4 22V4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v18"}),
        (_Path, {"d": "M4 8h4"}),
        (_Path, {"d": "M8.635 10.093A2 2 0 0 1 8 8.631V7a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v2a1 1 0 0 1-.293.707l-1 1a1 1 0 0 1-1.414 0z"}),
    ],
    "printer-check": [
        (_Path, {"d": "M13.5 22H7a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v.5"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
        (_Path, {"d": "M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"}),
    ],
    "printer-x": [
        (_Path, {"d": "M12.531 22H7a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h6.377"}),
        (_Path, {"d": "m16.5 16.5 5 5"}),
        (_Path, {"d": "m16.5 21.5 5-5"}),
        (_Path, {"d": "M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v1.5"}),
        (_Path, {"d": "M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"}),
    ],
    "projector": [
        (_Path, {"d": "M5 7 3 5"}),
        (_Path, {"d": "M9 6V3"}),
        (_Path, {"d": "m13 7 2-2"}),
        (_Circle, {"cx": 9, "cy": 13, "r": 3}),
        (_Path, {"d": "M11.83 12H20a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h2.17"}),
        (_Path, {"d": "M16 16h2"}),
    ],
    "proportions": [
        (_Rect, {"width": 20, "height": 16, "x": 2, "y": 4, "rx": 2}),
        (_Path, {"d": "M12 9v11"}),
        (_Path, {"d": "M2 9h13a2 2 0 0 1 2 2v9"}),
    ],
    "puzzle": [
        (_Path, {"d": "M15.39 4.39a1 1 0 0 0 1.68-.474 2.5 2.5 0 1 1 3.014 3.015 1 1 0 0 0-.474 1.68l1.683 1.682a2.414 2.414 0 0 1 0 3.414L19.61 15.39a1 1 0 0 1-1.68-.474 2.5 2.5 0 1 0-3.014 3.015 1 1 0 0 1 .474 1.68l-1.683 1.682a2.414 2.414 0 0 1-3.414 0L8.61 19.61a1 1 0 0 0-1.68.474 2.5 2.5 0 1 1-3.014-3.015 1 1 0 0 0 .474-1.68l-1.683-1.682a2.414 2.414 0 0 1 0-3.414L4.39 8.61a1 1 0 0 1 1.68.474 2.5 2.5 0 1 0 3.014-3.015 1 1 0 0 1-.474-1.68l1.683-1.682a2.414 2.414 0 0 1 3.414 0z"}),
    ],
    "puzzle-piece": [
        (_Path, {"d": "M14.25 6.087c0-.355.186-.676.401-.959.221-.29.349-.634.349-1.003 0-1.036-1.007-1.875-2.25-1.875s-2.25.84-2.25 1.875c0 .369.128.713.349 1.003.215.283.401.604.401.959v0a.64.64 0 0 1-.657.643 48.39 48.39 0 0 1-4.163-.3c.186 1.613.293 3.25.315 4.907a.656.656 0 0 1-.658.663v0c-.355 0-.676-.186-.959-.401a1.647 1.647 0 0 0-1.003-.349c-1.036 0-1.875 1.007-1.875 2.25s.84 2.25 1.875 2.25c.369 0 .713-.128 1.003-.349.283-.215.604-.401.959-.401v0c.31 0 .555.26.532.57a48.039 48.039 0 0 1-.642 5.056c1.518.19 3.058.309 4.616.354a.64.64 0 0 0 .657-.643v0c0-.355-.186-.676-.401-.959a1.647 1.647 0 0 1-.349-1.003c0-1.035 1.008-1.875 2.25-1.875 1.243 0 2.25.84 2.25 1.875 0 .369-.128.713-.349 1.003-.215.283-.4.604-.4.959v0c0 .333.277.599.61.58a48.1 48.1 0 0 0 5.427-.63 48.05 48.05 0 0 0 .582-4.717.532.532 0 0 0-.533-.57v0c-.355 0-.676.186-.959.401-.29.221-.634.349-1.003.349-1.035 0-1.875-1.007-1.875-2.25s.84-2.25 1.875-2.25c.37 0 .713.128 1.003.349.283.215.604.401.96.401v0a.656.656 0 0 0 .658-.663 48.422 48.422 0 0 0-.37-5.36c-1.886.342-3.81.574-5.766.689a.578.578 0 0 1-.61-.58v0Z"}),
    ],
    "pyramid": [
        (_Path, {"d": "M2.5 16.88a1 1 0 0 1-.32-1.43l9-13.02a1 1 0 0 1 1.64 0l9 13.01a1 1 0 0 1-.32 1.44l-8.51 4.86a2 2 0 0 1-1.98 0Z"}),
        (_Path, {"d": "M12 2v20"}),
    ],
    "qr-code": [
        (_Rect, {"width": 5, "height": 5, "x": 3, "y": 3, "rx": 1}),
        (_Rect, {"width": 5, "height": 5, "x": 16, "y": 3, "rx": 1}),
        (_Rect, {"width": 5, "height": 5, "x": 3, "y": 16, "rx": 1}),
        (_Path, {"d": "M21 16h-3a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M21 21v.01"}),
        (_Path, {"d": "M12 7v3a2 2 0 0 1-2 2H7"}),
        (_Path, {"d": "M3 12h.01"}),
        (_Path, {"d": "M12 3h.01"}),
        (_Path, {"d": "M12 16v.01"}),
        (_Path, {"d": "M16 12h1"}),
        (_Path, {"d": "M21 12v.01"}),
        (_Path, {"d": "M12 21v-1"}),
    ],
    "question-mark": [
        (_Path, {"d": "M12 15c0-2.48 5-2.99 5-6.5a5 4.5 0 0 0-10 0"}),
        (_Path, {"d": "M12 20h.01"}),
    ],
    "question-mark-circle": [
        (_Path, {"d": "M9.879 7.519c1.171-1.025 3.071-1.025 4.242 0 1.172 1.025 1.172 2.687 0 3.712-.203.179-.43.326-.67.442-.745.361-1.45.999-1.45 1.827v.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9 5.25h.008v.008H12v-.008Z"}),
    ],
    "queue-list": [
        (_Path, {"d": "M3.75 12h16.5m-16.5 3.75h16.5M3.75 19.5h16.5M5.625 4.5h12.75a1.875 1.875 0 0 1 0 3.75H5.625a1.875 1.875 0 0 1 0-3.75Z"}),
    ],
    "quote": [
        (_Path, {"d": "M16 3a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2 1 1 0 0 1 1 1v1a2 2 0 0 1-2 2 1 1 0 0 0-1 1v2a1 1 0 0 0 1 1 6 6 0 0 0 6-6V5a2 2 0 0 0-2-2z"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2 1 1 0 0 1 1 1v1a2 2 0 0 1-2 2 1 1 0 0 0-1 1v2a1 1 0 0 0 1 1 6 6 0 0 0 6-6V5a2 2 0 0 0-2-2z"}),
    ],
    "rabbit": [
        (_Path, {"d": "M13 16a3 3 0 0 1 2.24 5"}),
        (_Path, {"d": "M18 12h.01"}),
        (_Path, {"d": "M18 21h-8a4 4 0 0 1-4-4 7 7 0 0 1 7-7h.2L9.6 6.4a1 1 0 1 1 2.8-2.8L15.8 7h.2c3.3 0 6 2.7 6 6v1a2 2 0 0 1-2 2h-1a3 3 0 0 0-3 3"}),
        (_Path, {"d": "M20 8.54V4a2 2 0 1 0-4 0v3"}),
        (_Path, {"d": "M7.612 12.524a3 3 0 1 0-1.6 4.3"}),
    ],
    "radar": [
        (_Path, {"d": "M19.07 4.93A10 10 0 0 0 6.99 3.34"}),
        (_Path, {"d": "M4 6h.01"}),
        (_Path, {"d": "M2.29 9.62a10 10 0 1 0 19.02-1.27"}),
        (_Path, {"d": "M16.24 7.76a6 6 0 1 0-8.01 8.91"}),
        (_Path, {"d": "M12 18h.01"}),
        (_Path, {"d": "M17.99 11.66a6 6 0 0 1-2.22 5.01"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
        (_Path, {"d": "m13.41 10.59 5.66-5.66"}),
    ],
    "radiation": [
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M14 15.464a4 4 0 0 1-4 0l-2.472 4.282a1 1 0 0 0 .465 1.416 10 10 0 0 0 8.014 0 1 1 0 0 0 .465-1.416z"}),
        (_Path, {"d": "M16 12a4 4 0 0 0-2-3.464l2.472-4.282a1 1 0 0 1 1.46-.305 10 10 0 0 1 4.006 6.94A1 1 0 0 1 21 12z"}),
        (_Path, {"d": "M8 12a4 4 0 0 1 2-3.464L7.528 4.254a1 1 0 0 0-1.46-.305 10 10 0 0 0-4.006 6.94A1 1 0 0 0 3 12z"}),
    ],
    "radical": [
        (_Path, {"d": "M3 12h3.28a1 1 0 0 1 .948.684l2.298 7.934a.5.5 0 0 0 .96-.044L13.82 4.771A1 1 0 0 1 14.792 4H21"}),
    ],
    "radio": [
        (_Path, {"d": "M16.247 7.761a6 6 0 0 1 0 8.478"}),
        (_Path, {"d": "M19.075 4.933a10 10 0 0 1 0 14.134"}),
        (_Path, {"d": "M4.925 19.067a10 10 0 0 1 0-14.134"}),
        (_Path, {"d": "M7.753 16.239a6 6 0 0 1 0-8.478"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "radio-off": [
        (_Path, {"d": "M13.414 13.414a2 2 0 1 1-2.828-2.828"}),
        (_Path, {"d": "M16.247 7.761a6 6 0 0 1 1.744 4.572"}),
        (_Path, {"d": "M19.075 4.933a10 10 0 0 1 2.234 10.72"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M4.925 19.067a10 10 0 0 1 0-14.134"}),
        (_Path, {"d": "M7.753 16.239a6 6 0 0 1 0-8.478"}),
    ],
    "radio-receiver": [
        (_Path, {"d": "M5 16v2"}),
        (_Path, {"d": "M19 16v2"}),
        (_Rect, {"width": 20, "height": 8, "x": 2, "y": 8, "rx": 2}),
        (_Path, {"d": "M18 12h.01"}),
    ],
    "radio-tower": [
        (_Path, {"d": "M4.9 16.1C1 12.2 1 5.8 4.9 1.9"}),
        (_Path, {"d": "M7.8 4.7a6.14 6.14 0 0 0-.8 7.5"}),
        (_Circle, {"cx": 12, "cy": 9, "r": 2}),
        (_Path, {"d": "M16.2 4.8c2 2 2.26 5.11.8 7.47"}),
        (_Path, {"d": "M19.1 1.9a9.96 9.96 0 0 1 0 14.1"}),
        (_Path, {"d": "M9.5 18h5"}),
        (_Path, {"d": "m8 22 4-11 4 11"}),
    ],
    "radius": [
        (_Path, {"d": "M20.34 17.52a10 10 0 1 0-2.82 2.82"}),
        (_Circle, {"cx": 19, "cy": 19, "r": 2}),
        (_Path, {"d": "m13.41 13.41 4.18 4.18"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "rainbow": [
        (_Path, {"d": "M22 17a10 10 0 0 0-20 0"}),
        (_Path, {"d": "M6 17a6 6 0 0 1 12 0"}),
        (_Path, {"d": "M10 17a2 2 0 0 1 4 0"}),
    ],
    "rat": [
        (_Path, {"d": "M13 22H4a2 2 0 0 1 0-4h12"}),
        (_Path, {"d": "M13.236 18a3 3 0 0 0-2.2-5"}),
        (_Path, {"d": "M16 9h.01"}),
        (_Path, {"d": "M16.82 3.94a3 3 0 1 1 3.237 4.868l1.815 2.587a1.5 1.5 0 0 1-1.5 2.1l-2.872-.453a3 3 0 0 0-3.5 3"}),
        (_Path, {"d": "M17 4.988a3 3 0 1 0-5.2 2.052A7 7 0 0 0 4 14.015 4 4 0 0 0 8 18"}),
    ],
    "ratio": [
        (_Rect, {"width": 12, "height": 20, "x": 6, "y": 2, "rx": 2}),
        (_Rect, {"width": 20, "height": 12, "x": 2, "y": 6, "rx": 2}),
    ],
    "receipt": [
        (_Path, {"d": "M12 17V7"}),
        (_Path, {"d": "M16 8h-6a2 2 0 0 0 0 4h4a2 2 0 0 1 0 4H8"}),
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
    ],
    "receipt-cent": [
        (_Path, {"d": "M12 7v10"}),
        (_Path, {"d": "M14.828 14.829a4 4 0 0 1-5.656 0 4 4 0 0 1 0-5.657 4 4 0 0 1 5.656 0"}),
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
    ],
    "receipt-euro": [
        (_Path, {"d": "M15.828 14.829a4 4 0 0 1-5.656 0 4 4 0 0 1 0-5.657 4 4 0 0 1 5.656 0"}),
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M8 12h5"}),
    ],
    "receipt-indian-rupee": [
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M8 11h8"}),
        (_Path, {"d": "M8 7h8"}),
        (_Path, {"d": "M9 7a4 4 0 0 1 0 8H8l3 2"}),
    ],
    "receipt-japanese-yen": [
        (_Path, {"d": "m12 10 3-3"}),
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M9 11h6"}),
        (_Path, {"d": "M9 15h6"}),
        (_Path, {"d": "m9 7 3 3v7"}),
    ],
    "receipt-percent": [
        (_Path, {"d": "m9 14.25 6-6m4.5-3.493V21.75l-3.75-1.5-3.75 1.5-3.75-1.5-3.75 1.5V4.757c0-1.108.806-2.057 1.907-2.185a48.507 48.507 0 0 1 11.186 0c1.1.128 1.907 1.077 1.907 2.185ZM9.75 9h.008v.008H9.75V9Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm4.125 4.5h.008v.008h-.008V13.5Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"}),
    ],
    "receipt-pound-sterling": [
        (_Path, {"d": "M10 17V9.5a1 1 0 0 1 5 0"}),
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M8 13h5"}),
        (_Path, {"d": "M8 17h7"}),
    ],
    "receipt-refund": [
        (_Path, {"d": "M8.25 9.75h4.875a2.625 2.625 0 0 1 0 5.25H12M8.25 9.75 10.5 7.5M8.25 9.75 10.5 12m9-7.243V21.75l-3.75-1.5-3.75 1.5-3.75-1.5-3.75 1.5V4.757c0-1.108.806-2.057 1.907-2.185a48.507 48.507 0 0 1 11.186 0c1.1.128 1.907 1.077 1.907 2.185Z"}),
    ],
    "receipt-russian-ruble": [
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M8 11h5a2 2 0 0 0 0-4h-3v10"}),
        (_Path, {"d": "M8 15h5"}),
    ],
    "receipt-swiss-franc": [
        (_Path, {"d": "M10 11h4"}),
        (_Path, {"d": "M10 17V7h5"}),
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M8 15h5"}),
    ],
    "receipt-text": [
        (_Path, {"d": "M13 16H8"}),
        (_Path, {"d": "M14 8H8"}),
        (_Path, {"d": "M16 12H8"}),
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
    ],
    "receipt-turkish-lira": [
        (_Path, {"d": "M10 7v10a5 5 0 0 0 5-5"}),
        (_Path, {"d": "m14 8-6 3"}),
        (_Path, {"d": "M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"}),
    ],
    "rectangle-circle": [
        (_Path, {"d": "M14 4v16H3a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1z"}),
        (_Circle, {"cx": 14, "cy": 12, "r": 8}),
    ],
    "rectangle-ellipsis": [
        (_Rect, {"width": 20, "height": 12, "x": 2, "y": 6, "rx": 2}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M17 12h.01"}),
        (_Path, {"d": "M7 12h.01"}),
    ],
    "rectangle-goggles": [
        (_Path, {"d": "M20 6a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-4a2 2 0 0 1-1.6-.8l-1.6-2.13a1 1 0 0 0-1.6 0L9.6 17.2A2 2 0 0 1 8 18H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"}),
    ],
    "rectangle-group": [
        (_Path, {"d": "M2.25 7.125C2.25 6.504 2.754 6 3.375 6h6c.621 0 1.125.504 1.125 1.125v3.75c0 .621-.504 1.125-1.125 1.125h-6a1.125 1.125 0 0 1-1.125-1.125v-3.75ZM14.25 8.625c0-.621.504-1.125 1.125-1.125h5.25c.621 0 1.125.504 1.125 1.125v8.25c0 .621-.504 1.125-1.125 1.125h-5.25a1.125 1.125 0 0 1-1.125-1.125v-8.25ZM3.75 16.125c0-.621.504-1.125 1.125-1.125h5.25c.621 0 1.125.504 1.125 1.125v2.25c0 .621-.504 1.125-1.125 1.125h-5.25a1.125 1.125 0 0 1-1.125-1.125v-2.25Z"}),
    ],
    "rectangle-horizontal": [
        (_Rect, {"x": 2, "y": 5, "width": 20, "height": 14, "rx": 2}),
    ],
    "rectangle-horizontal-play": [
        (_Path, {"d": "M15.033 11.44a.65.65 0 0 1 0 1.12l-4.065 2.352a.65.65 0 0 1-.968-.56V9.648a.65.65 0 0 1 .967-.56z"}),
        (_Rect, {"x": 2, "y": 5, "width": 20, "height": 14, "rx": 2}),
    ],
    "rectangle-horizontal-plus": [
        (_Path, {"d": "M12 9v6"}),
        (_Path, {"d": "M9 12h6"}),
        (_Rect, {"x": 2, "y": 5, "width": 20, "height": 14, "rx": 2}),
    ],
    "rectangle-landscape-play": [
        (_Path, {"d": "M15.033 11.44a.65.65 0 0 1 0 1.12l-4.065 2.352a.65.65 0 0 1-.968-.56V9.648a.65.65 0 0 1 .967-.56z"}),
        (_Rect, {"x": 2, "y": 5, "width": 20, "height": 14, "rx": 2}),
    ],
    "rectangle-stack": [
        (_Path, {"d": "M6 6.878V6a2.25 2.25 0 0 1 2.25-2.25h7.5A2.25 2.25 0 0 1 18 6v.878m-12 0c.235-.083.487-.128.75-.128h10.5c.263 0 .515.045.75.128m-12 0A2.25 2.25 0 0 0 4.5 9v.878m13.5-3A2.25 2.25 0 0 1 19.5 9v.878m0 0a2.246 2.246 0 0 0-.75-.128H5.25c-.263 0-.515.045-.75.128m15 0A2.25 2.25 0 0 1 21 12v6a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 18v-6c0-.98.626-1.813 1.5-2.122"}),
    ],
    "rectangle-vertical": [
        (_Rect, {"width": 14, "height": 20, "x": 5, "y": 2, "rx": 2}),
    ],
    "rectangle-vertical-arrow-down": [
        (_Rect, {"width": 14, "height": 20, "x": 5, "y": 2, "rx": 2, "ry": 2}),
        (_Path, {"d": "M12 15V9"}),
        (_Path, {"d": "m15 12-3 3-3-3"}),
    ],
    "recycle": [
        (_Path, {"d": "M7 19H4.815a1.83 1.83 0 0 1-1.57-.881 1.79 1.79 0 0 1-.004-1.784L7.196 9.5"}),
        (_Path, {"d": "M11 19h8.203a1.83 1.83 0 0 0 1.556-.89 1.78 1.78 0 0 0 0-1.775l-1.226-2.12"}),
        (_Path, {"d": "m14 16-3 3 3 3"}),
        (_Path, {"d": "M8.293 13.596 7.196 9.5 3.1 10.598"}),
        (_Path, {"d": "m9.344 5.811 1.093-1.892A1.83 1.83 0 0 1 11.985 3a1.78 1.78 0 0 1 1.546.888l3.943 6.843"}),
        (_Path, {"d": "m13.378 9.633 4.096 1.098 1.097-4.096"}),
    ],
    "redo": [
        (_Path, {"d": "M21 7v6h-6"}),
        (_Path, {"d": "M3 17a9 9 0 0 1 9-9 9 9 0 0 1 6 2.3l3 2.7"}),
    ],
    "redo-2": [
        (_Path, {"d": "m15 14 5-5-5-5"}),
        (_Path, {"d": "M20 9H9.5A5.5 5.5 0 0 0 4 14.5 5.5 5.5 0 0 0 9.5 20H13"}),
    ],
    "redo-dot": [
        (_Circle, {"cx": 12, "cy": 17, "r": 1}),
        (_Path, {"d": "M21 7v6h-6"}),
        (_Path, {"d": "M3 17a9 9 0 0 1 9-9 9 9 0 0 1 6 2.3l3 2.7"}),
    ],
    "refresh-ccw": [
        (_Path, {"d": "M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"}),
        (_Path, {"d": "M3 3v5h5"}),
        (_Path, {"d": "M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"}),
        (_Path, {"d": "M16 16h5v5"}),
    ],
    "refresh-ccw-dot": [
        (_Path, {"d": "M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"}),
        (_Path, {"d": "M3 3v5h5"}),
        (_Path, {"d": "M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"}),
        (_Path, {"d": "M16 16h5v5"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
    ],
    "refresh-cw": [
        (_Path, {"d": "M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"}),
        (_Path, {"d": "M21 3v5h-5"}),
        (_Path, {"d": "M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"}),
        (_Path, {"d": "M8 16H3v5"}),
    ],
    "refresh-cw-off": [
        (_Path, {"d": "m21 8-2.26-2.26A9.75 9.75 0 0 0 12 3c-1 0-1.97.16-2.87.47"}),
        (_Path, {"d": "M8 16H3v5"}),
        (_Path, {"d": "M3 12c0-2.49 1-4.74 2.64-6.36"}),
        (_Path, {"d": "m3 16 2.26 2.26A9.75 9.75 0 0 0 12 21c2.49 0 4.74-1 6.36-2.64"}),
        (_Path, {"d": "M21 12c0 1-.16 1.97-.47 2.87"}),
        (_Path, {"d": "M21 3v5h-5"}),
        (_Path, {"d": "M22 22 2 2"}),
    ],
    "refrigerator": [
        (_Path, {"d": "M5 6a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2z"}),
        (_Path, {"d": "M5 10h14"}),
        (_Path, {"d": "M15 7v6"}),
    ],
    "regex": [
        (_Path, {"d": "M17 3v10"}),
        (_Path, {"d": "m12.67 5.5 8.66 5"}),
        (_Path, {"d": "m12.67 10.5 8.66-5"}),
        (_Path, {"d": "M9 17a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v2a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2z"}),
    ],
    "remove-formatting": [
        (_Path, {"d": "M4 7V4h16v3"}),
        (_Path, {"d": "M5 20h6"}),
        (_Path, {"d": "M13 4 8 20"}),
        (_Path, {"d": "m15 15 5 5"}),
        (_Path, {"d": "m20 15-5 5"}),
    ],
    "repeat": [
        (_Path, {"d": "m17 2 4 4-4 4"}),
        (_Path, {"d": "M3 11v-1a4 4 0 0 1 4-4h14"}),
        (_Path, {"d": "m7 22-4-4 4-4"}),
        (_Path, {"d": "M21 13v1a4 4 0 0 1-4 4H3"}),
    ],
    "repeat-1": [
        (_Path, {"d": "m17 2 4 4-4 4"}),
        (_Path, {"d": "M3 11v-1a4 4 0 0 1 4-4h14"}),
        (_Path, {"d": "m7 22-4-4 4-4"}),
        (_Path, {"d": "M21 13v1a4 4 0 0 1-4 4H3"}),
        (_Path, {"d": "M11 10h1v4"}),
    ],
    "repeat-2": [
        (_Path, {"d": "m2 9 3-3 3 3"}),
        (_Path, {"d": "M13 18H7a2 2 0 0 1-2-2V6"}),
        (_Path, {"d": "m22 15-3 3-3-3"}),
        (_Path, {"d": "M11 6h6a2 2 0 0 1 2 2v10"}),
    ],
    "repeat-off": [
        (_Path, {"d": "M11.656 6H21l-4-4"}),
        (_Path, {"d": "M17.898 17.898A4 4 0 0 1 17 18H3l4-4"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21 13v1a4 4 0 0 1-.171 1.159"}),
        (_Path, {"d": "m21 6-4 4"}),
        (_Path, {"d": "M3 11v-1a4 4 0 0 1 3.102-3.898"}),
        (_Path, {"d": "m7 22-4-4"}),
    ],
    "replace": [
        (_Path, {"d": "M14 4a1 1 0 0 1 1-1"}),
        (_Path, {"d": "M15 10a1 1 0 0 1-1-1"}),
        (_Path, {"d": "M21 4a1 1 0 0 0-1-1"}),
        (_Path, {"d": "M21 9a1 1 0 0 1-1 1"}),
        (_Path, {"d": "m3 7 3 3 3-3"}),
        (_Path, {"d": "M6 10V5a2 2 0 0 1 2-2h2"}),
        (_Rect, {"x": 3, "y": 14, "width": 7, "height": 7, "rx": 1}),
    ],
    "replace-all": [
        (_Path, {"d": "M14 14a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1"}),
        (_Path, {"d": "M14 4a1 1 0 0 1 1-1"}),
        (_Path, {"d": "M15 10a1 1 0 0 1-1-1"}),
        (_Path, {"d": "M19 14a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1"}),
        (_Path, {"d": "M21 4a1 1 0 0 0-1-1"}),
        (_Path, {"d": "M21 9a1 1 0 0 1-1 1"}),
        (_Path, {"d": "m3 7 3 3 3-3"}),
        (_Path, {"d": "M6 10V5a2 2 0 0 1 2-2h2"}),
        (_Rect, {"x": 3, "y": 14, "width": 7, "height": 7, "rx": 1}),
    ],
    "reply": [
        (_Path, {"d": "M20 18v-2a4 4 0 0 0-4-4H4"}),
        (_Path, {"d": "m9 17-5-5 5-5"}),
    ],
    "reply-all": [
        (_Path, {"d": "m12 17-5-5 5-5"}),
        (_Path, {"d": "M22 18v-2a4 4 0 0 0-4-4H7"}),
        (_Path, {"d": "m7 17-5-5 5-5"}),
    ],
    "rewind": [
        (_Path, {"d": "M12 6a2 2 0 0 0-3.414-1.414l-6 6a2 2 0 0 0 0 2.828l6 6A2 2 0 0 0 12 18z"}),
        (_Path, {"d": "M22 6a2 2 0 0 0-3.414-1.414l-6 6a2 2 0 0 0 0 2.828l6 6A2 2 0 0 0 22 18z"}),
    ],
    "ribbon": [
        (_Path, {"d": "M12 11.22C11 9.997 10 9 10 8a2 2 0 0 1 4 0c0 1-.998 2.002-2.01 3.22"}),
        (_Path, {"d": "m12 18 2.57-3.5"}),
        (_Path, {"d": "M6.243 9.016a7 7 0 0 1 11.507-.009"}),
        (_Path, {"d": "M9.35 14.53 12 11.22"}),
        (_Path, {"d": "M9.35 14.53C7.728 12.246 6 10.221 6 7a6 5 0 0 1 12 0c-.005 3.22-1.778 5.235-3.43 7.5l3.557 4.527a1 1 0 0 1-.203 1.43l-1.894 1.36a1 1 0 0 1-1.384-.215L12 18l-2.679 3.593a1 1 0 0 1-1.39.213l-1.865-1.353a1 1 0 0 1-.203-1.422z"}),
    ],
    "road": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M12 5V3"}),
        (_Path, {"d": "M12 9v3"}),
        (_Path, {"d": "M2.077 18.449A2 2 0 0 0 4 21h16a2 2 0 0 0 1.924-2.55l-4-14A2 2 0 0 0 16 3H8a2 2 0 0 0-1.924 1.45z"}),
    ],
    "robot-arm": [
        (_Path, {"d": "M12 21 7.5 8.322"}),
        (_Path, {"d": "m14 7 1.75-3.767a.5.5 0 0 1 .662-.172L20 5.005"}),
        (_Path, {"d": "m20 8.998-3.588 1.944a.5.5 0 0 1-.662-.172L14 7H8"}),
        (_Path, {"d": "M3.486 21h10"}),
        (_Path, {"d": "M5 21V8.732"}),
        (_Circle, {"cx": 6, "cy": 7, "r": 2}),
    ],
    "robot-vacuum": [
        (_Path, {"d": "M11 17h2"}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M17 12a5 5 0 0 0-10 0"}),
        (_Path, {"d": "M19 2v2.8"}),
        (_Path, {"d": "M2 5h2.8"}),
        (_Path, {"d": "M22 5h-2.8"}),
        (_Path, {"d": "M5 2v2.8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "rocket": [
        (_Path, {"d": "M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"}),
        (_Path, {"d": "M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09"}),
        (_Path, {"d": "M9 12a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.4 22.4 0 0 1-4 2z"}),
        (_Path, {"d": "M9 12H4s.55-3.03 2-4c1.62-1.08 5 .05 5 .05"}),
    ],
    "rocket-launch": [
        (_Path, {"d": "M15.59 14.37a6 6 0 0 1-5.84 7.38v-4.8m5.84-2.58a14.98 14.98 0 0 0 6.16-12.12A14.98 14.98 0 0 0 9.631 8.41m5.96 5.96a14.926 14.926 0 0 1-5.841 2.58m-.119-8.54a6 6 0 0 0-7.381 5.84h4.8m2.581-5.84a14.927 14.927 0 0 0-2.58 5.84m2.699 2.7c-.103.021-.207.041-.311.06a15.09 15.09 0 0 1-2.448-2.448 14.9 14.9 0 0 1 .06-.312m-2.24 2.39a4.493 4.493 0 0 0-1.757 4.306 4.493 4.493 0 0 0 4.306-1.758M16.5 9a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0Z"}),
    ],
    "rocking-chair": [
        (_Path, {"d": "m15 13 3.708 7.416"}),
        (_Path, {"d": "M3 19a15 15 0 0 0 18 0"}),
        (_Path, {"d": "m3 2 3.21 9.633A2 2 0 0 0 8.109 13H18"}),
        (_Path, {"d": "m9 13-3.708 7.416"}),
    ],
    "roller-coaster": [
        (_Path, {"d": "M6 19V5"}),
        (_Path, {"d": "M10 19V6.8"}),
        (_Path, {"d": "M14 19v-7.8"}),
        (_Path, {"d": "M18 5v4"}),
        (_Path, {"d": "M18 19v-6"}),
        (_Path, {"d": "M22 19V9"}),
        (_Path, {"d": "M2 19V9a4 4 0 0 1 4-4c2 0 4 1.33 6 4s4 4 6 4a4 4 0 1 0-3-6.65"}),
    ],
    "rose": [
        (_Path, {"d": "M17 10h-1a4 4 0 1 1 4-4v.534"}),
        (_Path, {"d": "M17 6h1a4 4 0 0 1 1.42 7.74l-2.29.87a6 6 0 0 1-5.339-10.68l2.069-1.31"}),
        (_Path, {"d": "M4.5 17c2.8-.5 4.4 0 5.5.8s1.8 2.2 2.3 3.7c-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2"}),
        (_Path, {"d": "M9.77 12C4 15 2 22 2 22"}),
        (_Circle, {"cx": 17, "cy": 8, "r": 2}),
    ],
    "rotate-3-d": [
        (_Path, {"d": "m15.194 13.707 3.814 1.86-1.86 3.814"}),
        (_Path, {"d": "M16.472 7.528A5 10 0 1 0 13 21.798"}),
        (_Path, {"d": "M21.798 11A10 5 0 1 0 19 15.57"}),
    ],
    "rotate-3d": [
        (_Path, {"d": "m15.194 13.707 3.814 1.86-1.86 3.814"}),
        (_Path, {"d": "M16.472 7.528A5 10 0 1 0 13 21.798"}),
        (_Path, {"d": "M21.798 11A10 5 0 1 0 19 15.57"}),
    ],
    "rotate-ccw": [
        (_Path, {"d": "M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"}),
        (_Path, {"d": "M3 3v5h5"}),
    ],
    "rotate-ccw-clock": [
        (_Path, {"d": "M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"}),
        (_Path, {"d": "M3 3v5h5"}),
        (_Path, {"d": "M12 7v5l4 2"}),
    ],
    "rotate-ccw-key": [
        (_Path, {"d": "M12 7v6"}),
        (_Path, {"d": "M12 9h2"}),
        (_Path, {"d": "M3 12a9 9 0 1 0 9-9 9.74 9.74 0 0 0-6.74 2.74L3 8"}),
        (_Path, {"d": "M3 3v5h5"}),
        (_Circle, {"cx": 12, "cy": 15, "r": 2}),
    ],
    "rotate-ccw-square": [
        (_Path, {"d": "M20 9V7a2 2 0 0 0-2-2h-6"}),
        (_Path, {"d": "m15 2-3 3 3 3"}),
        (_Path, {"d": "M20 13v5a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2h2"}),
    ],
    "rotate-cw": [
        (_Path, {"d": "M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"}),
        (_Path, {"d": "M21 3v5h-5"}),
    ],
    "rotate-cw-clock": [
        (_Path, {"d": "M12 7v5l4 2"}),
        (_Path, {"d": "M16 8h5V3"}),
        (_Path, {"d": "m21 8-2.3-2.3A9.7 9.7 0 0 0 12 3a9 9 0 1 0 9 9"}),
    ],
    "rotate-cw-fading-clock": [
        (_Path, {"d": "M12 3a9.75 9.75 0 0 1 6.74 2.74"}),
        (_Path, {"d": "M18.74 5.74 21 8"}),
        (_Path, {"d": "M21 8V3"}),
        (_Path, {"d": "M7.5 19.794c-6-3.464-6-12.124 0-15.588"}),
        (_Path, {"d": "M7.5 4.206A9 9 0 0 1 12 3"}),
        (_Path, {"d": "M12 7v5l4 2"}),
        (_Path, {"d": "M14 20.775A9 9 0 0 1 12 21"}),
        (_Path, {"d": "M19 17.656a9 9 0 0 1-1.5 1.456"}),
        (_Path, {"d": "M21 12a9 9 0 0 1-.228 2"}),
        (_Path, {"d": "M21 8h-5"}),
    ],
    "rotate-cw-square": [
        (_Path, {"d": "M12 5H6a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "m9 8 3-3-3-3"}),
        (_Path, {"d": "M4 14v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"}),
    ],
    "route": [
        (_Path, {"d": "M9 5h8.5a1 1 0 0 1 0 7h-11a1 1 0 0 0 0 7H15"}),
        (_Circle, {"cx": 18, "cy": 19, "r": 3}),
        (_Circle, {"cx": 6, "cy": 5, "r": 3}),
    ],
    "route-arrow-right": [
        (_Path, {"d": "m18 22 3-3-3-3"}),
        (_Path, {"d": "M9 5h8.5a1 1 0 0 1 0 7h-11a1 1 0 0 0 0 7H21"}),
        (_Circle, {"cx": 6, "cy": 5, "r": 3}),
    ],
    "route-off": [
        (_Circle, {"cx": 6, "cy": 19, "r": 3}),
        (_Path, {"d": "M9 19h8.5c.4 0 .9-.1 1.3-.2"}),
        (_Path, {"d": "M5.2 5.2A3.5 3.53 0 0 0 6.5 12H12"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21 15.3a3.5 3.5 0 0 0-3.3-3.3"}),
        (_Path, {"d": "M15 5h-4.3"}),
        (_Circle, {"cx": 18, "cy": 5, "r": 3}),
    ],
    "router": [
        (_Rect, {"width": 20, "height": 8, "x": 2, "y": 14, "rx": 2}),
        (_Path, {"d": "M6.01 18H6"}),
        (_Path, {"d": "M10.01 18H10"}),
        (_Path, {"d": "M15 10v4"}),
        (_Path, {"d": "M17.84 7.17a4 4 0 0 0-5.66 0"}),
        (_Path, {"d": "M20.66 4.34a8 8 0 0 0-11.31 0"}),
    ],
    "rows": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 12h18"}),
    ],
    "rows-2": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 12h18"}),
    ],
    "rows-2-plus-bottom": [
        (_Path, {"d": "M12 22v-6"}),
        (_Path, {"d": "M18.464 21H19a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h.535"}),
        (_Path, {"d": "M21 12H3"}),
        (_Path, {"d": "M9 19h6"}),
    ],
    "rows-2-plus-top": [
        (_Path, {"d": "M12 2v6"}),
        (_Path, {"d": "M18.464 3H19a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h.535"}),
        (_Path, {"d": "M21 12H3"}),
        (_Path, {"d": "M9 5h6"}),
    ],
    "rows-3": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M21 9H3"}),
        (_Path, {"d": "M21 15H3"}),
    ],
    "rows-4": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M21 7.5H3"}),
        (_Path, {"d": "M21 12H3"}),
        (_Path, {"d": "M21 16.5H3"}),
    ],
    "rss": [
        (_Path, {"d": "M4 11a9 9 0 0 1 9 9"}),
        (_Path, {"d": "M4 4a16 16 0 0 1 16 16"}),
        (_Circle, {"cx": 5, "cy": 19, "r": 1}),
    ],
    "rugby-ball": [
        (_Path, {"d": "M15.34 2.138A15 15 0 0 0 2.138 15.34c-.357 2.94.004 4.919.805 5.717.798.8 2.778 1.162 5.718.805A15 15 0 0 0 21.862 8.661c.357-2.94-.004-4.92-.805-5.718-.798-.8-2.778-1.162-5.717-.805"}),
        (_Path, {"d": "m10 10 4 4"}),
        (_Path, {"d": "m13 7 4 4"}),
        (_Path, {"d": "M17 7 7 17"}),
        (_Path, {"d": "m7 13 4 4"}),
    ],
    "ruler": [
        (_Path, {"d": "M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z"}),
        (_Path, {"d": "m14.5 12.5 2-2"}),
        (_Path, {"d": "m11.5 9.5 2-2"}),
        (_Path, {"d": "m8.5 6.5 2-2"}),
        (_Path, {"d": "m17.5 15.5 2-2"}),
    ],
    "ruler-dimension-line": [
        (_Path, {"d": "M10 15v-3"}),
        (_Path, {"d": "M14 15v-3"}),
        (_Path, {"d": "M18 15v-3"}),
        (_Path, {"d": "M2 8V4"}),
        (_Path, {"d": "M22 6H2"}),
        (_Path, {"d": "M22 8V4"}),
        (_Path, {"d": "M6 15v-3"}),
        (_Rect, {"x": 2, "y": 12, "width": 20, "height": 8, "rx": 2}),
    ],
    "russian-ruble": [
        (_Path, {"d": "M4 16h6"}),
        (_Path, {"d": "M7 20V5a1 1 0 0 1 1-1h6a4 4 0 0 1 0 8H4"}),
    ],
    "sailboat": [
        (_Path, {"d": "M10 2v15"}),
        (_Path, {"d": "M7 22a4 4 0 0 1-4-4 1 1 0 0 1 1-1h16a1 1 0 0 1 1 1 4 4 0 0 1-4 4z"}),
        (_Path, {"d": "M9.159 2.46a1 1 0 0 1 1.521-.193l9.977 8.98A1 1 0 0 1 20 13H4a1 1 0 0 1-.824-1.567z"}),
    ],
    "salad": [
        (_Path, {"d": "M19.496 12a2.5 2.5 0 0 0 .399-2.214A2 2 0 0 0 20.32 6.5 2 2 0 0 0 19 3a2 2 0 0 0-1.5.68 2 2 0 0 0-3.287.424 2.5 2.5 0 0 0-3.189 2.06A3 3 0 0 0 12 12l4-4"}),
        (_Path, {"d": "M4 12a1 1 0 0 0-.99 1.133A9 9 0 0 0 12 21a9 9 0 0 0 8.99-7.867A1 1 0 0 0 20 12z"}),
        (_Path, {"d": "M7 21h10"}),
        (_Path, {"d": "M9.85 6.907A3.5 3.5 0 0 0 5.05 12"}),
    ],
    "sandwich": [
        (_Path, {"d": "m2.37 11.223 8.372-6.777a2 2 0 0 1 2.516 0l8.371 6.777"}),
        (_Path, {"d": "M21 15a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-5.25"}),
        (_Path, {"d": "M3 15a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h9"}),
        (_Path, {"d": "m6.67 15 6.13 4.6a2 2 0 0 0 2.8-.4l3.15-4.2"}),
        (_Rect, {"width": 20, "height": 4, "x": 2, "y": 11, "rx": 1}),
    ],
    "satellite": [
        (_Path, {"d": "m13.5 6.5-3.148-3.148a1.205 1.205 0 0 0-1.704 0L6.352 5.648a1.205 1.205 0 0 0 0 1.704L9.5 10.5"}),
        (_Path, {"d": "M16.5 7.5 19 5"}),
        (_Path, {"d": "m17.5 10.5 3.148 3.148a1.205 1.205 0 0 1 0 1.704l-2.296 2.296a1.205 1.205 0 0 1-1.704 0L13.5 14.5"}),
        (_Path, {"d": "M9 21a6 6 0 0 0-6-6"}),
        (_Path, {"d": "M9.352 10.648a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l4.296-4.296a1.205 1.205 0 0 0 0-1.704l-2.296-2.296a1.205 1.205 0 0 0-1.704 0z"}),
    ],
    "satellite-dish": [
        (_Path, {"d": "M18 12a6 6 0 0 0-6-6"}),
        (_Path, {"d": "M2.824 10.459a8 8 0 0 0 10.717 10.717c.558-.276.623-1.012.183-1.452l-9.448-9.448c-.44-.44-1.176-.375-1.452.183"}),
        (_Path, {"d": "M22 12A10 10 0 0 0 12 2"}),
        (_Path, {"d": "m9 15 4-4"}),
    ],
    "saudi-riyal": [
        (_Path, {"d": "M10 2.977v13.19a2 2 0 0 1-1.23 1.846L4 19.999"}),
        (_Path, {"d": "M14 4v9.523a1 1 0 0 0 1.371.928L19 13"}),
        (_Path, {"d": "m19 18-5 2"}),
        (_Path, {"d": "M19 8 4 14"}),
    ],
    "save": [
        (_Path, {"d": "M15.2 3a2 2 0 0 1 1.4.6l3.8 3.8a2 2 0 0 1 .6 1.4V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"}),
        (_Path, {"d": "M17 21v-7a1 1 0 0 0-1-1H8a1 1 0 0 0-1 1v7"}),
        (_Path, {"d": "M7 3v4a1 1 0 0 0 1 1h7"}),
    ],
    "save-all": [
        (_Path, {"d": "M10 2v3a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M18 18v-6a1 1 0 0 0-1-1h-6a1 1 0 0 0-1 1v6"}),
        (_Path, {"d": "M18 22H4a2 2 0 0 1-2-2V6"}),
        (_Path, {"d": "M8 18a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9.172a2 2 0 0 1 1.414.586l2.828 2.828A2 2 0 0 1 22 6.828V16a2 2 0 0 1-2.01 2z"}),
    ],
    "save-check": [
        (_Path, {"d": "M12.5 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h10.2a2 2 0 0 1 1.4.6l3.8 3.8a2 2 0 0 1 .6 1.4v4.35"}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
        (_Path, {"d": "M17 15.13V14a1 1 0 0 0-1-1H8a1 1 0 0 0-1 1v7"}),
        (_Path, {"d": "M7 3v4a1 1 0 0 0 1 1h7"}),
    ],
    "save-off": [
        (_Path, {"d": "M13 13H8a1 1 0 0 0-1 1v7"}),
        (_Path, {"d": "M14 8h1"}),
        (_Path, {"d": "M17 21v-4"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20.41 20.41A2 2 0 0 1 19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 .59-1.41"}),
        (_Path, {"d": "M9 3h6.2a2 2 0 0 1 1.4.6l3.8 3.8a2 2 0 0 1 .6 1.4V15"}),
    ],
    "save-pen": [
        (_Path, {"d": "M13.33 13H8a1 1 0 0 0-1 1v7"}),
        (_Path, {"d": "M14.363 17.634a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506l4.013-4.009a1 1 0 1 0-3.004-3.004z"}),
        (_Path, {"d": "M7 3v4a1 1 0 0 0 1 1h7"}),
        (_Path, {"d": "M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h10.2a2 2 0 0 1 1.4.6l3.8 3.8a2 2 0 0 1 .6 1.4v.3"}),
    ],
    "save-plus": [
        (_Path, {"d": "M12.5 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h10.2a2 2 0 0 1 1.4.6l3.8 3.8a2 2 0 0 1 .6 1.4V12"}),
        (_Path, {"d": "M16 13H8a1 1 0 0 0-1 1v7"}),
        (_Path, {"d": "M19 22v-6"}),
        (_Path, {"d": "M22 19h-6"}),
        (_Path, {"d": "M7 3v4a1 1 0 0 0 1 1h7"}),
    ],
    "scale": [
        (_Path, {"d": "M12 3v18"}),
        (_Path, {"d": "m19 8 3 8a5 5 0 0 1-6 0zV7"}),
        (_Path, {"d": "M3 7h1a17 17 0 0 0 8-2 17 17 0 0 0 8 2h1"}),
        (_Path, {"d": "m5 8 3 8a5 5 0 0 1-6 0zV7"}),
        (_Path, {"d": "M7 21h10"}),
    ],
    "scale-3-d": [
        (_Path, {"d": "M5 7v11a1 1 0 0 0 1 1h11"}),
        (_Path, {"d": "M5.293 18.707 11 13"}),
        (_Circle, {"cx": 19, "cy": 19, "r": 2}),
        (_Circle, {"cx": 5, "cy": 5, "r": 2}),
    ],
    "scale-3d": [
        (_Path, {"d": "M5 7v11a1 1 0 0 0 1 1h11"}),
        (_Path, {"d": "M5.293 18.707 11 13"}),
        (_Circle, {"cx": 19, "cy": 19, "r": 2}),
        (_Circle, {"cx": 5, "cy": 5, "r": 2}),
    ],
    "scaling": [
        (_Path, {"d": "M12 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"}),
        (_Path, {"d": "M14 15H9v-5"}),
        (_Path, {"d": "M16 3h5v5"}),
        (_Path, {"d": "M21 3 9 15"}),
    ],
    "scan": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
    ],
    "scan-barcode": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Path, {"d": "M8 7v10"}),
        (_Path, {"d": "M12 7v10"}),
        (_Path, {"d": "M17 7v10"}),
    ],
    "scan-box": [
        (_Path, {"d": "M12 12v5.5"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Path, {"d": "M7.264 9.252 12 12l4.737-2.748"}),
        (_Path, {"d": "M7.995 8.514A2 2 0 0 0 7 10.244v3.516a2 2 0 0 0 .996 1.73l3 1.74a2 2 0 0 0 2.008 0l3-1.74A2 2 0 0 0 17 13.76v-3.517a2 2 0 0 0-.995-1.73l-3-1.742a2 2 0 0 0-1.892-.064z"}),
    ],
    "scan-eye": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Path, {"d": "M18.944 12.33a1 1 0 0 0 0-.66 7.5 7.5 0 0 0-13.888 0 1 1 0 0 0 0 .66 7.5 7.5 0 0 0 13.888 0"}),
    ],
    "scan-face": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Path, {"d": "M8 14s1.5 2 4 2 4-2 4-2"}),
        (_Path, {"d": "M9 9h.01"}),
        (_Path, {"d": "M15 9h.01"}),
    ],
    "scan-heart": [
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Path, {"d": "M7.828 13.07A3 3 0 0 1 12 8.764a3 3 0 0 1 4.172 4.306l-3.447 3.62a1 1 0 0 1-1.449 0z"}),
    ],
    "scan-line": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Path, {"d": "M7 12h10"}),
    ],
    "scan-qr-code": [
        (_Path, {"d": "M17 12v4a1 1 0 0 1-1 1h-4"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M17 8V7"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M7 17h.01"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Rect, {"x": 7, "y": 7, "width": 5, "height": 5, "rx": 1}),
    ],
    "scan-search": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
        (_Path, {"d": "m16 16-1.9-1.9"}),
    ],
    "scan-square": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Rect, {"width": 8, "height": 8, "x": 8, "y": 8, "rx": 1}),
    ],
    "scan-text": [
        (_Path, {"d": "M3 7V5a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "M17 3h2a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M7 21H5a2 2 0 0 1-2-2v-2"}),
        (_Path, {"d": "M7 8h8"}),
        (_Path, {"d": "M7 12h10"}),
        (_Path, {"d": "M7 16h6"}),
    ],
    "scatter-chart": [
        (_Circle, {"cx": 7.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 18.5, "cy": 5.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 11.5, "cy": 11.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 7.5, "cy": 16.5, "r": 0.5, "fill": "currentColor"}),
        (_Circle, {"cx": 17.5, "cy": 14.5, "r": 0.5, "fill": "currentColor"}),
        (_Path, {"d": "M3 3v16a2 2 0 0 0 2 2h16"}),
    ],
    "school": [
        (_Path, {"d": "M14 21v-3a2 2 0 0 0-4 0v3"}),
        (_Path, {"d": "M18 4.933V21"}),
        (_Path, {"d": "m4 6 7.106-3.79a2 2 0 0 1 1.788 0L20 6"}),
        (_Path, {"d": "m6 11-3.52 2.147a1 1 0 0 0-.48.854V19a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-5a1 1 0 0 0-.48-.853L18 11"}),
        (_Path, {"d": "M6 4.933V21"}),
        (_Circle, {"cx": 12, "cy": 9, "r": 2}),
    ],
    "school-2": [
        (_Path, {"d": "M14 21v-3a2 2 0 0 0-4 0v3"}),
        (_Path, {"d": "M18 12h.01"}),
        (_Path, {"d": "M18 16h.01"}),
        (_Path, {"d": "M22 7a1 1 0 0 0-1-1h-2a2 2 0 0 1-1.143-.359L13.143 2.36a2 2 0 0 0-2.286-.001L6.143 5.64A2 2 0 0 1 5 6H3a1 1 0 0 0-1 1v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2z"}),
        (_Path, {"d": "M6 12h.01"}),
        (_Path, {"d": "M6 16h.01"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 2}),
    ],
    "scissors": [
        (_Circle, {"cx": 6, "cy": 6, "r": 3}),
        (_Path, {"d": "M8.12 8.12 12 12"}),
        (_Path, {"d": "M20 4 8.12 15.88"}),
        (_Circle, {"cx": 6, "cy": 18, "r": 3}),
        (_Path, {"d": "M14.8 14.8 20 20"}),
    ],
    "scissors-line-dashed": [
        (_Path, {"d": "M5.42 9.42 8 12"}),
        (_Circle, {"cx": 4, "cy": 8, "r": 2}),
        (_Path, {"d": "m14 6-8.58 8.58"}),
        (_Circle, {"cx": 4, "cy": 16, "r": 2}),
        (_Path, {"d": "M10.8 14.8 14 18"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
    ],
    "scissors-square": [
        (_Path, {"d": "m17 17-2.18-2.18"}),
        (_Path, {"d": "M9.56 14.44 17 7"}),
        (_Path, {"d": "M9.56 9.56 12 12"}),
        (_Circle, {"cx": 8.5, "cy": 15.5, "r": 1.5}),
        (_Circle, {"cx": 8.5, "cy": 8.5, "r": 1.5}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "scissors-square-dashed-bottom": [
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "m17 17-2.18-2.18"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M9.56 14.44 17 7"}),
        (_Path, {"d": "M9.56 9.56 12 12"}),
        (_Circle, {"cx": 8.5, "cy": 15.5, "r": 1.5}),
        (_Circle, {"cx": 8.5, "cy": 8.5, "r": 1.5}),
    ],
    "scooter": [
        (_Path, {"d": "M21 4h-3.5l2 11.05"}),
        (_Path, {"d": "M6.95 17h5.142c.523 0 .95-.406 1.063-.916a6.5 6.5 0 0 1 5.345-5.009"}),
        (_Circle, {"cx": 19.5, "cy": 17.5, "r": 2.5}),
        (_Circle, {"cx": 4.5, "cy": 17.5, "r": 2.5}),
    ],
    "scratch-blocks": [
        (_Path, {"d": "M19 5a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2h-5.586a1 1 0 0 0-.707.293l-1.414 1.414a1 1 0 0 1-.707.293H8.414a1 1 0 0 1-.707-.293l-1.414-1.414A1 1 0 0 0 5.586 20H5a2 2 0 0 1-2-2V5.286c0-.394.11-.785.36-1.09a6 6 0 0 1 9.168-.133C12.996 4.6 13.637 5 14.35 5z"}),
        (_Path, {"d": "M21 12h-7.586a1 1 0 0 0-.707.293l-1.414 1.414a1 1 0 0 1-.707.293H8.414a1 1 0 0 1-.707-.293l-1.414-1.414A1 1 0 0 0 5.586 12H3"}),
    ],
    "screen-share": [
        (_Path, {"d": "M13 3H4a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-3"}),
        (_Path, {"d": "M8 21h8"}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "m17 8 5-5"}),
        (_Path, {"d": "M17 3h5v5"}),
    ],
    "screen-share-off": [
        (_Path, {"d": "M13 3H4a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-3"}),
        (_Path, {"d": "M8 21h8"}),
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "m22 3-5 5"}),
        (_Path, {"d": "m17 3 5 5"}),
    ],
    "screw": [
        (_Path, {"d": "M10 9v10"}),
        (_Path, {"d": "M14 13v2"}),
        (_Path, {"d": "M16.5 10.5 5.706 21.294A2.4 2.4 0 0 1 4.002 22H2.5a.5.5 0 0 1-.5-.5v-1.502a2.4 2.4 0 0 1 .706-1.704L13.5 7.5"}),
        (_Path, {"d": "M20.819 11.575a6 6 0 0 0 .969-5.162.6.6 0 0 0-.981-.219l-.455.454a1.2 1.2 0 0 1-1.704 0l-1.296-1.296a1.2 1.2 0 0 1 0-1.704l.454-.453a.595.595 0 0 0-.219-.98 6 6 0 0 0-5.162.967 2 2 0 0 0-.222 3.019l5.596 5.597a2 2 0 0 0 3.02-.222"}),
        (_Path, {"d": "M6 13v8"}),
    ],
    "screwdriver": [
        (_Path, {"d": "M17 7h2.75a1 1 0 0 0 .874-.515l1.25-2.253a1 1 0 0 0-.168-1.194l-.75-.747a1 1 0 0 0-1.041-.233l-2.4 1.318A1 1 0 0 0 17 4.25zl-5 5"}),
        (_Path, {"d": "M9.648 11.351a1.2 1.2 0 0 1 1.703 0l1.295 1.297a1.2 1.2 0 0 1 0 1.704l-.312.312c-.264.264-.605.43-.94.595a2.5 2.5 0 0 0-1.135 1.136c-.166.335-.332.677-.597.94L5.623 21.38a2.1 2.1 0 0 1-3.462-2.312 2.1 2.1 0 0 1 .46-.688l4.04-4.042c.264-.265.607-.432.943-.597a2.5 2.5 0 0 0 1.136-1.137c.166-.337.333-.68.598-.945z"}),
    ],
    "scroll": [
        (_Path, {"d": "M19 17V5a2 2 0 0 0-2-2H4"}),
        (_Path, {"d": "M8 21h12a2 2 0 0 0 2-2v-1a1 1 0 0 0-1-1H11a1 1 0 0 0-1 1v1a2 2 0 1 1-4 0V5a2 2 0 1 0-4 0v2a1 1 0 0 0 1 1h3"}),
    ],
    "scroll-text": [
        (_Path, {"d": "M15 12h-5"}),
        (_Path, {"d": "M15 8h-5"}),
        (_Path, {"d": "M19 17V5a2 2 0 0 0-2-2H4"}),
        (_Path, {"d": "M8 21h12a2 2 0 0 0 2-2v-1a1 1 0 0 0-1-1H11a1 1 0 0 0-1 1v1a2 2 0 1 1-4 0V5a2 2 0 1 0-4 0v2a1 1 0 0 0 1 1h3"}),
    ],
    "search": [
        (_Path, {"d": "m21 21-4.34-4.34"}),
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
    ],
    "search-alert": [
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
        (_Path, {"d": "m21 21-4.3-4.3"}),
        (_Path, {"d": "M11 7v4"}),
        (_Path, {"d": "M11 15h.01"}),
    ],
    "search-check": [
        (_Path, {"d": "m8 11 2 2 4-4"}),
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
        (_Path, {"d": "m21 21-4.3-4.3"}),
    ],
    "search-code": [
        (_Path, {"d": "m13 13.5 2-2.5-2-2.5"}),
        (_Path, {"d": "m21 21-4.3-4.3"}),
        (_Path, {"d": "M9 8.5 7 11l2 2.5"}),
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
    ],
    "search-exclamation-point": [
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
        (_Path, {"d": "m21 21-4.3-4.3"}),
        (_Path, {"d": "M11 7v4"}),
        (_Path, {"d": "M11 15h.01"}),
    ],
    "search-slash": [
        (_Path, {"d": "m13.5 8.5-5 5"}),
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
        (_Path, {"d": "m21 21-4.3-4.3"}),
    ],
    "search-sparkles": [
        (_Path, {"d": "M14 3h2"}),
        (_Path, {"d": "M15 2v2"}),
        (_Path, {"d": "M18.419 14A8 8 0 1 1 10 3.062"}),
        (_Path, {"d": "M19 6v4"}),
        (_Path, {"d": "m21 21-4.34-4.34"}),
        (_Path, {"d": "M21 8h-4"}),
    ],
    "search-x": [
        (_Path, {"d": "m13.5 8.5-5 5"}),
        (_Path, {"d": "m8.5 8.5 5 5"}),
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
        (_Path, {"d": "m21 21-4.3-4.3"}),
    ],
    "section": [
        (_Path, {"d": "M16 5a4 3 0 0 0-8 0c0 4 8 3 8 7a4 3 0 0 1-8 0"}),
        (_Path, {"d": "M8 19a4 3 0 0 0 8 0c0-4-8-3-8-7a4 3 0 0 1 8 0"}),
    ],
    "send": [
        (_Path, {"d": "M10.03 15.76a3 3 0 0 0-1.8-1.8l-5.71-2.08a1 1 0 0 1 .1-1.8l17-7a1 1 0 0 1 1.3 1.3l-7 17a1 1 0 0 1-1.86-.04z"}),
        (_Path, {"d": "M20.7 3.3 9.34 14.66"}),
    ],
    "send-horizonal": [
        (_Path, {"d": "M22 12H6"}),
        (_Path, {"d": "M3.1 5.43a1 1 0 0 1 1.28-1.35l17 7a1 1 0 0 1 0 1.84l-17 7a1 1 0 0 1-1.28-1.35l2.5-5.28a3 3 0 0 0 0-2.58z"}),
    ],
    "send-horizontal": [
        (_Path, {"d": "M22 12H6"}),
        (_Path, {"d": "M3.1 5.43a1 1 0 0 1 1.28-1.35l17 7a1 1 0 0 1 0 1.84l-17 7a1 1 0 0 1-1.28-1.35l2.5-5.28a3 3 0 0 0 0-2.58z"}),
    ],
    "send-to-back": [
        (_Rect, {"x": 14, "y": 14, "width": 8, "height": 8, "rx": 2}),
        (_Rect, {"x": 2, "y": 2, "width": 8, "height": 8, "rx": 2}),
        (_Path, {"d": "M7 14v1a2 2 0 0 0 2 2h1"}),
        (_Path, {"d": "M14 7h1a2 2 0 0 1 2 2v1"}),
    ],
    "separator-horizontal": [
        (_Path, {"d": "m16 16-4 4-4-4"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "m8 8 4-4 4 4"}),
    ],
    "separator-vertical": [
        (_Path, {"d": "M12 3v18"}),
        (_Path, {"d": "m16 16 4-4-4-4"}),
        (_Path, {"d": "m8 8-4 4 4 4"}),
    ],
    "server": [
        (_Rect, {"width": 20, "height": 8, "x": 2, "y": 2, "rx": 2, "ry": 2}),
        (_Rect, {"width": 20, "height": 8, "x": 2, "y": 14, "rx": 2, "ry": 2}),
        (_Line, {"x1": 6, "x2": 6.01, "y1": 6, "y2": 6}),
        (_Line, {"x1": 6, "x2": 6.01, "y1": 18, "y2": 18}),
    ],
    "server-cog": [
        (_Path, {"d": "m10.852 14.772-.383.923"}),
        (_Path, {"d": "M13.148 14.772a3 3 0 1 0-2.296-5.544l-.383-.923"}),
        (_Path, {"d": "m13.148 9.228.383-.923"}),
        (_Path, {"d": "m13.53 15.696-.382-.924a3 3 0 1 1-2.296-5.544"}),
        (_Path, {"d": "m14.772 10.852.923-.383"}),
        (_Path, {"d": "m14.772 13.148.923.383"}),
        (_Path, {"d": "M4.5 10H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-.5"}),
        (_Path, {"d": "M4.5 14H4a2 2 0 0 0-2 2v4a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-4a2 2 0 0 0-2-2h-.5"}),
        (_Path, {"d": "M6 18h.01"}),
        (_Path, {"d": "M6 6h.01"}),
        (_Path, {"d": "m9.228 10.852-.923-.383"}),
        (_Path, {"d": "m9.228 13.148-.923.383"}),
    ],
    "server-crash": [
        (_Path, {"d": "M6 10H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"}),
        (_Path, {"d": "M6 14H4a2 2 0 0 0-2 2v4a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-4a2 2 0 0 0-2-2h-2"}),
        (_Path, {"d": "M6 6h.01"}),
        (_Path, {"d": "M6 18h.01"}),
        (_Path, {"d": "m13 6-4 6h6l-4 6"}),
    ],
    "server-nas": [
        (_Path, {"d": "M10 16V8"}),
        (_Path, {"d": "M14 16V8"}),
        (_Path, {"d": "M18 16V8"}),
        (_Path, {"d": "M6 12h.01"}),
        (_Path, {"d": "M6 16h.01"}),
        (_Rect, {"x": 2, "y": 4, "width": 20, "height": 16, "rx": 2}),
    ],
    "server-off": [
        (_Path, {"d": "M7 2h13a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-5"}),
        (_Path, {"d": "M10 10 2.5 2.5C2 2 2 2.5 2 5v3a2 2 0 0 0 2 2z"}),
        (_Path, {"d": "M22 17v-1a2 2 0 0 0-2-2h-1"}),
        (_Path, {"d": "M4 14a2 2 0 0 0-2 2v4a2 2 0 0 0 2 2h16.5l1-.5.5.5-8-8z"}),
        (_Path, {"d": "M6 18h.01"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "server-plus": [
        (_Path, {"d": "M12.5 10H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M16 12h6"}),
        (_Path, {"d": "M19 9v6"}),
        (_Path, {"d": "M22 18v2a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h8.5"}),
        (_Path, {"d": "M6 18h.01"}),
        (_Path, {"d": "M6 6h.01"}),
    ],
    "server-stack": [
        (_Path, {"d": "M5.25 14.25h13.5m-13.5 0a3 3 0 0 1-3-3m3 3a3 3 0 1 0 0 6h13.5a3 3 0 1 0 0-6m-16.5-3a3 3 0 0 1 3-3h13.5a3 3 0 0 1 3 3m-19.5 0a4.5 4.5 0 0 1 .9-2.7L5.737 5.1a3.375 3.375 0 0 1 2.7-1.35h7.126c1.062 0 2.062.5 2.7 1.35l2.587 3.45a4.5 4.5 0 0 1 .9 2.7m0 0a3 3 0 0 1-3 3m0 3h.008v.008h-.008v-.008Zm0-6h.008v.008h-.008v-.008Zm-3 6h.008v.008h-.008v-.008Zm0-6h.008v.008h-.008v-.008Z"}),
    ],
    "settings": [
        (_Path, {"d": "M9.671 4.136a2.34 2.34 0 0 1 4.659 0 2.34 2.34 0 0 0 3.319 1.915 2.34 2.34 0 0 1 2.33 4.033 2.34 2.34 0 0 0 0 3.831 2.34 2.34 0 0 1-2.33 4.033 2.34 2.34 0 0 0-3.319 1.915 2.34 2.34 0 0 1-4.659 0 2.34 2.34 0 0 0-3.32-1.915 2.34 2.34 0 0 1-2.33-4.033 2.34 2.34 0 0 0 0-3.831A2.34 2.34 0 0 1 6.35 6.051a2.34 2.34 0 0 0 3.319-1.915"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
    ],
    "settings-2": [
        (_Path, {"d": "M14 17H5"}),
        (_Path, {"d": "M19 7h-9"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 3}),
        (_Circle, {"cx": 7, "cy": 7, "r": 3}),
    ],
    "shapes": [
        (_Path, {"d": "M8.3 10a.7.7 0 0 1-.626-1.079L11.4 3a.7.7 0 0 1 1.198-.043L16.3 8.9a.7.7 0 0 1-.572 1.1Z"}),
        (_Rect, {"x": 3, "y": 14, "width": 7, "height": 7, "rx": 1}),
        (_Circle, {"cx": 17.5, "cy": 17.5, "r": 3.5}),
    ],
    "share": [
        (_Path, {"d": "M12 2v13"}),
        (_Path, {"d": "m16 6-4-4-4 4"}),
        (_Path, {"d": "M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"}),
    ],
    "share-2": [
        (_Circle, {"cx": 18, "cy": 5, "r": 3}),
        (_Circle, {"cx": 6, "cy": 12, "r": 3}),
        (_Circle, {"cx": 18, "cy": 19, "r": 3}),
        (_Line, {"x1": 8.59, "x2": 15.42, "y1": 13.51, "y2": 17.49}),
        (_Line, {"x1": 15.41, "x2": 8.59, "y1": 6.51, "y2": 10.49}),
    ],
    "sheet": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Line, {"x1": 3, "x2": 21, "y1": 9, "y2": 9}),
        (_Line, {"x1": 3, "x2": 21, "y1": 15, "y2": 15}),
        (_Line, {"x1": 9, "x2": 9, "y1": 9, "y2": 21}),
        (_Line, {"x1": 15, "x2": 15, "y1": 9, "y2": 21}),
    ],
    "shell": [
        (_Path, {"d": "M14 11a2 2 0 1 1-4 0 4 4 0 0 1 8 0 6 6 0 0 1-12 0 8 8 0 0 1 16 0 10 10 0 1 1-20 0 11.93 11.93 0 0 1 2.42-7.22 2 2 0 1 1 3.16 2.44"}),
    ],
    "shelving-unit": [
        (_Path, {"d": "M12 12V9a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M16 20v-3a1 1 0 0 0-1-1h-2a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M20 22V2"}),
        (_Path, {"d": "M4 12h16"}),
        (_Path, {"d": "M4 20h16"}),
        (_Path, {"d": "M4 2v20"}),
        (_Path, {"d": "M4 4h16"}),
    ],
    "shield": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
    ],
    "shield-alert": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M12 8v4"}),
        (_Path, {"d": "M12 16h.01"}),
    ],
    "shield-ban": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "m4.243 5.21 14.39 12.472"}),
    ],
    "shield-check": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "m9 12 2 2 4-4"}),
    ],
    "shield-close": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "m14.5 9.5-5 5"}),
        (_Path, {"d": "m9.5 9.5 5 5"}),
    ],
    "shield-cog": [
        (_Path, {"d": "m10.929 14.467-.383.924"}),
        (_Path, {"d": "M10.929 8.923 10.546 8"}),
        (_Path, {"d": "M13.225 8.923 13.608 8"}),
        (_Path, {"d": "m13.607 15.391-.382-.924"}),
        (_Path, {"d": "m14.849 10.547.923-.383"}),
        (_Path, {"d": "m14.849 12.843.923.383"}),
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "m9.305 10.547-.923-.383"}),
        (_Path, {"d": "m9.305 12.843-.923.383"}),
        (_Circle, {"cx": 12.077, "cy": 11.695, "r": 3}),
    ],
    "shield-cog-corner": [
        (_Path, {"d": "M11 22c-3.806-1.45-7-3.966-7-9V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1v4"}),
        (_Path, {"d": "M14.923 16.547 14 16.164"}),
        (_Path, {"d": "m14.923 18.843-.923.383"}),
        (_Path, {"d": "M16.547 14.923 16.164 14"}),
        (_Path, {"d": "m16.547 20.467-.383.924"}),
        (_Path, {"d": "m18.843 14.923.383-.923"}),
        (_Path, {"d": "m19.225 21.391-.382-.924"}),
        (_Path, {"d": "m20.467 16.547.923-.383"}),
        (_Path, {"d": "m20.467 18.843.923.383"}),
        (_Circle, {"cx": 17.695, "cy": 17.695, "r": 3}),
    ],
    "shield-ellipsis": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M8 12h.01"}),
        (_Path, {"d": "M12 12h.01"}),
        (_Path, {"d": "M16 12h.01"}),
    ],
    "shield-exclamation": [
        (_Path, {"d": "M12 9v3.75m0-10.036A11.959 11.959 0 0 1 3.598 6 11.99 11.99 0 0 0 3 9.75c0 5.592 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.57-.598-3.75h-.152c-3.196 0-6.1-1.25-8.25-3.286Zm0 13.036h.008v.008H12v-.008Z"}),
    ],
    "shield-exclamation-point": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M12 8v4"}),
        (_Path, {"d": "M12 16h.01"}),
    ],
    "shield-half": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M12 22V2"}),
    ],
    "shield-house": [
        (_Path, {"d": "M15 22a1 1 0 0 1-1-1v-4a1 1 0 0 1 .445-.832l3-2a1 1 0 0 1 1.11 0l3 2A1 1 0 0 1 22 17v4a1 1 0 0 1-1 1z"}),
        (_Path, {"d": "M18 22v-3"}),
        (_Path, {"d": "M20 10.418V6a1 1 0 0 0-1-1c-2 0-4.49-1.19-6.24-2.72a1.17 1.17 0 0 0-1.52 0C9.5 3.8 7 5 5 5a1 1 0 0 0-1 1v7c0 4.602 2.67 7.1 6.037 8.603"}),
    ],
    "shield-keyhole": [
        (_Path, {"d": "M12 13v3"}),
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 2}),
    ],
    "shield-lock": [
        (_Path, {"d": "M20 9.807V6a1 1 0 0 0-1-1c-2 0-4.49-1.19-6.24-2.72a1.17 1.17 0 0 0-1.52 0C9.5 3.8 7 5 5 5a1 1 0 0 0-1 1v7c0 3.88 2.107 6.254 5 7.796"}),
        (_Path, {"d": "M19 17v-2a2 2 0 0 0-4 0v2"}),
        (_Rect, {"x": 13, "y": 17, "width": 8, "height": 5, "rx": 1}),
    ],
    "shield-minus": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M9 12h6"}),
    ],
    "shield-off": [
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M5 5a1 1 0 0 0-1 1v7c0 5 3.5 7.5 7.67 8.94a1 1 0 0 0 .67.01c2.35-.82 4.48-1.97 5.9-3.71"}),
        (_Path, {"d": "M9.309 3.652A12.3 12.3 0 0 0 11.24 2.28a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1v7a10 10 0 0 1-.08 1.264"}),
    ],
    "shield-plus": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M9 12h6"}),
        (_Path, {"d": "M12 9v6"}),
    ],
    "shield-question": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "shield-question-mark": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "shield-user": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "M6.376 18.91a6 6 0 0 1 11.249.003"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 4}),
    ],
    "shield-x": [
        (_Path, {"d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"}),
        (_Path, {"d": "m14.5 9.5-5 5"}),
        (_Path, {"d": "m9.5 9.5 5 5"}),
    ],
    "ship": [
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 9.189V13"}),
        (_Path, {"d": "M19 12V6a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v6"}),
        (_Path, {"d": "M19.38 19A11.6 11.6 0 0 0 21 13l-8.188-3.639a2 2 0 0 0-1.624 0L3 13.001a11.6 11.6 0 0 0 2.81 7.76"}),
        (_Path, {"d": "M2 20c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1s1.2 1 2.5 1c2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
    ],
    "ship-cargo": [
        (_Path, {"d": "M12 15v-3"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M16.5 12V9a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1V5a1 1 0 0 0-1-1h-13a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h1a1 1 0 0 1 1 1v3"}),
        (_Path, {"d": "M19.38 19c1.076-1.815 1.636-4.89 1.628-6.008a1 1 0 0 0-1-.992H3.984a1 1 0 0 0-1 .984c-.03 1.86.97 5.621 2.826 7.776"}),
        (_Path, {"d": "M2 20c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1s1.2 1 2.5 1c2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
    ],
    "ship-wheel": [
        (_Circle, {"cx": 12, "cy": 12, "r": 8}),
        (_Path, {"d": "M12 2v7.5"}),
        (_Path, {"d": "m19 5-5.23 5.23"}),
        (_Path, {"d": "M22 12h-7.5"}),
        (_Path, {"d": "m19 19-5.23-5.23"}),
        (_Path, {"d": "M12 14.5V22"}),
        (_Path, {"d": "M10.23 13.77 5 19"}),
        (_Path, {"d": "M9.5 12H2"}),
        (_Path, {"d": "M10.23 10.23 5 5"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2.5}),
    ],
    "shirt": [
        (_Path, {"d": "M20.38 3.46 16 2a4 4 0 0 1-8 0L3.62 3.46a2 2 0 0 0-1.34 2.23l.58 3.47a1 1 0 0 0 .99.84H6v10c0 1.1.9 2 2 2h8a2 2 0 0 0 2-2V10h2.15a1 1 0 0 0 .99-.84l.58-3.47a2 2 0 0 0-1.34-2.23"}),
    ],
    "shopping-bag": [
        (_Path, {"d": "M16 10a4 4 0 0 1-8 0"}),
        (_Path, {"d": "M3.103 6.034h17.794"}),
        (_Path, {"d": "M3.4 5.467a2 2 0 0 0-.4 1.2V20a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6.667a2 2 0 0 0-.4-1.2l-2-2.667A2 2 0 0 0 17 2H7a2 2 0 0 0-1.6.8z"}),
    ],
    "shopping-basket": [
        (_Path, {"d": "m15 11-1 9"}),
        (_Path, {"d": "m19 11-4-7"}),
        (_Path, {"d": "M2 11h20"}),
        (_Path, {"d": "m3.5 11 1.6 7.4a2 2 0 0 0 2 1.6h9.8a2 2 0 0 0 2-1.6l1.7-7.4"}),
        (_Path, {"d": "M4.5 15.5h15"}),
        (_Path, {"d": "m5 11 4-7"}),
        (_Path, {"d": "m9 11 1 9"}),
    ],
    "shopping-cart": [
        (_Path, {"d": "m2.05 2.05 1.099-.028a1 1 0 0 1 1.008.815l2.69 14.347A1 1 0 0 0 7.83 18H18"}),
        (_Path, {"d": "M4.563 5h16.435a1 1 0 0 1 .981 1.204l-1.026 6.226A2 2 0 0 1 18.962 14H6.25"}),
        (_Circle, {"cx": 18, "cy": 20, "r": 2}),
        (_Circle, {"cx": 8, "cy": 20, "r": 2}),
    ],
    "shopping-cart-minus": [
        (_Path, {"d": "M16 5h6"}),
        (_Path, {"d": "m2.05 2.05 1.099-.028a1 1 0 0 1 1.008.815l2.69 14.347A1 1 0 0 0 7.83 18H18"}),
        (_Path, {"d": "M4.564 5H12"}),
        (_Path, {"d": "M6.25 14h12.712a2 2 0 0 0 1.991-1.57l.514-3.113"}),
        (_Circle, {"cx": 18, "cy": 20, "r": 2}),
        (_Circle, {"cx": 8, "cy": 20, "r": 2}),
    ],
    "shopping-cart-plus": [
        (_Path, {"d": "M16 5h6"}),
        (_Path, {"d": "M19 2v6"}),
        (_Path, {"d": "m2.05 2.05 1.099-.028a1 1 0 0 1 1.008.815l2.69 14.347A1 1 0 0 0 7.83 18H18"}),
        (_Path, {"d": "M4.564 5H12"}),
        (_Path, {"d": "M6.25 14h12.712a2 2 0 0 0 1.991-1.57l.172-1.041"}),
        (_Circle, {"cx": 18, "cy": 20, "r": 2}),
        (_Circle, {"cx": 8, "cy": 20, "r": 2}),
    ],
    "shovel": [
        (_Path, {"d": "M21.56 4.56a1.5 1.5 0 0 1 0 2.122l-.47.47a3 3 0 0 1-4.212-.03 3 3 0 0 1 0-4.243l.44-.44a1.5 1.5 0 0 1 2.121 0z"}),
        (_Path, {"d": "M3 22a1 1 0 0 1-1-1v-3.586a1 1 0 0 1 .293-.707l3.355-3.355a1.205 1.205 0 0 1 1.704 0l3.296 3.296a1.205 1.205 0 0 1 0 1.704l-3.355 3.355a1 1 0 0 1-.707.293z"}),
        (_Path, {"d": "m9 15 7.879-7.878"}),
    ],
    "shower-head": [
        (_Path, {"d": "m4 4 2.5 2.5"}),
        (_Path, {"d": "M13.5 6.5a4.95 4.95 0 0 0-7 7"}),
        (_Path, {"d": "M15 5 5 15"}),
        (_Path, {"d": "M14 17v.01"}),
        (_Path, {"d": "M10 16v.01"}),
        (_Path, {"d": "M13 13v.01"}),
        (_Path, {"d": "M16 10v.01"}),
        (_Path, {"d": "M11 20v.01"}),
        (_Path, {"d": "M17 14v.01"}),
        (_Path, {"d": "M20 11v.01"}),
    ],
    "shredder": [
        (_Path, {"d": "M4 13V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 20 8v5"}),
        (_Path, {"d": "M14 2v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M10 22v-5"}),
        (_Path, {"d": "M14 19v-2"}),
        (_Path, {"d": "M18 20v-3"}),
        (_Path, {"d": "M2 13h20"}),
        (_Path, {"d": "M6 20v-3"}),
    ],
    "shrimp": [
        (_Path, {"d": "M10 2a3.28 3.28 0 0 0 3.227 1.798l6.17-.561A1 1 0 1 1 19.614 8H8.5a6.44 6.44 0 0 0-5.63 9.75A6.5 6.5 0 0 0 8.5 21c1.38 0 2-.5 2.5-1"}),
        (_Path, {"d": "M10 8a8.5 8.5 0 0 0 0 8"}),
        (_Path, {"d": "M11 22c-.5-.5-1.12-1-2.5-1a1 1 0 0 1 0-5H12a7 7 0 0 0 7-7V8"}),
        (_Path, {"d": "M13 12h.01"}),
        (_Path, {"d": "M8 16c-2 0-4.5-4-4-6"}),
    ],
    "shrimp-off": [
        (_Path, {"d": "M10 2a3.28 3.28 0 0 0 3.227 1.798l6.17-.561A1 1 0 1 1 19.614 8H13.5"}),
        (_Path, {"d": "M11 20c-.5.5-1.12 1-2.5 1a1 1 0 0 1 0-5H12a7 7 0 0 0 3.283-.817"}),
        (_Path, {"d": "M11 22c-.5-.5-1.12-1-2.5-1a6.5 6.5 0 0 1-5.63-3.25 6.44 6.44 0 0 1 5.236-9.744"}),
        (_Path, {"d": "M18.04 12.54A7 7 0 0 0 19 9V8"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M8 16c-2 0-4.5-4-4-6"}),
        (_Path, {"d": "M9.43 9.33A8.5 8.5 0 0 0 10 16"}),
    ],
    "shrink": [
        (_Path, {"d": "m15 15 6 6m-6-6v4.8m0-4.8h4.8"}),
        (_Path, {"d": "M9 19.8V15m0 0H4.2M9 15l-6 6"}),
        (_Path, {"d": "M15 4.2V9m0 0h4.8M15 9l6-6"}),
        (_Path, {"d": "M9 4.2V9m0 0H4.2M9 9 3 3"}),
    ],
    "shrub": [
        (_Path, {"d": "M12 22v-5.172a2 2 0 0 0-.586-1.414L9.5 13.5"}),
        (_Path, {"d": "M14.5 14.5 12 17"}),
        (_Path, {"d": "M17 8.8A6 6 0 0 1 13.8 20H10A6.5 6.5 0 0 1 7 8a5 5 0 0 1 10 0z"}),
    ],
    "shuffle": [
        (_Path, {"d": "m18 14 4 4-4 4"}),
        (_Path, {"d": "m18 2 4 4-4 4"}),
        (_Path, {"d": "M2 18h1.973a4 4 0 0 0 3.3-1.7l5.454-8.6a4 4 0 0 1 3.3-1.7H22"}),
        (_Path, {"d": "M2 6h1.972a4 4 0 0 1 3.6 2.2"}),
        (_Path, {"d": "M22 18h-6.041a4 4 0 0 1-3.3-1.8l-.359-.45"}),
    ],
    "shuttlecock": [
        (_Path, {"d": "m12 18-6-6-2.796 2.796a1 1 0 0 0 6 6z"}),
        (_Path, {"d": "m19 10 2.316.772a1 1 0 0 1 .684.949v2.535a1 1 0 0 1-.713.958L12 18"}),
        (_Path, {"d": "m3.204 14.796 6 6"}),
        (_Path, {"d": "m6 12 2.786-9.287A1 1 0 0 1 9.744 2h2.535a1 1 0 0 1 .949.684L14 5"}),
        (_Path, {"d": "m8 14 6-9h4a1 1 0 0 1 1 1v4l-9 6"}),
    ],
    "sidebar": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
    ],
    "sidebar-close": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "m16 15-3-3 3-3"}),
    ],
    "sidebar-open": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 3v18"}),
        (_Path, {"d": "m14 9 3 3-3 3"}),
    ],
    "sigma": [
        (_Path, {"d": "M18 7V5a1 1 0 0 0-1-1H6.5a.5.5 0 0 0-.4.8l4.5 6a2 2 0 0 1 0 2.4l-4.5 6a.5.5 0 0 0 .4.8H17a1 1 0 0 0 1-1v-2"}),
    ],
    "sigma-square": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M15 9a1 1 0 0 0-.999-1H9.499a.5.5 0 0 0-.416.777l1.774 2.67a1 1 0 0 1 0 1.107l-1.774 2.67a.5.5 0 0 0 .416.776h4.602a.9.9 0 0 0 .9-.9"}),
    ],
    "signal": [
        (_Path, {"d": "M2 20h.01"}),
        (_Path, {"d": "M7 20v-4"}),
        (_Path, {"d": "M12 20v-8"}),
        (_Path, {"d": "M17 20V8"}),
        (_Path, {"d": "M22 4v16"}),
    ],
    "signal-high": [
        (_Path, {"d": "M2 20h.01"}),
        (_Path, {"d": "M7 20v-4"}),
        (_Path, {"d": "M12 20v-8"}),
        (_Path, {"d": "M17 20V8"}),
    ],
    "signal-low": [
        (_Path, {"d": "M2 20h.01"}),
        (_Path, {"d": "M7 20v-4"}),
    ],
    "signal-medium": [
        (_Path, {"d": "M2 20h.01"}),
        (_Path, {"d": "M7 20v-4"}),
        (_Path, {"d": "M12 20v-8"}),
    ],
    "signal-slash": [
        (_Path, {"d": "m3 3 8.735 8.735m0 0a.374.374 0 1 1 .53.53m-.53-.53.53.53m0 0L21 21M14.652 9.348a3.75 3.75 0 0 1 0 5.304m2.121-7.425a6.75 6.75 0 0 1 0 9.546m2.121-11.667c3.808 3.807 3.808 9.98 0 13.788m-9.546-4.242a3.733 3.733 0 0 1-1.06-2.122m-1.061 4.243a6.75 6.75 0 0 1-1.625-6.929m-.496 9.05c-3.068-3.067-3.664-7.67-1.79-11.334M12 12h.008v.008H12V12Z"}),
    ],
    "signal-zero": [
        (_Path, {"d": "M2 20h.01"}),
    ],
    "signature": [
        (_Path, {"d": "m21 17-2.156-1.868A.5.5 0 0 0 18 15.5v.5a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1c0-2.545-3.991-3.97-8.5-4a1 1 0 0 0 0 5c4.153 0 4.745-11.295 5.708-13.5a2.5 2.5 0 1 1 3.31 3.284"}),
        (_Path, {"d": "M3 21h18"}),
    ],
    "signpost": [
        (_Path, {"d": "M12 13v8"}),
        (_Path, {"d": "M12 3v3"}),
        (_Path, {"d": "M2.354 10.354a1.207 1.207 0 0 1 0-1.708l2.06-2.06A2 2 0 0 1 5.828 6h12.344a2 2 0 0 1 1.414.586l2.06 2.06a1.207 1.207 0 0 1 0 1.708l-2.06 2.06a2 2 0 0 1-1.414.586H5.828a2 2 0 0 1-1.414-.586z"}),
    ],
    "signpost-big": [
        (_Path, {"d": "M10 9H4L2 7l2-2h6"}),
        (_Path, {"d": "M14 5h6l2 2-2 2h-6"}),
        (_Path, {"d": "M10 22V4a2 2 0 1 1 4 0v18"}),
        (_Path, {"d": "M8 22h8"}),
    ],
    "siren": [
        (_Path, {"d": "M7 18v-6a5 5 0 1 1 10 0v6"}),
        (_Path, {"d": "M5 21a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2z"}),
        (_Path, {"d": "M21 12h1"}),
        (_Path, {"d": "M18.5 4.5 18 5"}),
        (_Path, {"d": "M2 12h1"}),
        (_Path, {"d": "M12 2v1"}),
        (_Path, {"d": "m4.929 4.929.707.707"}),
        (_Path, {"d": "M12 12v6"}),
    ],
    "siren-off": [
        (_Path, {"d": "M12 12v6"}),
        (_Path, {"d": "M12 2v1"}),
        (_Path, {"d": "M12.707 7.05a5 5 0 0 1 4.243 4.243"}),
        (_Path, {"d": "M17 17v1H7a2 2 0 0 0-2 2v1a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2"}),
        (_Path, {"d": "M18.5 4.5 18 5"}),
        (_Path, {"d": "M2 12h1"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21 12h1"}),
        (_Path, {"d": "M7 18v-6a5 5 0 0 1 1.464-3.536"}),
    ],
    "sixteenth-notes": [
        (_Path, {"d": "M21 16V3a1 1 0 0 0-1.28-.96l-10 2.917a1 1 0 0 0-.72.96V19"}),
        (_Path, {"d": "M21 6 9 9.5"}),
        (_Circle, {"cx": 18, "cy": 16, "r": 3}),
        (_Circle, {"cx": 6, "cy": 19, "r": 3}),
    ],
    "skip-back": [
        (_Path, {"d": "M17.971 4.285A2 2 0 0 1 21 6v12a2 2 0 0 1-3.029 1.715l-9.997-5.998a2 2 0 0 1-.003-3.432z"}),
        (_Path, {"d": "M3 20V4"}),
    ],
    "skip-forward": [
        (_Path, {"d": "M21 4v16"}),
        (_Path, {"d": "M6.029 4.285A2 2 0 0 0 3 6v12a2 2 0 0 0 3.029 1.715l9.997-5.998a2 2 0 0 0 .003-3.432z"}),
    ],
    "skull": [
        (_Path, {"d": "m12.5 17-.5-1-.5 1z"}),
        (_Path, {"d": "M15 22a1 1 0 0 0 1-1v-1a2 2 0 0 0 1.56-3.25 8 8 0 1 0-11.12 0A2 2 0 0 0 8 20v1a1 1 0 0 0 1 1z"}),
        (_Circle, {"cx": 15, "cy": 12, "r": 1}),
        (_Circle, {"cx": 9, "cy": 12, "r": 1}),
    ],
    "slash": [
        (_Path, {"d": "M22 2 2 22"}),
    ],
    "slash-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Line, {"x1": 9, "x2": 15, "y1": 15, "y2": 9}),
    ],
    "slice": [
        (_Path, {"d": "M11 16.586V19a1 1 0 0 1-1 1H2L18.37 3.63a1 1 0 1 1 3 3l-9.663 9.663a1 1 0 0 1-1.414 0L8 14"}),
    ],
    "sliders": [
        (_Path, {"d": "M10 8h4"}),
        (_Path, {"d": "M12 21v-9"}),
        (_Path, {"d": "M12 8V3"}),
        (_Path, {"d": "M17 16h4"}),
        (_Path, {"d": "M19 12V3"}),
        (_Path, {"d": "M19 21v-5"}),
        (_Path, {"d": "M3 14h4"}),
        (_Path, {"d": "M5 10V3"}),
        (_Path, {"d": "M5 21v-7"}),
    ],
    "sliders-horizontal": [
        (_Path, {"d": "M10 5H3"}),
        (_Path, {"d": "M12 19H3"}),
        (_Path, {"d": "M14 3v4"}),
        (_Path, {"d": "M16 17v4"}),
        (_Path, {"d": "M21 12h-9"}),
        (_Path, {"d": "M21 19h-5"}),
        (_Path, {"d": "M21 5h-7"}),
        (_Path, {"d": "M8 10v4"}),
        (_Path, {"d": "M8 12H3"}),
    ],
    "sliders-vertical": [
        (_Path, {"d": "M10 8h4"}),
        (_Path, {"d": "M12 21v-9"}),
        (_Path, {"d": "M12 8V3"}),
        (_Path, {"d": "M17 16h4"}),
        (_Path, {"d": "M19 12V3"}),
        (_Path, {"d": "M19 21v-5"}),
        (_Path, {"d": "M3 14h4"}),
        (_Path, {"d": "M5 10V3"}),
        (_Path, {"d": "M5 21v-7"}),
    ],
    "smartphone": [
        (_Rect, {"x": 6, "y": 2, "width": 12, "height": 20, "rx": 2, "ry": 2}),
        (_Path, {"d": "M12 18h.01"}),
    ],
    "smartphone-charging": [
        (_Path, {"d": "M12.667 8 10 12h4l-2.667 4"}),
        (_Rect, {"x": 6, "y": 2, "width": 12, "height": 20, "rx": 2, "ry": 2}),
    ],
    "smartphone-nfc": [
        (_Rect, {"width": 7, "height": 12, "x": 2, "y": 6, "rx": 2}),
        (_Path, {"d": "M13 8.32a7.43 7.43 0 0 1 0 7.36"}),
        (_Path, {"d": "M16.46 6.21a11.76 11.76 0 0 1 0 11.58"}),
        (_Path, {"d": "M19.91 4.1a15.91 15.91 0 0 1 .01 15.8"}),
    ],
    "smartphone-user-round": [
        (_Path, {"d": "M10 18h.01"}),
        (_Path, {"d": "M21 22a4 4 0 0 0-8 0"}),
        (_Path, {"d": "M9 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v4"}),
        (_Circle, {"cx": 17, "cy": 15, "r": 3}),
    ],
    "smile": [
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M16.472 15a6 6 0 0 1-8.943 0"}),
        (_Path, {"d": "M9 10V9"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "smile-plus": [
        (_Path, {"d": "M13.267 2.08a10 10 0 1 0 8.653 8.653"}),
        (_Path, {"d": "M15 10V9"}),
        (_Path, {"d": "M16 5h6"}),
        (_Path, {"d": "M16.472 15a6 6 0 0 1-8.943 0"}),
        (_Path, {"d": "M19 2v6"}),
        (_Path, {"d": "M9 10V9"}),
    ],
    "snail": [
        (_Path, {"d": "M2 13a6 6 0 1 0 12 0 4 4 0 1 0-8 0 2 2 0 0 0 4 0"}),
        (_Circle, {"cx": 10, "cy": 13, "r": 8}),
        (_Path, {"d": "M2 21h12c4.4 0 8-3.6 8-8V7a2 2 0 1 0-4 0v6"}),
        (_Path, {"d": "m18 3 1.1 2.2"}),
        (_Path, {"d": "m22 3-1.1 2.2"}),
    ],
    "snowflake": [
        (_Path, {"d": "m10 20-1.25-2.5L6 18"}),
        (_Path, {"d": "M10 4 8.75 6.5 6 6"}),
        (_Path, {"d": "m14 20 1.25-2.5L18 18"}),
        (_Path, {"d": "m14 4 1.25 2.5L18 6"}),
        (_Path, {"d": "m17 21-3-6h-4"}),
        (_Path, {"d": "m17 3-3 6 1.5 3"}),
        (_Path, {"d": "M2 12h6.5L10 9"}),
        (_Path, {"d": "m20 10-1.5 2 1.5 2"}),
        (_Path, {"d": "M22 12h-6.5L14 15"}),
        (_Path, {"d": "m4 10 1.5 2L4 14"}),
        (_Path, {"d": "m7 21 3-6-1.5-3"}),
        (_Path, {"d": "m7 3 3 6h4"}),
    ],
    "soap-dispenser-droplet": [
        (_Path, {"d": "M10.5 2v4"}),
        (_Path, {"d": "M14 2H7a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M19.29 14.76A6.67 6.67 0 0 1 17 11a6.6 6.6 0 0 1-2.29 3.76c-1.15.92-1.71 2.04-1.71 3.19 0 2.22 1.8 4.05 4 4.05s4-1.83 4-4.05c0-1.16-.57-2.26-1.71-3.19"}),
        (_Path, {"d": "M9.607 21H6a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h7V7a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"}),
    ],
    "sofa": [
        (_Path, {"d": "M20 9V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M2 16a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-5a2 2 0 0 0-4 0v1.5a.5.5 0 0 1-.5.5h-11a.5.5 0 0 1-.5-.5V11a2 2 0 0 0-4 0z"}),
        (_Path, {"d": "M4 18v2"}),
        (_Path, {"d": "M20 18v2"}),
        (_Path, {"d": "M12 4v9"}),
    ],
    "solar-panel": [
        (_Path, {"d": "M11 2h2"}),
        (_Path, {"d": "m14.28 14-4.56 8"}),
        (_Path, {"d": "m21 22-1.558-4H4.558"}),
        (_Path, {"d": "M3 10v2"}),
        (_Path, {"d": "M6.245 15.04A2 2 0 0 1 8 14h12a1 1 0 0 1 .864 1.505l-3.11 5.457A2 2 0 0 1 16 22H4a1 1 0 0 1-.863-1.506z"}),
        (_Path, {"d": "M7 2a4 4 0 0 1-4 4"}),
        (_Path, {"d": "m8.66 7.66 1.41 1.41"}),
    ],
    "sort-asc": [
        (_Path, {"d": "m3 8 4-4 4 4"}),
        (_Path, {"d": "M7 4v16"}),
        (_Path, {"d": "M11 12h4"}),
        (_Path, {"d": "M11 16h7"}),
        (_Path, {"d": "M11 20h10"}),
    ],
    "sort-desc": [
        (_Path, {"d": "m3 16 4 4 4-4"}),
        (_Path, {"d": "M7 20V4"}),
        (_Path, {"d": "M11 4h10"}),
        (_Path, {"d": "M11 8h7"}),
        (_Path, {"d": "M11 12h4"}),
    ],
    "soup": [
        (_Path, {"d": "M11.248 3c.273.1.808.53.747 1.36-.05.83-.938 1.2-.989 2.02-.06.78.333 1.24.727 1.62"}),
        (_Path, {"d": "M16.252 3c.268.1.794.53.745 1.36-.06.83-.923 1.2-.993 2.02-.05.78.338 1.24.725 1.62"}),
        (_Path, {"d": "M19.5 12 22 6"}),
        (_Path, {"d": "M4 12a1 1 0 0 0-.99 1.133A9 9 0 0 0 12 21a9 9 0 0 0 8.99-7.867A1 1 0 0 0 20 12z"}),
        (_Path, {"d": "M6.252 3c.268.1.794.53.745 1.36-.06.83-.923 1.2-.993 2.02-.05.78.338 1.24.735 1.62"}),
        (_Path, {"d": "M7 21h10"}),
    ],
    "space": [
        (_Path, {"d": "M22 17v1c0 .5-.5 1-1 1H3c-.5 0-1-.5-1-1v-1"}),
    ],
    "spade": [
        (_Path, {"d": "M12 18v4"}),
        (_Path, {"d": "M2 14.499a5.5 5.5 0 0 0 9.591 3.675.6.6 0 0 1 .818.001A5.5 5.5 0 0 0 22 14.5c0-2.29-1.5-4-3-5.5l-5.492-5.312a2 2 0 0 0-3-.02L5 8.999c-1.5 1.5-3 3.2-3 5.5"}),
    ],
    "sparkle": [
        (_Path, {"d": "M11.017 2.814a1 1 0 0 1 1.966 0l1.051 5.558a2 2 0 0 0 1.594 1.594l5.558 1.051a1 1 0 0 1 0 1.966l-5.558 1.051a2 2 0 0 0-1.594 1.594l-1.051 5.558a1 1 0 0 1-1.966 0l-1.051-5.558a2 2 0 0 0-1.594-1.594l-5.558-1.051a1 1 0 0 1 0-1.966l5.558-1.051a2 2 0 0 0 1.594-1.594z"}),
    ],
    "sparkles": [
        (_Path, {"d": "M11.017 2.814a1 1 0 0 1 1.966 0l1.051 5.558a2 2 0 0 0 1.594 1.594l5.558 1.051a1 1 0 0 1 0 1.966l-5.558 1.051a2 2 0 0 0-1.594 1.594l-1.051 5.558a1 1 0 0 1-1.966 0l-1.051-5.558a2 2 0 0 0-1.594-1.594l-5.558-1.051a1 1 0 0 1 0-1.966l5.558-1.051a2 2 0 0 0 1.594-1.594z"}),
        (_Path, {"d": "M20 2v4"}),
        (_Path, {"d": "M22 4h-4"}),
        (_Circle, {"cx": 4, "cy": 20, "r": 2}),
    ],
    "speaker": [
        (_Rect, {"width": 16, "height": 20, "x": 4, "y": 2, "rx": 2}),
        (_Path, {"d": "M12 6h.01"}),
        (_Circle, {"cx": 12, "cy": 14, "r": 4}),
        (_Path, {"d": "M12 14h.01"}),
    ],
    "speaker-wave": [
        (_Path, {"d": "M19.114 5.636a9 9 0 0 1 0 12.728M16.463 8.288a5.25 5.25 0 0 1 0 7.424M6.75 8.25l4.72-4.72a.75.75 0 0 1 1.28.53v15.88a.75.75 0 0 1-1.28.53l-4.72-4.72H4.51c-.88 0-1.704-.507-1.938-1.354A9.009 9.009 0 0 1 2.25 12c0-.83.112-1.633.322-2.396C2.806 8.756 3.63 8.25 4.51 8.25H6.75Z"}),
    ],
    "speaker-x-mark": [
        (_Path, {"d": "M17.25 9.75 19.5 12m0 0 2.25 2.25M19.5 12l2.25-2.25M19.5 12l-2.25 2.25m-10.5-6 4.72-4.72a.75.75 0 0 1 1.28.53v15.88a.75.75 0 0 1-1.28.53l-4.72-4.72H4.51c-.88 0-1.704-.507-1.938-1.354A9.009 9.009 0 0 1 2.25 12c0-.83.112-1.633.322-2.396C2.806 8.756 3.63 8.25 4.51 8.25H6.75Z"}),
    ],
    "speech": [
        (_Path, {"d": "M8.8 20v-4.1l1.9.2a2.3 2.3 0 0 0 2.164-2.1V8.3A5.37 5.37 0 0 0 2 8.25c0 2.8.656 3.054 1 4.55a5.8 5.8 0 0 1 .029 2.758L2 20"}),
        (_Path, {"d": "M19.8 17.8a7.5 7.5 0 0 0 .003-10.603"}),
        (_Path, {"d": "M17 15a3.5 3.5 0 0 0-.025-4.975"}),
    ],
    "spell-check": [
        (_Path, {"d": "m20 15-5.5 5.5L12 18"}),
        (_Path, {"d": "m4 16 6-12 5.115 10.23"}),
        (_Path, {"d": "M6 12h8"}),
    ],
    "spell-check-2": [
        (_Path, {"d": "m6 16 6-12 6 12"}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "M4 21c1.1 0 1.1-1 2.3-1s1.1 1 2.3 1c1.1 0 1.1-1 2.3-1 1.1 0 1.1 1 2.3 1 1.1 0 1.1-1 2.3-1 1.1 0 1.1 1 2.3 1 1.1 0 1.1-1 2.3-1"}),
    ],
    "spline": [
        (_Circle, {"cx": 19, "cy": 5, "r": 2}),
        (_Circle, {"cx": 5, "cy": 19, "r": 2}),
        (_Path, {"d": "M5 17A12 12 0 0 1 17 5"}),
    ],
    "spline-pointer": [
        (_Path, {"d": "M12.034 12.681a.498.498 0 0 1 .647-.647l9 3.5a.5.5 0 0 1-.033.943l-3.444 1.068a1 1 0 0 0-.66.66l-1.067 3.443a.5.5 0 0 1-.943.033z"}),
        (_Path, {"d": "M5 17A12 12 0 0 1 17 5"}),
        (_Circle, {"cx": 19, "cy": 5, "r": 2}),
        (_Circle, {"cx": 5, "cy": 19, "r": 2}),
    ],
    "split": [
        (_Path, {"d": "M16 3h5v5"}),
        (_Path, {"d": "M8 3H3v5"}),
        (_Path, {"d": "M12 22v-8.3a4 4 0 0 0-1.172-2.872L3 3"}),
        (_Path, {"d": "m15 9 6-6"}),
    ],
    "split-square-horizontal": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"}),
        (_Path, {"d": "M8 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3"}),
    ],
    "split-square-vertical": [
        (_Path, {"d": "M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"}),
        (_Path, {"d": "M21 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M22 12H2"}),
    ],
    "spool": [
        (_Path, {"d": "M17 13.44 4.442 17.082A2 2 0 0 0 4.982 21H19a2 2 0 0 0 .558-3.921l-1.115-.32A2 2 0 0 1 17 14.837V7.66"}),
        (_Path, {"d": "m7 10.56 12.558-3.642A2 2 0 0 0 19.018 3H5a2 2 0 0 0-.558 3.921l1.115.32A2 2 0 0 1 7 9.163v7.178"}),
    ],
    "sport-shoe": [
        (_Path, {"d": "m15 10.42 4.8-5.07"}),
        (_Path, {"d": "M19 18h3"}),
        (_Path, {"d": "M9.5 22 21.414 9.415A2 2 0 0 0 21.2 6.4l-5.61-4.208A1 1 0 0 0 14 3v2a2 2 0 0 1-1.394 1.906L8.677 8.053A1 1 0 0 0 8 9c-.155 6.393-2.082 9-4 9a2 2 0 0 0 0 4h14"}),
    ],
    "spotlight": [
        (_Path, {"d": "M15.295 19.562 16 22"}),
        (_Path, {"d": "m17 16 3.758 2.098"}),
        (_Path, {"d": "m19 12.5 3.026-.598"}),
        (_Path, {"d": "M7.61 6.3a3 3 0 0 0-3.92 1.3l-1.38 2.79a3 3 0 0 0 1.3 3.91l6.89 3.597a1 1 0 0 0 1.342-.447l3.106-6.211a1 1 0 0 0-.447-1.341z"}),
        (_Path, {"d": "M8 9V2"}),
    ],
    "spray-can": [
        (_Path, {"d": "m12 19 8-3"}),
        (_Path, {"d": "M14 6h-2"}),
        (_Path, {"d": "M18 8.172V5a1 1 0 0 0-1-1h-2a1 1 0 0 0-1 1v3.172"}),
        (_Path, {"d": "m20 11-8 3"}),
        (_Path, {"d": "M20 20a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2v-9a3 3 0 0 1 3-3h2a3 3 0 0 1 3 3z"}),
        (_Path, {"d": "M4 10h.01"}),
        (_Path, {"d": "M4 2h.01"}),
        (_Path, {"d": "M4 6h.01"}),
        (_Path, {"d": "M8 4h.01"}),
        (_Path, {"d": "M8 8h.01"}),
    ],
    "sprout": [
        (_Path, {"d": "M14 9.536V7a4 4 0 0 1 4-4h1.5a.5.5 0 0 1 .5.5V5a4 4 0 0 1-4 4 4 4 0 0 0-4 4c0 2 1 3 1 5a5 5 0 0 1-1 3"}),
        (_Path, {"d": "M4 9a5 5 0 0 1 8 4 5 5 0 0 1-8-4"}),
        (_Path, {"d": "M5 21h14"}),
    ],
    "square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-2-stack": [
        (_Path, {"d": "M16.5 8.25V6a2.25 2.25 0 0 0-2.25-2.25H6A2.25 2.25 0 0 0 3.75 6v8.25A2.25 2.25 0 0 0 6 16.5h2.25m8.25-8.25H18a2.25 2.25 0 0 1 2.25 2.25V18A2.25 2.25 0 0 1 18 20.25h-7.5A2.25 2.25 0 0 1 8.25 18v-1.5m8.25-8.25h-6a2.25 2.25 0 0 0-2.25 2.25v6"}),
    ],
    "square-3-stack-3d": [
        (_Path, {"d": "M6.429 9.75 2.25 12l4.179 2.25m0-4.5 5.571 3 5.571-3m-11.142 0L2.25 7.5 12 2.25l9.75 5.25-4.179 2.25m0 0L21.75 12l-4.179 2.25m0 0 4.179 2.25L12 21.75 2.25 16.5l4.179-2.25m11.142 0-5.571 3-5.571-3"}),
    ],
    "square-activity": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M17 12h-2l-2 5-2-10-2 5H7"}),
    ],
    "square-arrow-down": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 8v8"}),
        (_Path, {"d": "m8 12 4 4 4-4"}),
    ],
    "square-arrow-down-enter": [
        (_Path, {"d": "M12 3v10"}),
        (_Path, {"d": "M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3"}),
        (_Path, {"d": "m8 9 4 4 4-4"}),
    ],
    "square-arrow-down-exit": [
        (_Path, {"d": "M12 11v10"}),
        (_Path, {"d": "M17.67 21H19a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h1.33"}),
        (_Path, {"d": "m8 17 4 4 4-4"}),
    ],
    "square-arrow-down-left": [
        (_Path, {"d": "M15 15H9l6-6"}),
        (_Path, {"d": "M9 15V9"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-arrow-down-left-enter": [
        (_Path, {"d": "M11 7v6h6"}),
        (_Path, {"d": "m20 4-9 9"}),
        (_Path, {"d": "M21 8.67V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h10.33"}),
    ],
    "square-arrow-down-left-exit": [
        (_Path, {"d": "M13 21h6a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v6"}),
        (_Path, {"d": "m3 21 9-9"}),
        (_Path, {"d": "M9 21H3v-6"}),
    ],
    "square-arrow-down-right": [
        (_Path, {"d": "M15 15 9 9"}),
        (_Path, {"d": "M9 15h6V9"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-arrow-down-right-enter": [
        (_Path, {"d": "M13 7v6H7"}),
        (_Path, {"d": "m4 4 9 9"}),
        (_Path, {"d": "M8.67 3H19a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8.67"}),
    ],
    "square-arrow-down-right-exit": [
        (_Path, {"d": "M21 11V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h6"}),
        (_Path, {"d": "m21 21-9-9"}),
        (_Path, {"d": "M21 15v6h-6"}),
    ],
    "square-arrow-left": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m12 8-4 4 4 4"}),
        (_Path, {"d": "M16 12H8"}),
    ],
    "square-arrow-left-enter": [
        (_Path, {"d": "m15 8-4 4 4 4"}),
        (_Path, {"d": "M21 12H11"}),
        (_Path, {"d": "M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v3"}),
    ],
    "square-arrow-left-exit": [
        (_Path, {"d": "M13 12H3"}),
        (_Path, {"d": "M3 17.67V19a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v1.33"}),
        (_Path, {"d": "m7 8-4 4 4 4"}),
    ],
    "square-arrow-out-down-left": [
        (_Path, {"d": "M13 21h6a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v6"}),
        (_Path, {"d": "m3 21 9-9"}),
        (_Path, {"d": "M9 21H3v-6"}),
    ],
    "square-arrow-out-down-right": [
        (_Path, {"d": "M21 11V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h6"}),
        (_Path, {"d": "m21 21-9-9"}),
        (_Path, {"d": "M21 15v6h-6"}),
    ],
    "square-arrow-out-up-left": [
        (_Path, {"d": "M13 3h6a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-6"}),
        (_Path, {"d": "m3 3 9 9"}),
        (_Path, {"d": "M3 9V3h6"}),
    ],
    "square-arrow-out-up-right": [
        (_Path, {"d": "M21 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h6"}),
        (_Path, {"d": "m21 3-9 9"}),
        (_Path, {"d": "M15 3h6v6"}),
    ],
    "square-arrow-right": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "m12 16 4-4-4-4"}),
    ],
    "square-arrow-right-enter": [
        (_Path, {"d": "M3 12h10"}),
        (_Path, {"d": "M3 8V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"}),
        (_Path, {"d": "m9 16 4-4-4-4"}),
    ],
    "square-arrow-right-exit": [
        (_Path, {"d": "M11 12h10"}),
        (_Path, {"d": "m17 16 4-4-4-4"}),
        (_Path, {"d": "M21 6.33V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-1.33"}),
    ],
    "square-arrow-up": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m16 12-4-4-4 4"}),
        (_Path, {"d": "M12 16V8"}),
    ],
    "square-arrow-up-enter": [
        (_Path, {"d": "M12 21V11"}),
        (_Path, {"d": "m16 15-4-4-4 4"}),
        (_Path, {"d": "M8 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"}),
    ],
    "square-arrow-up-exit": [
        (_Path, {"d": "M12 13V3"}),
        (_Path, {"d": "m16 7-4-4-4 4"}),
        (_Path, {"d": "M6.33 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2h-1.33"}),
    ],
    "square-arrow-up-left": [
        (_Path, {"d": "M15 15 9 9"}),
        (_Path, {"d": "M9 15V9h6"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-arrow-up-left-enter": [
        (_Path, {"d": "M15.33 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10.33"}),
        (_Path, {"d": "M17 11h-6v6"}),
        (_Path, {"d": "m20 20-9-9"}),
    ],
    "square-arrow-up-left-exit": [
        (_Path, {"d": "M13 3h6a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-6"}),
        (_Path, {"d": "m3 3 9 9"}),
        (_Path, {"d": "M3 9V3h6"}),
    ],
    "square-arrow-up-right": [
        (_Path, {"d": "M15 15V9H9"}),
        (_Path, {"d": "m9 15 6-6"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-arrow-up-right-enter": [
        (_Path, {"d": "M13 17v-6H7"}),
        (_Path, {"d": "M3 15.33V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H8.67"}),
        (_Path, {"d": "m4 20 9-9"}),
    ],
    "square-arrow-up-right-exit": [
        (_Path, {"d": "M21 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h6"}),
        (_Path, {"d": "m21 3-9 9"}),
        (_Path, {"d": "M15 3h6v6"}),
    ],
    "square-asterisk": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 8v8"}),
        (_Path, {"d": "m8.5 14 7-4"}),
        (_Path, {"d": "m8.5 10 7 4"}),
    ],
    "square-axis-dashed-horizontal": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"}),
        (_Path, {"d": "M21 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
    ],
    "square-axis-dashed-vertical": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"}),
        (_Path, {"d": "M8 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3"}),
    ],
    "square-axis-horizontal": [
        (_Path, {"d": "M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"}),
        (_Path, {"d": "M21 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M22 12H2"}),
    ],
    "square-axis-vertical": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"}),
        (_Path, {"d": "M8 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3"}),
    ],
    "square-bookmark": [
        (_Path, {"d": "M11 3v7.751a.25.25 0 0 0 .407.195l2.28-1.834a.5.5 0 0 1 .627 0l2.28 1.834a.25.25 0 0 0 .406-.195V3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-bottom-dashed-scissors": [
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "m17 17-2.18-2.18"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M9.56 14.44 17 7"}),
        (_Path, {"d": "M9.56 9.56 12 12"}),
        (_Circle, {"cx": 8.5, "cy": 15.5, "r": 1.5}),
        (_Circle, {"cx": 8.5, "cy": 8.5, "r": 1.5}),
    ],
    "square-centerline-dashed-horizontal": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"}),
        (_Path, {"d": "M8 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3"}),
    ],
    "square-centerline-dashed-vertical": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"}),
        (_Path, {"d": "M21 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
    ],
    "square-chart-gantt": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 8h7"}),
        (_Path, {"d": "M8 12h6"}),
        (_Path, {"d": "M11 16h5"}),
    ],
    "square-check": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
    ],
    "square-check-big": [
        (_Path, {"d": "M21 10.656V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h12.344"}),
        (_Path, {"d": "m9 11 3 3L22 4"}),
    ],
    "square-chevron-down": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m16 10-4 4-4-4"}),
    ],
    "square-chevron-left": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m14 16-4-4 4-4"}),
    ],
    "square-chevron-right": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m10 8 4 4-4 4"}),
    ],
    "square-chevron-up": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m8 14 4-4 4 4"}),
    ],
    "square-chevrons-down": [
        (_Path, {"d": "m9 14 3 3 3-3"}),
        (_Path, {"d": "m9 8 3 3 3-3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-chevrons-left": [
        (_Path, {"d": "m10 9-3 3 3 3"}),
        (_Path, {"d": "m16 9-3 3 3 3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-chevrons-right": [
        (_Path, {"d": "m14 15 3-3-3-3"}),
        (_Path, {"d": "m8 15 3-3-3-3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-chevrons-up": [
        (_Path, {"d": "m15 10-3-3-3 3"}),
        (_Path, {"d": "m15 16-3-3-3 3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-code": [
        (_Path, {"d": "m10 9-3 3 3 3"}),
        (_Path, {"d": "m14 15 3-3-3-3"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-dashed": [
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M9 3h1"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M21 14v1"}),
    ],
    "square-dashed-bottom": [
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M14 21h1"}),
    ],
    "square-dashed-bottom-code": [
        (_Path, {"d": "M10 9.5 8 12l2 2.5"}),
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "m14 9.5 2 2.5-2 2.5"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M9 21h1"}),
    ],
    "square-dashed-kanban": [
        (_Path, {"d": "M8 7v7"}),
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M16 7v9"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M9 3h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M21 14v1"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 9v1"}),
    ],
    "square-dashed-mouse-pointer": [
        (_Path, {"d": "M12.034 12.681a.498.498 0 0 1 .647-.647l9 3.5a.5.5 0 0 1-.033.943l-3.444 1.068a1 1 0 0 0-.66.66l-1.067 3.443a.5.5 0 0 1-.943.033z"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M9 3h1"}),
        (_Path, {"d": "M9 21h2"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M21 9v2"}),
        (_Path, {"d": "M3 14v1"}),
    ],
    "square-dashed-plus": [
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M9 3h1"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M21 14v1"}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "M12 8v8"}),
    ],
    "square-dashed-search": [
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "m21 21-1.875-1.875"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M9 3h1"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 3}),
    ],
    "square-dashed-text": [
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 14v1"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M7 12h10"}),
        (_Path, {"d": "M7 16h6"}),
        (_Path, {"d": "M7 8h8"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M9 3h1"}),
    ],
    "square-dashed-top-solid": [
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M21 14v1"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M9 21h1"}),
    ],
    "square-dashed-x": [
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 14v1"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "m9 15 6-6"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M9 3h1"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "square-dashed-x-corner": [
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "m16 16 5 5"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "m21 16-5 5"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M9 3h1"}),
    ],
    "square-dimensions": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 7H7v5"}),
        (_Path, {"d": "M12 17h5v-5"}),
    ],
    "square-divide": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Line, {"x1": 8, "x2": 16, "y1": 12, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12, "y1": 16, "y2": 16}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 8}),
    ],
    "square-dot": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
    ],
    "square-equal": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 10h10"}),
        (_Path, {"d": "M7 14h10"}),
    ],
    "square-exclamation-point": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Line, {"x1": 12, "x2": 12, "y1": 8, "y2": 12}),
        (_Line, {"x1": 12, "x2": 12.01, "y1": 16, "y2": 16}),
    ],
    "square-function": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "M9 17c2 0 2.8-1 2.8-2.8V10c0-2 1-3.3 3.2-3"}),
        (_Path, {"d": "M9 11.2h5.7"}),
    ],
    "square-gantt-chart": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 8h7"}),
        (_Path, {"d": "M8 12h6"}),
        (_Path, {"d": "M11 16h5"}),
    ],
    "square-kanban": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 7v7"}),
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M16 7v9"}),
    ],
    "square-kanban-plus": [
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M12.354 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v7.354"}),
        (_Path, {"d": "M15 18h6"}),
        (_Path, {"d": "M16 7v4.536"}),
        (_Path, {"d": "M18 21v-6"}),
        (_Path, {"d": "M8 7v7"}),
    ],
    "square-letter-a": [
        (_Path, {"d": "m8 16 3.453-7.648a.6.6 0 0 1 1.094 0L16 16"}),
        (_Path, {"d": "M15 14H9"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-b": [
        (_Path, {"d": "M9 12h4.846a2.24 2.24 0 0 1 1.523.586 2 2 0 0 1 .001 2.828 2.24 2.24 0 0 1-1.524.586H9.5a.5.5 0 0 1-.5-.5v-7a.5.5 0 0 1 .5-.5H13a2 2 0 0 1 0 4"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-letter-c": [
        (_Path, {"d": "M15 9.354a4 4 0 1 0 0 5.292"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-d": [
        (_Path, {"d": "M12 8a4 4 0 0 1 0 8H9.412A.41.41 0 0 1 9 15.588V8.412A.41.41 0 0 1 9.412 8z"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-e": [
        (_Path, {"d": "M15 8H9.5a.5.5 0 0 0-.5.5v7a.5.5 0 0 0 .5.5H15"}),
        (_Path, {"d": "M9 12h4"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-f": [
        (_Path, {"d": "M9 16V8.5a.5.5 0 0 1 .5-.5H15"}),
        (_Path, {"d": "M9 12h4"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-g": [
        (_Path, {"d": "M12.5 12H15v2.268a.88.88 0 0 1-.263.65A4 4 0 1 1 12 8h2.5"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-h": [
        (_Path, {"d": "M9 16V8"}),
        (_Path, {"d": "M15 16V8"}),
        (_Path, {"d": "M9 12h6"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-i": [
        (_Path, {"d": "M12 16V8"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-j": [
        (_Path, {"d": "M14 8v5.5a1 1 0 0 1-5 0V13"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-k": [
        (_Path, {"d": "M9 16V8"}),
        (_Path, {"d": "m11 12 4 4"}),
        (_Path, {"d": "m15 8-6 6"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-l": [
        (_Path, {"d": "M9 8v7.5a.5.5 0 0 0 .5.5H15"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-m": [
        (_Path, {"d": "M8 16.001v-7.5a.5.5 0 0 1 .9-.3l2.7 3.599a.5.5 0 0 0 .8 0l2.7-3.6a.5.5 0 0 1 .9.3v7.501"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-n": [
        (_Path, {"d": "M9 16V8.576a.496.496 0 0 1 .937-.243l4.126 7.43A.496.496 0 0 0 15 15.52V8"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-letter-o": [
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-p": [
        (_Path, {"d": "M9 12h4a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V16"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-p-off": [
        (_Path, {"d": "M12 12h1a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V9"}),
        (_Path, {"d": "M15.343 21H5a2 2 0 0 1-2-2V8.657"}),
        (_Path, {"d": "M22 22 2 2"}),
        (_Path, {"d": "M3.586 3.586A2 2 0 0 1 5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-.586 1.414"}),
        (_Path, {"d": "M9 14.657V16"}),
    ],
    "square-letter-q": [
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Path, {"d": "m16 16-2.5-2.5"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-r": [
        (_Path, {"d": "m11 12 4 4"}),
        (_Path, {"d": "M9 12h4a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V16"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-s": [
        (_Path, {"d": "M14.5 8H11a2 2 0 1 0 0 4h2a2 2 0 1 1 0 4H9"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-letter-t": [
        (_Path, {"d": "M12 16V8"}),
        (_Path, {"d": "M9 8h6"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-letter-u": [
        (_Path, {"d": "M15 8v5a3 3 0 1 1-6 0V8"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-v": [
        (_Path, {"d": "m9 8 2.525 7.66a.5.5 0 0 0 .95 0L15 8"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-w": [
        (_Path, {"d": "m16 8-1.591 7.598a.497.497 0 0 1-.97.038l-.96-3.276a.5.5 0 0 0-.959 0l-.96 3.276a.496.496 0 0 1-.969-.038L8 8"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-letter-x": [
        (_Path, {"d": "m9 16 6-8"}),
        (_Path, {"d": "m9 8 6 8"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-letter-y": [
        (_Path, {"d": "m9 8 3 4 3-4"}),
        (_Path, {"d": "M12 12v4"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-letter-z": [
        (_Path, {"d": "M9 8h5.501a.5.5 0 0 1 .37.836L9.13 15.164A.5.5 0 0 0 9.5 16H15"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-library": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 7v10"}),
        (_Path, {"d": "M11 7v10"}),
        (_Path, {"d": "m15 7 2 10"}),
    ],
    "square-list": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M12 12h4"}),
        (_Path, {"d": "M12 16h4"}),
        (_Path, {"d": "M12 8h4"}),
        (_Path, {"d": "M8 12h.01"}),
        (_Path, {"d": "M8 16h.01"}),
        (_Path, {"d": "M8 8h.01"}),
    ],
    "square-m": [
        (_Path, {"d": "M8 16.001v-7.5a.5.5 0 0 1 .9-.3l2.7 3.599a.5.5 0 0 0 .8 0l2.7-3.6a.5.5 0 0 1 .9.3v7.501"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-menu": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 8h10"}),
        (_Path, {"d": "M7 12h10"}),
        (_Path, {"d": "M7 16h10"}),
    ],
    "square-minus": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 12h8"}),
    ],
    "square-mouse-pointer": [
        (_Path, {"d": "M12.034 12.681a.498.498 0 0 1 .647-.647l9 3.5a.5.5 0 0 1-.033.943l-3.444 1.068a1 1 0 0 0-.66.66l-1.067 3.443a.5.5 0 0 1-.943.033z"}),
        (_Path, {"d": "M21 11V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h6"}),
    ],
    "square-off": [
        (_Path, {"d": "M20.4 20.4a2 2 0 0 1-1.4.6H5a2 2 0 0 1-2-2V5a2 2 0 0 1 .59-1.41"}),
        (_Path, {"d": "M21 15.3V5a2 2 0 0 0-2-2H8.7"}),
        (_Path, {"d": "M22 22 2 2"}),
    ],
    "square-padding": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M14 17h-4"}),
        (_Path, {"d": "M14 7h-4"}),
        (_Path, {"d": "M17 14v-4"}),
        (_Path, {"d": "M7 14v-4"}),
    ],
    "square-padding-bottom": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M8 17h8"}),
    ],
    "square-padding-horizontal": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M17 16V8"}),
        (_Path, {"d": "M7 16V8"}),
    ],
    "square-padding-left": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M7 16V8"}),
    ],
    "square-padding-right": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M17 16V8"}),
    ],
    "square-padding-top": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M8 7h8"}),
    ],
    "square-padding-vertical": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M8 17h8"}),
        (_Path, {"d": "M8 7h8"}),
    ],
    "square-parking": [
        (_Path, {"d": "M9 12h4a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V16"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-parking-off": [
        (_Path, {"d": "M12 12h1a2 2 0 0 0 0-4H9.5a.5.5 0 0 0-.5.5V9"}),
        (_Path, {"d": "M15.343 21H5a2 2 0 0 1-2-2V8.657"}),
        (_Path, {"d": "M22 22 2 2"}),
        (_Path, {"d": "M3.586 3.586A2 2 0 0 1 5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-.586 1.414"}),
        (_Path, {"d": "M9 14.657V16"}),
    ],
    "square-pause": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Line, {"x1": 10, "x2": 10, "y1": 15, "y2": 9}),
        (_Line, {"x1": 14, "x2": 14, "y1": 15, "y2": 9}),
    ],
    "square-pen": [
        (_Path, {"d": "M12 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"}),
        (_Path, {"d": "M18.375 2.625a1 1 0 0 1 3 3l-9.013 9.014a2 2 0 0 1-.853.505l-2.873.84a.5.5 0 0 1-.62-.62l.84-2.873a2 2 0 0 1 .506-.852z"}),
    ],
    "square-percent": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "M9 9h.01"}),
        (_Path, {"d": "M15 15h.01"}),
    ],
    "square-pi": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 7h10"}),
        (_Path, {"d": "M10 7v10"}),
        (_Path, {"d": "M16 17a2 2 0 0 1-2-2V7"}),
    ],
    "square-pilcrow": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M12 12H9.5a2.5 2.5 0 0 1 0-5H17"}),
        (_Path, {"d": "M12 7v10"}),
        (_Path, {"d": "M16 7v10"}),
    ],
    "square-play": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M9 9.003a1 1 0 0 1 1.517-.859l4.997 2.997a1 1 0 0 1 0 1.718l-4.997 2.997A1 1 0 0 1 9 14.996z"}),
    ],
    "square-plus": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 12h8"}),
        (_Path, {"d": "M12 8v8"}),
    ],
    "square-plus-corner": [
        (_Path, {"d": "M12.354 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v7.354"}),
        (_Path, {"d": "M15 18h6"}),
        (_Path, {"d": "M18 15v6"}),
    ],
    "square-power": [
        (_Path, {"d": "M12 7v4"}),
        (_Path, {"d": "M7.998 9.003a5 5 0 1 0 8-.005"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-radical": [
        (_Path, {"d": "M7 12h2l2 5 2-10h4"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-round-corner": [
        (_Path, {"d": "M21 11a8 8 0 0 0-8-8"}),
        (_Path, {"d": "M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"}),
    ],
    "square-scissors": [
        (_Path, {"d": "m17 17-2.18-2.18"}),
        (_Path, {"d": "M9.56 14.44 17 7"}),
        (_Path, {"d": "M9.56 9.56 12 12"}),
        (_Circle, {"cx": 8.5, "cy": 15.5, "r": 1.5}),
        (_Circle, {"cx": 8.5, "cy": 8.5, "r": 1.5}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-sigma": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Path, {"d": "M15 9a1 1 0 0 0-.999-1H9.499a.5.5 0 0 0-.416.777l1.774 2.67a1 1 0 0 1 0 1.107l-1.774 2.67a.5.5 0 0 0 .416.776h4.602a.9.9 0 0 0 .9-.9"}),
    ],
    "square-slash": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Line, {"x1": 9, "x2": 15, "y1": 15, "y2": 9}),
    ],
    "square-sparkles": [
        (_Path, {"d": "M11 15H7"}),
        (_Path, {"d": "M15.41 2.49a.6.6 0 0 1 1.18 0l.63 3.334a1.2 1.2 0 0 0 .956.955l3.334.631a.6.6 0 0 1 0 1.18l-3.334.63a1.2 1.2 0 0 0-.955.956l-.631 3.334a.6.6 0 0 1-1.18 0l-.63-3.334a1.2 1.2 0 0 0-.956-.955L10.49 8.59a.6.6 0 0 1 0-1.18l3.334-.63a1.2 1.2 0 0 0 .955-.956z"}),
        (_Path, {"d": "M21 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h6"}),
        (_Path, {"d": "M9 13v4"}),
    ],
    "square-split-horizontal": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"}),
        (_Path, {"d": "M8 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3"}),
    ],
    "square-split-vertical": [
        (_Path, {"d": "M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"}),
        (_Path, {"d": "M21 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v3"}),
        (_Path, {"d": "M22 12H2"}),
    ],
    "square-square": [
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (_Rect, {"x": 8, "y": 8, "width": 8, "height": 8, "rx": 1}),
    ],
    "square-stack": [
        (_Path, {"d": "M4 10c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h4c1.1 0 2 .9 2 2"}),
        (_Path, {"d": "M10 16c-1.1 0-2-.9-2-2v-4c0-1.1.9-2 2-2h4c1.1 0 2 .9 2 2"}),
        (_Rect, {"width": 8, "height": 8, "x": 14, "y": 14, "rx": 2}),
    ],
    "square-star": [
        (_Path, {"d": "M11.035 7.69a1 1 0 0 1 1.909.024l.737 1.452a1 1 0 0 0 .737.535l1.634.256a1 1 0 0 1 .588 1.806l-1.172 1.168a1 1 0 0 0-.282.866l.259 1.613a1 1 0 0 1-1.541 1.134l-1.465-.75a1 1 0 0 0-.912 0l-1.465.75a1 1 0 0 1-1.539-1.133l.258-1.613a1 1 0 0 0-.282-.866l-1.156-1.153a1 1 0 0 1 .572-1.822l1.633-.256a1 1 0 0 0 .737-.535z"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "square-stop": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
    ],
    "square-terminal": [
        (_Path, {"d": "m7 11 2-2-2-2"}),
        (_Path, {"d": "M11 13h4"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
    ],
    "square-text": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 8h8"}),
        (_Path, {"d": "M7 12h10"}),
        (_Path, {"d": "M7 16h6"}),
    ],
    "square-text-align-bottom-center": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 13h8"}),
        (_Path, {"d": "M10 17h4"}),
    ],
    "square-text-align-bottom-left": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 13h8"}),
        (_Path, {"d": "M7 17h3"}),
    ],
    "square-text-align-bottom-right": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 13h8"}),
        (_Path, {"d": "M13 17h4"}),
    ],
    "square-text-align-middle-center": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 10h8"}),
        (_Path, {"d": "M10 14h4"}),
    ],
    "square-text-align-middle-left": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 10h8"}),
        (_Path, {"d": "M7 14h3"}),
    ],
    "square-text-align-middle-right": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 10h8"}),
        (_Path, {"d": "M13 14h4"}),
    ],
    "square-text-align-top-center": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M8 7h8"}),
        (_Path, {"d": "M10 11h4"}),
    ],
    "square-text-align-top-left": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 7h8"}),
        (_Path, {"d": "M7 11h3"}),
    ],
    "square-text-align-top-right": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M9 7h8"}),
        (_Path, {"d": "M13 11h4"}),
    ],
    "square-user": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "M7 21v-2a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v2"}),
    ],
    "square-user-round": [
        (_Path, {"d": "M18 21a6 6 0 0 0-12 0"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 4}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "square-x": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "squares-2x2": [
        (_Path, {"d": "M3.75 6A2.25 2.25 0 0 1 6 3.75h2.25A2.25 2.25 0 0 1 10.5 6v2.25a2.25 2.25 0 0 1-2.25 2.25H6a2.25 2.25 0 0 1-2.25-2.25V6ZM3.75 15.75A2.25 2.25 0 0 1 6 13.5h2.25a2.25 2.25 0 0 1 2.25 2.25V18a2.25 2.25 0 0 1-2.25 2.25H6A2.25 2.25 0 0 1 3.75 18v-2.25ZM13.5 6a2.25 2.25 0 0 1 2.25-2.25H18A2.25 2.25 0 0 1 20.25 6v2.25A2.25 2.25 0 0 1 18 10.5h-2.25a2.25 2.25 0 0 1-2.25-2.25V6ZM13.5 15.75a2.25 2.25 0 0 1 2.25-2.25H18a2.25 2.25 0 0 1 2.25 2.25V18A2.25 2.25 0 0 1 18 20.25h-2.25A2.25 2.25 0 0 1 13.5 18v-2.25Z"}),
    ],
    "squares-exclude": [
        (_Path, {"d": "M16 12v2a2 2 0 0 1-2 2H9a1 1 0 0 0-1 1v3a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V10a2 2 0 0 0-2-2"}),
        (_Path, {"d": "M4 16a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v3a1 1 0 0 1-1 1h-5a2 2 0 0 0-2 2v2"}),
    ],
    "squares-intersect": [
        (_Path, {"d": "M10 22a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M14 2a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M16 22h-2"}),
        (_Path, {"d": "M2 10V8"}),
        (_Path, {"d": "M2 4a2 2 0 0 1 2-2"}),
        (_Path, {"d": "M20 8a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M22 14v2"}),
        (_Path, {"d": "M22 20a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M4 16a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M8 10a2 2 0 0 1 2-2h5a1 1 0 0 1 1 1v5a2 2 0 0 1-2 2H9a1 1 0 0 1-1-1z"}),
        (_Path, {"d": "M8 2h2"}),
    ],
    "squares-plus": [
        (_Path, {"d": "M13.5 16.875h3.375m0 0h3.375m-3.375 0V13.5m0 3.375v3.375M6 10.5h2.25a2.25 2.25 0 0 0 2.25-2.25V6a2.25 2.25 0 0 0-2.25-2.25H6A2.25 2.25 0 0 0 3.75 6v2.25A2.25 2.25 0 0 0 6 10.5Zm0 9.75h2.25A2.25 2.25 0 0 0 10.5 18v-2.25a2.25 2.25 0 0 0-2.25-2.25H6a2.25 2.25 0 0 0-2.25 2.25V18A2.25 2.25 0 0 0 6 20.25Zm9.75-9.75H18a2.25 2.25 0 0 0 2.25-2.25V6A2.25 2.25 0 0 0 18 3.75h-2.25A2.25 2.25 0 0 0 13.5 6v2.25a2.25 2.25 0 0 0 2.25 2.25Z"}),
    ],
    "squares-subtract": [
        (_Path, {"d": "M10 22a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M16 22h-2"}),
        (_Path, {"d": "M16 4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h3a1 1 0 0 0 1-1v-5a2 2 0 0 1 2-2h5a1 1 0 0 0 1-1z"}),
        (_Path, {"d": "M20 8a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M22 14v2"}),
        (_Path, {"d": "M22 20a2 2 0 0 1-2 2"}),
    ],
    "squares-unite": [
        (_Path, {"d": "M4 16a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v3a1 1 0 0 0 1 1h3a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10a2 2 0 0 1-2-2v-3a1 1 0 0 0-1-1z"}),
    ],
    "squircle": [
        (_Path, {"d": "M12 3c7.2 0 9 1.8 9 9s-1.8 9-9 9-9-1.8-9-9 1.8-9 9-9"}),
    ],
    "squircle-dashed": [
        (_Path, {"d": "M13.77 3.043a34 34 0 0 0-3.54 0"}),
        (_Path, {"d": "M13.771 20.956a33 33 0 0 1-3.541.001"}),
        (_Path, {"d": "M20.18 17.74c-.51 1.15-1.29 1.93-2.439 2.44"}),
        (_Path, {"d": "M20.18 6.259c-.51-1.148-1.291-1.929-2.44-2.438"}),
        (_Path, {"d": "M20.957 10.23a33 33 0 0 1 0 3.54"}),
        (_Path, {"d": "M3.043 10.23a34 34 0 0 0 .001 3.541"}),
        (_Path, {"d": "M6.26 20.179c-1.15-.508-1.93-1.29-2.44-2.438"}),
        (_Path, {"d": "M6.26 3.82c-1.149.51-1.93 1.291-2.44 2.44"}),
    ],
    "squirrel": [
        (_Path, {"d": "M15.236 22a3 3 0 0 0-2.2-5"}),
        (_Path, {"d": "M16 20a3 3 0 0 1 3-3h1a2 2 0 0 0 2-2v-2a4 4 0 0 0-4-4V4"}),
        (_Path, {"d": "M18 13h.01"}),
        (_Path, {"d": "M18 6a4 4 0 0 0-4 4 7 7 0 0 0-7 7c0-5 4-5 4-10.5a4.5 4.5 0 1 0-9 0 2.5 2.5 0 0 0 5 0C7 10 3 11 3 17c0 2.8 2.2 5 5 5h10"}),
    ],
    "stairs-arrow-down-left": [
        (_Path, {"d": "M2 21h4a1 1 0 0 0 1-1v-3a1 1 0 0 1 1-1h3a1 1 0 0 0 1-1v-3a1 1 0 0 1 1-1h3a1 1 0 0 0 1-1V7a1 1 0 0 1 1-1h4"}),
        (_Path, {"d": "m3 9 6-6"}),
        (_Path, {"d": "M7 9H3V5"}),
    ],
    "stairs-arrow-up-right": [
        (_Path, {"d": "M2 21h4a1 1 0 0 0 1-1v-3a1 1 0 0 1 1-1h3a1 1 0 0 0 1-1v-3a1 1 0 0 1 1-1h3a1 1 0 0 0 1-1V7a1 1 0 0 1 1-1h4"}),
        (_Path, {"d": "M5 3h4v4"}),
        (_Path, {"d": "M9 3 3 9"}),
    ],
    "stamp": [
        (_Path, {"d": "M14 13V8.5C14 7 15 7 15 5a3 3 0 0 0-6 0c0 2 1 2 1 3.5V13"}),
        (_Path, {"d": "M20 15.5a2.5 2.5 0 0 0-2.5-2.5h-11A2.5 2.5 0 0 0 4 15.5V17a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1z"}),
        (_Path, {"d": "M5 22h14"}),
    ],
    "star": [
        (_Path, {"d": "M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.12 2.12 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.12 2.12 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.12 2.12 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.12 2.12 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.12 2.12 0 0 0 1.597-1.16z"}),
    ],
    "star-check": [
        (_Path, {"d": "m19.06 12.501 2.78-2.707a.53.53 0 0 0-.294-.905l-5.166-.755a2.1 2.1 0 0 1-1.595-1.16l-2.31-4.68a.53.53 0 0 0-.95.001L9.216 6.974a2.1 2.1 0 0 1-1.597 1.16l-5.165.755a.53.53 0 0 0-.294.906l3.736 3.637a2.1 2.1 0 0 1 .611 1.879l-.88 5.139a.53.53 0 0 0 .769.56l4.617-2.428.027-.014"}),
        (_Path, {"d": "m15 18 2 2 4-4"}),
    ],
    "star-half": [
        (_Path, {"d": "M12 18.338a2.1 2.1 0 0 0-.987.244L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.12 2.12 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.12 2.12 0 0 0 1.597-1.16l2.309-4.679A.53.53 0 0 1 12 2"}),
    ],
    "star-minus": [
        (_Path, {"d": "M15 18h6"}),
        (_Path, {"d": "M17.688 14a2.1 2.1 0 0 1 .416-.568l3.736-3.638a.53.53 0 0 0-.294-.905l-5.166-.755a2.1 2.1 0 0 1-1.595-1.16l-2.31-4.68a.53.53 0 0 0-.95.001L9.216 6.974a2.1 2.1 0 0 1-1.597 1.16l-5.165.755a.53.53 0 0 0-.294.906l3.736 3.637a2.1 2.1 0 0 1 .611 1.879l-.88 5.139a.53.53 0 0 0 .769.56l4.617-2.428.027-.014"}),
    ],
    "star-off": [
        (_Path, {"d": "m10.344 4.688 1.181-2.393a.53.53 0 0 1 .95 0l2.31 4.679a2.12 2.12 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.237 3.152"}),
        (_Path, {"d": "m17.945 17.945.43 2.505a.53.53 0 0 1-.771.56l-4.618-2.428a2.12 2.12 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.12 2.12 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a8 8 0 0 0 .4-.099"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "star-plus": [
        (_Path, {"d": "M11.013 18.582 6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.12 2.12 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.12 2.12 0 0 0 1.597-1.16l2.309-4.679a.53.53 0 0 1 .95 0l2.31 4.679a2.12 2.12 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904L20 11.5"}),
        (_Path, {"d": "M15 18h6"}),
        (_Path, {"d": "M18 15v6"}),
    ],
    "star-x": [
        (_Path, {"d": "m15.5 15.5 5 5"}),
        (_Path, {"d": "m20.063 11.525 1.777-1.731a.53.53 0 0 0-.294-.905l-5.166-.755a2.1 2.1 0 0 1-1.595-1.16l-2.31-4.68a.53.53 0 0 0-.95.001L9.216 6.974a2.1 2.1 0 0 1-1.597 1.16l-5.165.755a.53.53 0 0 0-.294.906l3.736 3.637a2.1 2.1 0 0 1 .611 1.879l-.88 5.139a.53.53 0 0 0 .769.56l4.617-2.428a2.1 2.1 0 0 1 .987-.243 2 2 0 0 1 .132.004"}),
        (_Path, {"d": "m20.5 15.5-5 5"}),
    ],
    "stars": [
        (_Path, {"d": "M11.017 2.814a1 1 0 0 1 1.966 0l1.051 5.558a2 2 0 0 0 1.594 1.594l5.558 1.051a1 1 0 0 1 0 1.966l-5.558 1.051a2 2 0 0 0-1.594 1.594l-1.051 5.558a1 1 0 0 1-1.966 0l-1.051-5.558a2 2 0 0 0-1.594-1.594l-5.558-1.051a1 1 0 0 1 0-1.966l5.558-1.051a2 2 0 0 0 1.594-1.594z"}),
        (_Path, {"d": "M20 2v4"}),
        (_Path, {"d": "M22 4h-4"}),
        (_Circle, {"cx": 4, "cy": 20, "r": 2}),
    ],
    "steering-wheel": [
        (_Path, {"d": "M10.07 11.483 2.341 9.412"}),
        (_Path, {"d": "M12 22v-8"}),
        (_Path, {"d": "m13.933 11.483 7.728-2.071"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "step-back": [
        (_Path, {"d": "M13.971 4.285A2 2 0 0 1 17 6v12a2 2 0 0 1-3.029 1.715l-9.997-5.998a2 2 0 0 1-.003-3.432z"}),
        (_Path, {"d": "M21 20V4"}),
    ],
    "step-forward": [
        (_Path, {"d": "M10.029 4.285A2 2 0 0 0 7 6v12a2 2 0 0 0 3.029 1.715l9.997-5.998a2 2 0 0 0 .003-3.432z"}),
        (_Path, {"d": "M3 4v16"}),
    ],
    "stethoscope": [
        (_Path, {"d": "M11 2v2"}),
        (_Path, {"d": "M5 2v2"}),
        (_Path, {"d": "M5 3H4a2 2 0 0 0-2 2v4a6 6 0 0 0 12 0V5a2 2 0 0 0-2-2h-1"}),
        (_Path, {"d": "M8 15a6 6 0 0 0 12 0v-3"}),
        (_Circle, {"cx": 20, "cy": 10, "r": 2}),
    ],
    "sticker": [
        (_Path, {"d": "M21 9a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 15 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2z"}),
        (_Path, {"d": "M15 3v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 13h.01"}),
        (_Path, {"d": "M16 13h.01"}),
        (_Path, {"d": "M10 16s.8 1 2 1c1.3 0 2-1 2-1"}),
    ],
    "sticky-note": [
        (_Path, {"d": "M21 9a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 15 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2z"}),
        (_Path, {"d": "M15 3v5a1 1 0 0 0 1 1h5"}),
    ],
    "sticky-note-check": [
        (_Path, {"d": "m15 19 2 2 4-4"}),
        (_Path, {"d": "M15 3v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M21 13V9a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 15 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h6.5"}),
    ],
    "sticky-note-minus": [
        (_Path, {"d": "M15 3v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M21 14V9a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 15 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7.35"}),
        (_Path, {"d": "M21 18h-6"}),
    ],
    "sticky-note-off": [
        (_Path, {"d": "M15 3v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M3.586 3.586A2 2 0 0 0 3 5v14a2 2 0 0 0 2 2h14a2 2 0 0 0 1.414-.586"}),
        (_Path, {"d": "M8.656 3H15a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 21 9v6.344"}),
    ],
    "sticky-note-plus": [
        (_Path, {"d": "M15 3v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M18 15v6"}),
        (_Path, {"d": "M21 12.356V9a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 15 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7.355"}),
        (_Path, {"d": "M21 18h-6"}),
    ],
    "sticky-note-x": [
        (_Path, {"d": "M15 3v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "m16 16 5 5"}),
        (_Path, {"d": "M21 12V9a2.4 2.4 0 0 0-.706-1.706l-3.588-3.588A2.4 2.4 0 0 0 15 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h7"}),
        (_Path, {"d": "m21 16-5 5"}),
    ],
    "sticky-notes": [
        (_Path, {"d": "M10 8a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 16 14v6a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V10a2 2 0 0 1 2-2z"}),
        (_Path, {"d": "M10 8v5a1 1 0 0 0 1 1h5"}),
        (_Path, {"d": "M8 4a2 2 0 0 1 2-2h6a2.4 2.4 0 0 1 1.706.706l3.588 3.588A2.4 2.4 0 0 1 22 8v6a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M16 2v5a1 1 0 0 0 1 1h5"}),
    ],
    "stone": [
        (_Path, {"d": "M11.264 2.205A4 4 0 0 0 6.42 4.211l-4 8a4 4 0 0 0 1.359 5.117l6 4a4 4 0 0 0 4.438 0l6-4a4 4 0 0 0 1.576-4.592l-2-6a4 4 0 0 0-2.53-2.53z"}),
        (_Path, {"d": "M11.99 22 14 12l7.822 3.184"}),
        (_Path, {"d": "M14 12 8.47 2.302"}),
    ],
    "stop": [
        (_Path, {"d": "M5.25 7.5A2.25 2.25 0 0 1 7.5 5.25h9a2.25 2.25 0 0 1 2.25 2.25v9a2.25 2.25 0 0 1-2.25 2.25h-9a2.25 2.25 0 0 1-2.25-2.25v-9Z"}),
    ],
    "stop-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Rect, {"x": 9, "y": 9, "width": 6, "height": 6, "rx": 1}),
    ],
    "store": [
        (_Path, {"d": "M15 21v-5a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v5"}),
        (_Path, {"d": "M17.774 10.31a1.12 1.12 0 0 0-1.549 0 2.5 2.5 0 0 1-3.451 0 1.12 1.12 0 0 0-1.548 0 2.5 2.5 0 0 1-3.452 0 1.12 1.12 0 0 0-1.549 0 2.5 2.5 0 0 1-3.77-3.248l2.889-4.184A2 2 0 0 1 7 2h10a2 2 0 0 1 1.653.873l2.895 4.192a2.5 2.5 0 0 1-3.774 3.244"}),
        (_Path, {"d": "M4 10.95V19a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8.05"}),
    ],
    "stretch-horizontal": [
        (_Rect, {"width": 20, "height": 6, "x": 2, "y": 4, "rx": 2}),
        (_Rect, {"width": 20, "height": 6, "x": 2, "y": 14, "rx": 2}),
    ],
    "stretch-vertical": [
        (_Rect, {"width": 6, "height": 20, "x": 4, "y": 2, "rx": 2}),
        (_Rect, {"width": 6, "height": 20, "x": 14, "y": 2, "rx": 2}),
    ],
    "strikethrough": [
        (_Path, {"d": "M16 4H9a3 3 0 0 0-2.83 4"}),
        (_Path, {"d": "M14 12a4 4 0 0 1 0 8H6"}),
        (_Line, {"x1": 4, "x2": 20, "y1": 12, "y2": 12}),
    ],
    "stroke-line-cap-butt": [
        (_Path, {"d": "M14 12h2"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M2 4h18a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2"}),
        (_Path, {"d": "M20 12h2"}),
        (_Path, {"d": "M8 12h2"}),
    ],
    "stroke-line-cap-round": [
        (_Path, {"d": "M13.99 12H14"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M2 4h12a8 8 0 0 1 0 16H2"}),
        (_Path, {"d": "M8 12h2"}),
    ],
    "stroke-line-cap-square": [
        (_Path, {"d": "M13.99 12H14"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M2 4h18a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2"}),
        (_Path, {"d": "M8 12h2"}),
    ],
    "stroke-line-join-bevel": [
        (_Path, {"d": "M11 21v-2.002"}),
        (_Path, {"d": "M3 3h8.002a2.4 2.4 0 0 1 1.704.706l7.588 7.588A2.4 2.4 0 0 1 21 12.998V21"}),
        (_Path, {"d": "M5 13H3"}),
        (_Path, {"d": "M9 13h1a1 1 0 0 1 1 1v1"}),
    ],
    "stroke-line-join-miter": [
        (_Path, {"d": "M11 21v-2.002"}),
        (_Path, {"d": "M3 3h16a2 2 0 0 1 2 2v16"}),
        (_Path, {"d": "M5 13H3"}),
        (_Path, {"d": "M9 13h1a1 1 0 0 1 1 1v1"}),
    ],
    "stroke-line-join-round": [
        (_Path, {"d": "M11 21v-2.002"}),
        (_Path, {"d": "M3 3h8a10 10 0 0 1 10 10v8"}),
        (_Path, {"d": "M5 13H3"}),
        (_Path, {"d": "M9 13h1a1 1 0 0 1 1 1v1"}),
    ],
    "stroke-width": [
        (_Path, {"d": "M3.25 3h17.5"}),
        (_Rect, {"x": 3, "y": 7, "width": 18, "height": 4, "rx": 1}),
        (_Rect, {"x": 3, "y": 15, "width": 18, "height": 6, "rx": 1}),
    ],
    "subscript": [
        (_Path, {"d": "m4 5 8 8"}),
        (_Path, {"d": "m12 5-8 8"}),
        (_Path, {"d": "M20 19h-4c0-1.5.44-2 1.5-2.5S20 15.33 20 14c0-.47-.17-.93-.48-1.29a2.11 2.11 0 0 0-2.62-.44c-.42.24-.74.62-.9 1.07"}),
    ],
    "subtitles": [
        (_Rect, {"width": 18, "height": 14, "x": 3, "y": 5, "rx": 2, "ry": 2}),
        (_Path, {"d": "M7 15h4m4 0h2M7 11h2m4 0h4"}),
    ],
    "summary": [
        (_Path, {"d": "M15 4H7"}),
        (_Path, {"d": "m18 16 3 3-3 3"}),
        (_Path, {"d": "M3 4v13a2 2 0 0 0 2 2h16"}),
        (_Path, {"d": "M7 14h7"}),
        (_Path, {"d": "M7 9h12"}),
    ],
    "sun": [
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "m4.93 4.93 1.41 1.41"}),
        (_Path, {"d": "m17.66 17.66 1.41 1.41"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M20 12h2"}),
        (_Path, {"d": "m6.34 17.66-1.41 1.41"}),
        (_Path, {"d": "m19.07 4.93-1.41 1.41"}),
    ],
    "sun-dim": [
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Path, {"d": "M12 4h.01"}),
        (_Path, {"d": "M20 12h.01"}),
        (_Path, {"d": "M12 20h.01"}),
        (_Path, {"d": "M4 12h.01"}),
        (_Path, {"d": "M17.657 6.343h.01"}),
        (_Path, {"d": "M17.657 17.657h.01"}),
        (_Path, {"d": "M6.343 17.657h.01"}),
        (_Path, {"d": "M6.343 6.343h.01"}),
    ],
    "sun-medium": [
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
        (_Path, {"d": "M12 3v1"}),
        (_Path, {"d": "M12 20v1"}),
        (_Path, {"d": "M3 12h1"}),
        (_Path, {"d": "M20 12h1"}),
        (_Path, {"d": "m18.364 5.636-.707.707"}),
        (_Path, {"d": "m6.343 17.657-.707.707"}),
        (_Path, {"d": "m5.636 5.636.707.707"}),
        (_Path, {"d": "m17.657 17.657.707.707"}),
    ],
    "sun-moon": [
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M14.837 16.385a6 6 0 1 1-7.223-7.222c.624-.147.97.66.715 1.248a4 4 0 0 0 5.26 5.259c.589-.255 1.396.09 1.248.715"}),
        (_Path, {"d": "M16 12a4 4 0 0 0-4-4"}),
        (_Path, {"d": "m19 5-1.256 1.256"}),
        (_Path, {"d": "M20 12h2"}),
    ],
    "sun-snow": [
        (_Path, {"d": "M10 21v-1"}),
        (_Path, {"d": "M10 4V3"}),
        (_Path, {"d": "M10 9a3 3 0 0 0 0 6"}),
        (_Path, {"d": "m14 20 1.25-2.5L18 18"}),
        (_Path, {"d": "m14 4 1.25 2.5L18 6"}),
        (_Path, {"d": "m17 21-3-6 1.5-3H22"}),
        (_Path, {"d": "m17 3-3 6 1.5 3"}),
        (_Path, {"d": "M2 12h1"}),
        (_Path, {"d": "m20 10-1.5 2 1.5 2"}),
        (_Path, {"d": "m3.64 18.36.7-.7"}),
        (_Path, {"d": "m4.34 6.34-.7-.7"}),
    ],
    "sunrise": [
        (_Path, {"d": "M12 3v6"}),
        (_Path, {"d": "M16 17a4 4 0 0 0-8 0"}),
        (_Path, {"d": "m19.07 9.93-1.41 1.41"}),
        (_Path, {"d": "M2 17h2"}),
        (_Path, {"d": "M20 17h2"}),
        (_Path, {"d": "M22 21H2"}),
        (_Path, {"d": "m4.93 9.93 1.41 1.41"}),
        (_Path, {"d": "m9 6 3-3 3 3"}),
    ],
    "sunset": [
        (_Path, {"d": "M12 9V3"}),
        (_Path, {"d": "m15 6-3 3-3-3"}),
        (_Path, {"d": "M16 17a4 4 0 0 0-8 0"}),
        (_Path, {"d": "m19.07 9.93-1.41 1.41"}),
        (_Path, {"d": "M2 17h2"}),
        (_Path, {"d": "M20 17h2"}),
        (_Path, {"d": "M22 21H2"}),
        (_Path, {"d": "m4.93 9.93 1.41 1.41"}),
    ],
    "superscript": [
        (_Path, {"d": "m4 19 8-8"}),
        (_Path, {"d": "m12 19-8-8"}),
        (_Path, {"d": "M20 12h-4c0-1.5.442-2 1.5-2.5S20 8.334 20 7.002c0-.472-.17-.93-.484-1.29a2.105 2.105 0 0 0-2.617-.436c-.42.239-.738.614-.899 1.06"}),
    ],
    "swatch": [
        (_Path, {"d": "M4.098 19.902a3.75 3.75 0 0 0 5.304 0l6.401-6.402M6.75 21A3.75 3.75 0 0 1 3 17.25V4.125C3 3.504 3.504 3 4.125 3h5.25c.621 0 1.125.504 1.125 1.125v4.072M6.75 21a3.75 3.75 0 0 0 3.75-3.75V8.197M6.75 21h13.125c.621 0 1.125-.504 1.125-1.125v-5.25c0-.621-.504-1.125-1.125-1.125h-4.072M10.5 8.197l2.88-2.88c.438-.439 1.15-.439 1.59 0l3.712 3.713c.44.44.44 1.152 0 1.59l-2.879 2.88M6.75 17.25h.008v.008H6.75v-.008Z"}),
    ],
    "swatch-book": [
        (_Path, {"d": "M11 17a4 4 0 0 1-8 0V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2Z"}),
        (_Path, {"d": "M16.7 13H19a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2H7"}),
        (_Path, {"d": "M7 17h.01"}),
        (_Path, {"d": "m11 8 2.3-2.3a2.4 2.4 0 0 1 3.404.004L18.6 7.6a2.4 2.4 0 0 1 .026 3.434L9.9 19.8"}),
    ],
    "swiss-franc": [
        (_Path, {"d": "M10 10h7"}),
        (_Path, {"d": "M10 20V5a1 1 0 0 1 1-1h7"}),
        (_Path, {"d": "M6 16h9"}),
    ],
    "switch-camera": [
        (_Path, {"d": "M11 19H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2h5"}),
        (_Path, {"d": "M13 5h7a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-5"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 3}),
        (_Path, {"d": "m18 22-3-3 3-3"}),
        (_Path, {"d": "m6 2 3 3-3 3"}),
    ],
    "sword": [
        (_Path, {"d": "m11 19-6-6"}),
        (_Path, {"d": "m5 21-2-2"}),
        (_Path, {"d": "m8 16-4 4"}),
        (_Path, {"d": "M9.5 17.5 20.414 6.586A2 2 0 0 0 21 5.172V3h-2.172a2 2 0 0 0-1.414.586L6.5 14.5"}),
    ],
    "swords": [
        (_Path, {"d": "m13 19 6-6"}),
        (_Path, {"d": "M14.5 17.5 3.586 6.586A2 2 0 0 1 3 5.172V3h2.172a2 2 0 0 1 1.414.586L17.5 14.5"}),
        (_Path, {"d": "m14.828 6.172 2.586-2.586A2 2 0 0 1 18.828 3H21v2.172a2 2 0 0 1-.586 1.414l-2.586 2.586"}),
        (_Path, {"d": "m16 16 4 4"}),
        (_Path, {"d": "m19 21 2-2"}),
        (_Path, {"d": "m5 14 4 4"}),
        (_Path, {"d": "m5 21-2-2"}),
        (_Path, {"d": "M7.5 16.5 4 20"}),
    ],
    "syringe": [
        (_Path, {"d": "m18 2 4 4"}),
        (_Path, {"d": "m17 7 3-3"}),
        (_Path, {"d": "M19 9 8.7 19.3c-1 1-2.5 1-3.4 0l-.6-.6c-1-1-1-2.5 0-3.4L15 5"}),
        (_Path, {"d": "m9 11 4 4"}),
        (_Path, {"d": "m5 19-3 3"}),
        (_Path, {"d": "m14 4 6 6"}),
    ],
    "table": [
        (_Path, {"d": "M12 3v18"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M3 15h18"}),
    ],
    "table-2": [
        (_Path, {"d": "M3 9h18"}),
        (_Path, {"d": "M9 3v18"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "table-cells": [
        (_Path, {"d": "M3.375 19.5h17.25m-17.25 0a1.125 1.125 0 0 1-1.125-1.125M3.375 19.5h7.5c.621 0 1.125-.504 1.125-1.125m-9.75 0V5.625m0 12.75v-1.5c0-.621.504-1.125 1.125-1.125m18.375 2.625V5.625m0 12.75c0 .621-.504 1.125-1.125 1.125m1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125m0 3.75h-7.5A1.125 1.125 0 0 1 12 18.375m9.75-12.75c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125m19.5 0v1.5c0 .621-.504 1.125-1.125 1.125M2.25 5.625v1.5c0 .621.504 1.125 1.125 1.125m0 0h17.25m-17.25 0h7.5c.621 0 1.125.504 1.125 1.125M3.375 8.25c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125m17.25-3.75h-7.5c-.621 0-1.125.504-1.125 1.125m8.625-1.125c.621 0 1.125.504 1.125 1.125v1.5c0 .621-.504 1.125-1.125 1.125m-17.25 0h7.5m-7.5 0c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125M12 10.875v-1.5m0 1.5c0 .621-.504 1.125-1.125 1.125M12 10.875c0 .621.504 1.125 1.125 1.125m-2.25 0c.621 0 1.125.504 1.125 1.125M13.125 12h7.5m-7.5 0c-.621 0-1.125.504-1.125 1.125M20.625 12c.621 0 1.125.504 1.125 1.125v1.5c0 .621-.504 1.125-1.125 1.125m-17.25 0h7.5M12 14.625v-1.5m0 1.5c0 .621-.504 1.125-1.125 1.125M12 14.625c0 .621.504 1.125 1.125 1.125m-2.25 0c.621 0 1.125.504 1.125 1.125m0 1.5v-1.5m0 0c0-.621.504-1.125 1.125-1.125m0 0h7.5"}),
    ],
    "table-cells-merge": [
        (_Path, {"d": "M12 21v-6"}),
        (_Path, {"d": "M12 9V3"}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "M3 9h18"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "table-cells-split": [
        (_Path, {"d": "M12 15V9"}),
        (_Path, {"d": "M3 15h18"}),
        (_Path, {"d": "M3 9h18"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "table-columns-split": [
        (_Path, {"d": "M14 14v2"}),
        (_Path, {"d": "M14 20v2"}),
        (_Path, {"d": "M14 2v2"}),
        (_Path, {"d": "M14 8v2"}),
        (_Path, {"d": "M2 15h8"}),
        (_Path, {"d": "M2 3h6a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H2"}),
        (_Path, {"d": "M2 9h8"}),
        (_Path, {"d": "M22 15h-4"}),
        (_Path, {"d": "M22 3h-2a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h2"}),
        (_Path, {"d": "M22 9h-4"}),
        (_Path, {"d": "M5 3v18"}),
    ],
    "table-config": [
        (_Path, {"d": "M10.6 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.6"}),
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "M15 3v7.6"}),
        (_Path, {"d": "m15.229 16.852-.924-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "m20.773 16.852.922-.383"}),
        (_Path, {"d": "m20.773 19.148.922.383"}),
        (_Path, {"d": "M9 3v18"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "table-of-contents": [
        (_Path, {"d": "M16 5H3"}),
        (_Path, {"d": "M16 12H3"}),
        (_Path, {"d": "M16 19H3"}),
        (_Path, {"d": "M21 5h.01"}),
        (_Path, {"d": "M21 12h.01"}),
        (_Path, {"d": "M21 19h.01"}),
    ],
    "table-properties": [
        (_Path, {"d": "M15 3v18"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M21 9H3"}),
        (_Path, {"d": "M21 15H3"}),
    ],
    "table-rows-split": [
        (_Path, {"d": "M14 10h2"}),
        (_Path, {"d": "M15 22v-8"}),
        (_Path, {"d": "M15 2v4"}),
        (_Path, {"d": "M2 10h2"}),
        (_Path, {"d": "M20 10h2"}),
        (_Path, {"d": "M3 19h18"}),
        (_Path, {"d": "M3 22v-6a2 2 135 0 1 2-2h14a2 2 45 0 1 2 2v6"}),
        (_Path, {"d": "M3 2v2a2 2 45 0 0 2 2h14a2 2 135 0 0 2-2V2"}),
        (_Path, {"d": "M8 10h2"}),
        (_Path, {"d": "M9 22v-8"}),
        (_Path, {"d": "M9 2v4"}),
    ],
    "table-tennis": [
        (_Path, {"d": "M20.925 15.271A9 9 0 0 0 6.636 4.636L4.775 6.497a6 6 0 0 0 0 8.486l.267.267a.5.5 0 0 1 0 .707l-2.416 2.416a1 1 0 1 0 3.001 3l2.42-2.422a.5.5 0 0 1 .708 0l.267.267a6 6 0 0 0 6.03 1.487"}),
        (_Path, {"d": "M3.79 7.79 14 18"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 4}),
    ],
    "tablet": [
        (_Rect, {"width": 16, "height": 20, "x": 4, "y": 2, "rx": 2, "ry": 2}),
        (_Line, {"x1": 12, "x2": 12.01, "y1": 18, "y2": 18}),
    ],
    "tablet-smartphone": [
        (_Path, {"d": "M5 4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2h-4.4"}),
        (_Path, {"d": "M7 18h.01"}),
        (_Rect, {"x": 3, "y": 8, "width": 8, "height": 14, "rx": 2}),
    ],
    "tablets": [
        (_Circle, {"cx": 7, "cy": 7, "r": 5}),
        (_Circle, {"cx": 17, "cy": 17, "r": 5}),
        (_Path, {"d": "M12 17h10"}),
        (_Path, {"d": "m3.46 10.54 7.08-7.08"}),
    ],
    "tag": [
        (_Path, {"d": "M12.586 2.586A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l6.58-6.58a2.426 2.426 0 0 0 0-3.42z"}),
        (_Circle, {"cx": 7.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
    ],
    "tag-plus": [
        (_Path, {"d": "M16 13h6"}),
        (_Path, {"d": "m16.5 6.5-3.914-3.914A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l1.79-1.79"}),
        (_Path, {"d": "M19 10v6"}),
        (_Circle, {"cx": 7.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
    ],
    "tag-x": [
        (_Path, {"d": "m16.5 6.5-3.914-3.914A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.43 2.43 0 0 0 3.42 0l1.79-1.79"}),
        (_Path, {"d": "m16.5 10.5 5 5"}),
        (_Path, {"d": "m21.5 10.5-5 5"}),
        (_Circle, {"cx": 7.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
    ],
    "tags": [
        (_Path, {"d": "M13.172 2a2 2 0 0 1 1.414.586l6.71 6.71a2.4 2.4 0 0 1 0 3.408l-4.592 4.592a2.4 2.4 0 0 1-3.408 0l-6.71-6.71A2 2 0 0 1 6 9.172V3a1 1 0 0 1 1-1z"}),
        (_Path, {"d": "M2 7v6.172a2 2 0 0 0 .586 1.414l6.71 6.71a2.4 2.4 0 0 0 3.191.193"}),
        (_Circle, {"cx": 10.5, "cy": 6.5, "r": 0.5, "fill": "currentColor"}),
    ],
    "tally-1": [
        (_Path, {"d": "M4 4v16"}),
    ],
    "tally-2": [
        (_Path, {"d": "M4 4v16"}),
        (_Path, {"d": "M9 4v16"}),
    ],
    "tally-3": [
        (_Path, {"d": "M4 4v16"}),
        (_Path, {"d": "M9 4v16"}),
        (_Path, {"d": "M14 4v16"}),
    ],
    "tally-4": [
        (_Path, {"d": "M4 4v16"}),
        (_Path, {"d": "M9 4v16"}),
        (_Path, {"d": "M14 4v16"}),
        (_Path, {"d": "M19 4v16"}),
    ],
    "tally-5": [
        (_Path, {"d": "M4 4v16"}),
        (_Path, {"d": "M9 4v16"}),
        (_Path, {"d": "M14 4v16"}),
        (_Path, {"d": "M19 4v16"}),
        (_Path, {"d": "M22 6 2 18"}),
    ],
    "tangent": [
        (_Circle, {"cx": 17, "cy": 4, "r": 2}),
        (_Path, {"d": "M15.59 5.41 5.41 15.59"}),
        (_Circle, {"cx": 4, "cy": 17, "r": 2}),
        (_Path, {"d": "M12 22s-4-9-1.5-11.5S22 12 22 12"}),
    ],
    "target": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Circle, {"cx": 12, "cy": 12, "r": 6}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "telescope": [
        (_Path, {"d": "m10.065 12.493-6.18 1.318a.934.934 0 0 1-1.108-.702l-.537-2.15a1.07 1.07 0 0 1 .691-1.265l13.504-4.44"}),
        (_Path, {"d": "m13.56 11.747 4.332-.924"}),
        (_Path, {"d": "m16 21-3.105-6.21"}),
        (_Path, {"d": "M16.485 5.94a2 2 0 0 1 1.455-2.425l1.09-.272a1 1 0 0 1 1.212.727l1.515 6.06a1 1 0 0 1-.727 1.213l-1.09.272a2 2 0 0 1-2.425-1.455z"}),
        (_Path, {"d": "m6.158 8.633 1.114 4.456"}),
        (_Path, {"d": "m8 21 3.105-6.21"}),
        (_Circle, {"cx": 12, "cy": 13, "r": 2}),
    ],
    "tennis-ball": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "M2 12A10 10 0 0 0 12 2"}),
        (_Path, {"d": "M22 12a10 10 0 0 0-10 10"}),
    ],
    "tent": [
        (_Path, {"d": "M3.5 21 14 3"}),
        (_Path, {"d": "M20.5 21 10 3"}),
        (_Path, {"d": "M15.5 21 12 15l-3.5 6"}),
        (_Path, {"d": "M2 21h20"}),
    ],
    "tent-tree": [
        (_Circle, {"cx": 4, "cy": 4, "r": 2}),
        (_Path, {"d": "m14 5 3-3 3 3"}),
        (_Path, {"d": "m14 10 3-3 3 3"}),
        (_Path, {"d": "M17 14V2"}),
        (_Path, {"d": "M17 14H7l-5 8h20Z"}),
        (_Path, {"d": "M8 14v8"}),
        (_Path, {"d": "m9 14 5 8"}),
    ],
    "terminal": [
        (_Path, {"d": "M12 19h8"}),
        (_Path, {"d": "m4 17 6-6-6-6"}),
    ],
    "terminal-square": [
        (_Path, {"d": "m7 11 2-2-2-2"}),
        (_Path, {"d": "M11 13h4"}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
    ],
    "test-tube": [
        (_Path, {"d": "M14.5 2v17.5c0 1.4-1.1 2.5-2.5 2.5s-2.5-1.1-2.5-2.5V2"}),
        (_Path, {"d": "M8.5 2h7"}),
        (_Path, {"d": "M14.5 16h-5"}),
    ],
    "test-tube-2": [
        (_Path, {"d": "M21 7 6.82 21.18a2.83 2.83 0 0 1-3.99-.01 2.83 2.83 0 0 1 0-4L17 3"}),
        (_Path, {"d": "m16 2 6 6"}),
        (_Path, {"d": "M12 16H4"}),
    ],
    "test-tube-diagonal": [
        (_Path, {"d": "M21 7 6.82 21.18a2.83 2.83 0 0 1-3.99-.01 2.83 2.83 0 0 1 0-4L17 3"}),
        (_Path, {"d": "m16 2 6 6"}),
        (_Path, {"d": "M12 16H4"}),
    ],
    "test-tubes": [
        (_Path, {"d": "M9 2v17.5A2.5 2.5 0 0 1 6.5 22 2.5 2.5 0 0 1 4 19.5V2"}),
        (_Path, {"d": "M20 2v17.5a2.5 2.5 0 0 1-2.5 2.5 2.5 2.5 0 0 1-2.5-2.5V2"}),
        (_Path, {"d": "M3 2h7"}),
        (_Path, {"d": "M14 2h7"}),
        (_Path, {"d": "M9 16H4"}),
        (_Path, {"d": "M20 16h-5"}),
    ],
    "text": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M15 12H3"}),
        (_Path, {"d": "M17 19H3"}),
    ],
    "text-align-center": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M17 12H7"}),
        (_Path, {"d": "M19 19H5"}),
    ],
    "text-align-end": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M21 12H9"}),
        (_Path, {"d": "M21 19H7"}),
    ],
    "text-align-justify": [
        (_Path, {"d": "M3 5h18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M3 19h18"}),
    ],
    "text-align-justify-center": [
        (_Path, {"d": "M3 5h18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M7 19h10"}),
    ],
    "text-align-justify-end": [
        (_Path, {"d": "M3 5h18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M11 19h10"}),
    ],
    "text-align-justify-start": [
        (_Path, {"d": "M3 5h18"}),
        (_Path, {"d": "M3 12h18"}),
        (_Path, {"d": "M3 19h10"}),
    ],
    "text-align-start": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M15 12H3"}),
        (_Path, {"d": "M17 19H3"}),
    ],
    "text-cursor": [
        (_Path, {"d": "M17 22h-1a4 4 0 0 1-4-4V6a4 4 0 0 1 4-4h1"}),
        (_Path, {"d": "M7 22h1a4 4 0 0 0 4-4"}),
        (_Path, {"d": "M7 2h1a4 4 0 0 1 4 4"}),
    ],
    "text-cursor-input": [
        (_Path, {"d": "M12 20h-1a2 2 0 0 1-2-2 2 2 0 0 1-2 2H6"}),
        (_Path, {"d": "M13 8h7a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-7"}),
        (_Path, {"d": "M5 16H4a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h1"}),
        (_Path, {"d": "M6 4h1a2 2 0 0 1 2 2 2 2 0 0 1 2-2h1"}),
        (_Path, {"d": "M9 6v12"}),
    ],
    "text-initial": [
        (_Path, {"d": "M15 5h6"}),
        (_Path, {"d": "M15 12h6"}),
        (_Path, {"d": "M3 19h18"}),
        (_Path, {"d": "m3 12 3.553-7.724a.5.5 0 0 1 .894 0L11 12"}),
        (_Path, {"d": "M3.92 10h6.16"}),
    ],
    "text-pen": [
        (_Path, {"d": "M12 12H3"}),
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M21.377 14.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
        (_Path, {"d": "M8 19H3"}),
    ],
    "text-quote": [
        (_Path, {"d": "M17 5H3"}),
        (_Path, {"d": "M21 12H8"}),
        (_Path, {"d": "M21 19H8"}),
        (_Path, {"d": "M3 12v7"}),
    ],
    "text-search": [
        (_Path, {"d": "M21 5H3"}),
        (_Path, {"d": "M10 12H3"}),
        (_Path, {"d": "M10 19H3"}),
        (_Circle, {"cx": 17, "cy": 15, "r": 3}),
        (_Path, {"d": "m21 19-1.9-1.9"}),
    ],
    "text-select": [
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 14v1"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M7 12h10"}),
        (_Path, {"d": "M7 16h6"}),
        (_Path, {"d": "M7 8h8"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M9 3h1"}),
    ],
    "text-selection": [
        (_Path, {"d": "M14 21h1"}),
        (_Path, {"d": "M14 3h1"}),
        (_Path, {"d": "M19 3a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M21 14v1"}),
        (_Path, {"d": "M21 19a2 2 0 0 1-2 2"}),
        (_Path, {"d": "M21 9v1"}),
        (_Path, {"d": "M3 14v1"}),
        (_Path, {"d": "M3 9v1"}),
        (_Path, {"d": "M5 21a2 2 0 0 1-2-2"}),
        (_Path, {"d": "M5 3a2 2 0 0 0-2 2"}),
        (_Path, {"d": "M7 12h10"}),
        (_Path, {"d": "M7 16h6"}),
        (_Path, {"d": "M7 8h8"}),
        (_Path, {"d": "M9 21h1"}),
        (_Path, {"d": "M9 3h1"}),
    ],
    "text-wrap": [
        (_Path, {"d": "m16 16-3 3 3 3"}),
        (_Path, {"d": "M3 12h14.5a1 1 0 0 1 0 7H13"}),
        (_Path, {"d": "M3 19h6"}),
        (_Path, {"d": "M3 5h18"}),
    ],
    "theater": [
        (_Path, {"d": "M2 10s3-3 3-8"}),
        (_Path, {"d": "M22 10s-3-3-3-8"}),
        (_Path, {"d": "M10 2c0 4.4-3.6 8-8 8"}),
        (_Path, {"d": "M14 2c0 4.4 3.6 8 8 8"}),
        (_Path, {"d": "M2 10s2 2 2 5"}),
        (_Path, {"d": "M22 10s-2 2-2 5"}),
        (_Path, {"d": "M8 15h8"}),
        (_Path, {"d": "M2 22v-1a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v1"}),
        (_Path, {"d": "M14 22v-1a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v1"}),
    ],
    "thermometer": [
        (_Path, {"d": "M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0"}),
    ],
    "thermometer-snowflake": [
        (_Path, {"d": "m10 20-1.25-2.5L6 18"}),
        (_Path, {"d": "M10 4 8.75 6.5 6 6"}),
        (_Path, {"d": "M10.585 15H10"}),
        (_Path, {"d": "M2 12h6.5L10 9"}),
        (_Path, {"d": "M20 14.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z"}),
        (_Path, {"d": "m4 10 1.5 2L4 14"}),
        (_Path, {"d": "m7 21 3-6-1.5-3"}),
        (_Path, {"d": "m7 3 3 6h2"}),
    ],
    "thermometer-sun": [
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8a4 4 0 0 0-1.645 7.647"}),
        (_Path, {"d": "M2 12h2"}),
        (_Path, {"d": "M20 14.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z"}),
        (_Path, {"d": "m4.93 4.93 1.41 1.41"}),
        (_Path, {"d": "m6.34 17.66-1.41 1.41"}),
    ],
    "thumbs-down": [
        (_Path, {"d": "M9 18.12 10 14H4.17a2 2 0 0 1-1.92-2.56l2.33-8A2 2 0 0 1 6.5 2H20a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2.76a2 2 0 0 0-1.79 1.11L12 22a3.13 3.13 0 0 1-3-3.88"}),
        (_Path, {"d": "M17 14V2"}),
    ],
    "thumbs-up": [
        (_Path, {"d": "M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88"}),
        (_Path, {"d": "M7 10v12"}),
    ],
    "tic-tac-toe": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "m21 16-5 5"}),
        (_Path, {"d": "m21 21-5-5"}),
        (_Path, {"d": "M22 12H2"}),
        (_Path, {"d": "M8 3 3 8"}),
        (_Path, {"d": "M8 8 3 3"}),
        (_Circle, {"cx": 18.5, "cy": 5.5, "r": 2.5}),
        (_Circle, {"cx": 5.5, "cy": 18.5, "r": 2.5}),
    ],
    "ticket": [
        (_Path, {"d": "M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"}),
        (_Path, {"d": "M13 5v2"}),
        (_Path, {"d": "M13 17v2"}),
        (_Path, {"d": "M13 11v2"}),
    ],
    "ticket-check": [
        (_Path, {"d": "M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"}),
        (_Path, {"d": "m9 12 2 2 4-4"}),
    ],
    "ticket-minus": [
        (_Path, {"d": "M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"}),
        (_Path, {"d": "M9 12h6"}),
    ],
    "ticket-percent": [
        (_Path, {"d": "M2 9a3 3 0 1 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 1 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"}),
        (_Path, {"d": "M9 9h.01"}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "M15 15h.01"}),
    ],
    "ticket-plus": [
        (_Path, {"d": "M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"}),
        (_Path, {"d": "M9 12h6"}),
        (_Path, {"d": "M12 9v6"}),
    ],
    "ticket-slash": [
        (_Path, {"d": "M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"}),
        (_Path, {"d": "m9.5 14.5 5-5"}),
    ],
    "ticket-x": [
        (_Path, {"d": "M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"}),
        (_Path, {"d": "m9.5 14.5 5-5"}),
        (_Path, {"d": "m9.5 9.5 5 5"}),
    ],
    "tickets": [
        (_Path, {"d": "m3.173 8.18 11-5a2 2 0 0 1 2.647.993L18.56 8"}),
        (_Path, {"d": "M6 10V8"}),
        (_Path, {"d": "M6 14v1"}),
        (_Path, {"d": "M6 19v2"}),
        (_Rect, {"x": 2, "y": 8, "width": 20, "height": 13, "rx": 2}),
    ],
    "tickets-plane": [
        (_Path, {"d": "M10.5 17h1.227a2 2 0 0 0 1.345-.52L18 12"}),
        (_Path, {"d": "m12 13.5 3.794.506"}),
        (_Path, {"d": "m3.173 8.18 11-5a2 2 0 0 1 2.647.993L18.56 8"}),
        (_Path, {"d": "M6 10V8"}),
        (_Path, {"d": "M6 14v1"}),
        (_Path, {"d": "M6 19v2"}),
        (_Rect, {"x": 2, "y": 8, "width": 20, "height": 13, "rx": 2}),
    ],
    "timeline": [
        (_Path, {"d": "M4 12h.01"}),
        (_Path, {"d": "M4 16h.01"}),
        (_Path, {"d": "M4 20h.01"}),
        (_Path, {"d": "M4 4h.01"}),
        (_Path, {"d": "M4 8h.01"}),
        (_Path, {"d": "M9.414 13.414a2 2 0 0 0 1.414.586H19a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1h-8.172a2 2 0 0 0-1.414.586L8 12z"}),
        (_Path, {"d": "M9.414 21.414a2 2 0 0 0 1.414.586H19a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1h-8.172a2 2 0 0 0-1.414.586L8 20z"}),
        (_Path, {"d": "M9.414 5.414A2 2 0 0 0 10.828 6H19a1 1 0 0 0 1-1V3a1 1 0 0 0-1-1h-8.172a2 2 0 0 0-1.414.586L8 4z"}),
    ],
    "timer": [
        (_Line, {"x1": 10, "x2": 14, "y1": 2, "y2": 2}),
        (_Line, {"x1": 12, "x2": 15, "y1": 14, "y2": 11}),
        (_Circle, {"cx": 12, "cy": 14, "r": 8}),
    ],
    "timer-off": [
        (_Path, {"d": "M10 2h4"}),
        (_Path, {"d": "M4.6 11a8 8 0 0 0 1.7 8.7 8 8 0 0 0 8.7 1.7"}),
        (_Path, {"d": "M7.4 7.4a8 8 0 0 1 10.3 1 8 8 0 0 1 .9 10.2"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M12 12v-2"}),
    ],
    "timer-reset": [
        (_Path, {"d": "M10 2h4"}),
        (_Path, {"d": "M12 14v-4"}),
        (_Path, {"d": "M4 13a8 8 0 0 1 8-7 8 8 0 1 1-5.3 14L4 17.6"}),
        (_Path, {"d": "M9 17H4v5"}),
    ],
    "toggle-left": [
        (_Circle, {"cx": 9, "cy": 12, "r": 3}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 5, "rx": 7}),
    ],
    "toggle-right": [
        (_Circle, {"cx": 15, "cy": 12, "r": 3}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 5, "rx": 7}),
    ],
    "toilet": [
        (_Path, {"d": "M7 12h13a1 1 0 0 1 1 1 5 5 0 0 1-5 5h-.598a.5.5 0 0 0-.424.765l1.544 2.47a.5.5 0 0 1-.424.765H5.402a.5.5 0 0 1-.424-.765L7 18"}),
        (_Path, {"d": "M8 18a5 5 0 0 1-5-5V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v8"}),
    ],
    "tombstone": [
        (_Path, {"d": "M11 10h2"}),
        (_Path, {"d": "M19 21V10a7 7 0 0 0-14 0v11"}),
        (_Path, {"d": "M2 21h20"}),
        (_Path, {"d": "M9 14h6"}),
    ],
    "tool-case": [
        (_Path, {"d": "M10 15h4"}),
        (_Path, {"d": "m14.5 4.058.571-1.429a1 1 0 0 1 1.3-.558l5 2a1 1 0 0 1 .549.534.88.88 0 0 1 .01.765l-2.332 5.83"}),
        (_Path, {"d": "M15.634 11a2 2 0 0 0-.186-.34l-1.17-1.757 1.31-1.656a2 2 0 0 0-2.109-3.165l-2.032.57-1.17-1.758a2 2 0 0 0-3.664 1.028l-.086 2.11-2.032.568a2 2 0 0 0-.155 3.8l1.617.6"}),
        (_Path, {"d": "M4 12.006A1 1 0 0 1 4.994 11H19a1 1 0 0 1 1 1v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"}),
    ],
    "toolbox": [
        (_Path, {"d": "M16 12v4"}),
        (_Path, {"d": "M16 6V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"}),
        (_Path, {"d": "M17 6a2 2 0 0 1 1.414.586l3 3A2 2 0 0 1 22 11v8a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 .586-1.414l3-3A2 2 0 0 1 7 6z"}),
        (_Path, {"d": "M2 14h20"}),
        (_Path, {"d": "M8 12v4"}),
    ],
    "toothbrush": [
        (_Path, {"d": "M15 11c-2 2-4 2-6 4l-7 7"}),
        (_Path, {"d": "m22 4-7.414 7.414-2-2A2 2 0 0 1 14 6c0-.512.196-1.024.586-1.414A2 2 0 0 1 16 4a2 2 0 0 1 3.262-1.552l2.152 2.138"}),
    ],
    "toothbrush-sparkles": [
        (_Path, {"d": "M10 3H8"}),
        (_Path, {"d": "M14.586 11.414 22 4"}),
        (_Path, {"d": "M15 11a8 8 0 0 1-.429.4"}),
        (_Path, {"d": "m2 22 7-7c1.857-1.857 3.714-1.99 5.571-3.6l-1.985-1.986A2 2 0 0 1 14 6a2 2 0 0 1 2-2 2 2 0 0 1 3.262-1.552l2.152 2.138"}),
        (_Path, {"d": "M20 15v4"}),
        (_Path, {"d": "M22 17h-4"}),
        (_Path, {"d": "M4 5v4"}),
        (_Path, {"d": "M6 7H2"}),
        (_Path, {"d": "M9 2v2"}),
    ],
    "tornado": [
        (_Path, {"d": "M21 4H3"}),
        (_Path, {"d": "M18 8H6"}),
        (_Path, {"d": "M19 12H9"}),
        (_Path, {"d": "M16 16h-6"}),
        (_Path, {"d": "M11 20H9"}),
    ],
    "torus": [
        (_Ellipse, {"cx": 12, "cy": 11, "rx": 3, "ry": 2}),
        (_Ellipse, {"cx": 12, "cy": 12.5, "rx": 10, "ry": 8.5}),
    ],
    "touchpad": [
        (_Rect, {"width": 20, "height": 16, "x": 2, "y": 4, "rx": 2}),
        (_Path, {"d": "M2 14h20"}),
        (_Path, {"d": "M12 20v-6"}),
    ],
    "touchpad-off": [
        (_Path, {"d": "M12 20v-6"}),
        (_Path, {"d": "M19.656 14H22"}),
        (_Path, {"d": "M2 14h12"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M20 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2"}),
        (_Path, {"d": "M9.656 4H20a2 2 0 0 1 2 2v10.344"}),
    ],
    "towel-rack": [
        (_Path, {"d": "M22 7h-2"}),
        (_Path, {"d": "M6.5 3h11A2.5 2.5 0 0 1 20 5.5V20a1 1 0 0 1-1 1h-9a1 1 0 0 1-1-1V5.5a1 1 0 0 0-5 0V17a1 1 0 0 0 1 1h4"}),
        (_Path, {"d": "M9 7H2"}),
    ],
    "tower-control": [
        (_Path, {"d": "M18.2 12.27 20 6H4l1.8 6.27a1 1 0 0 0 .95.73h10.5a1 1 0 0 0 .96-.73Z"}),
        (_Path, {"d": "M8 13v9"}),
        (_Path, {"d": "M16 22v-9"}),
        (_Path, {"d": "m9 6 1 7"}),
        (_Path, {"d": "m15 6-1 7"}),
        (_Path, {"d": "M12 6V2"}),
        (_Path, {"d": "M13 2h-2"}),
    ],
    "toy-brick": [
        (_Rect, {"width": 18, "height": 12, "x": 3, "y": 8, "rx": 1}),
        (_Path, {"d": "M10 8V5c0-.6-.4-1-1-1H6a1 1 0 0 0-1 1v3"}),
        (_Path, {"d": "M19 8V5c0-.6-.4-1-1-1h-3a1 1 0 0 0-1 1v3"}),
    ],
    "tractor": [
        (_Path, {"d": "m10 11 11 .9a1 1 0 0 1 .8 1.1l-.665 4.158a1 1 0 0 1-.988.842H20"}),
        (_Path, {"d": "M16 18h-5"}),
        (_Path, {"d": "M18 5a1 1 0 0 0-1 1v5.573"}),
        (_Path, {"d": "M3 4h8.129a1 1 0 0 1 .99.863L13 11.246"}),
        (_Path, {"d": "M4 11V4"}),
        (_Path, {"d": "M7 15h.01"}),
        (_Path, {"d": "M8 10.1V4"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 2}),
        (_Circle, {"cx": 7, "cy": 15, "r": 5}),
    ],
    "traffic-cone": [
        (_Path, {"d": "M16.05 10.966a5 2.5 0 0 1-8.1 0"}),
        (_Path, {"d": "m16.923 14.049 4.48 2.04a1 1 0 0 1 .001 1.831l-8.574 3.9a2 2 0 0 1-1.66 0l-8.574-3.91a1 1 0 0 1 0-1.83l4.484-2.04"}),
        (_Path, {"d": "M16.949 14.14a5 2.5 0 1 1-9.9 0L10.063 3.5a2 2 0 0 1 3.874 0z"}),
        (_Path, {"d": "M9.194 6.57a5 2.5 0 0 0 5.61 0"}),
    ],
    "trailer": [
        (_Path, {"d": "M10 11.341V10"}),
        (_Path, {"d": "M14 13v-3"}),
        (_Path, {"d": "M18 17V8a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h2"}),
        (_Path, {"d": "M22 15v1a1 1 0 0 1-1 1H10"}),
        (_Path, {"d": "M6 11.341V10"}),
        (_Circle, {"cx": 8, "cy": 17, "r": 2}),
    ],
    "train": [
        (_Rect, {"width": 16, "height": 16, "x": 4, "y": 3, "rx": 2}),
        (_Path, {"d": "M4 11h16"}),
        (_Path, {"d": "M12 3v8"}),
        (_Path, {"d": "m8 19-2 3"}),
        (_Path, {"d": "m18 22-2-3"}),
        (_Path, {"d": "M8 15h.01"}),
        (_Path, {"d": "M16 15h.01"}),
    ],
    "train-front": [
        (_Path, {"d": "M8 3.1V7a4 4 0 0 0 8 0V3.1"}),
        (_Path, {"d": "m9 15-1-1"}),
        (_Path, {"d": "m15 15 1-1"}),
        (_Path, {"d": "M9 19c-2.8 0-5-2.2-5-5v-4a8 8 0 0 1 16 0v4c0 2.8-2.2 5-5 5Z"}),
        (_Path, {"d": "m8 19-2 3"}),
        (_Path, {"d": "m16 19 2 3"}),
    ],
    "train-front-tunnel": [
        (_Path, {"d": "M2 22V12a10 10 0 1 1 20 0v10"}),
        (_Path, {"d": "M15 6.8v1.4a3 2.8 0 1 1-6 0V6.8"}),
        (_Path, {"d": "M10 15h.01"}),
        (_Path, {"d": "M14 15h.01"}),
        (_Path, {"d": "M10 19a4 4 0 0 1-4-4v-3a6 6 0 1 1 12 0v3a4 4 0 0 1-4 4Z"}),
        (_Path, {"d": "m9 19-2 3"}),
        (_Path, {"d": "m15 19 2 3"}),
    ],
    "train-high-speed": [
        (_Path, {"d": "M2 21h20"}),
        (_Path, {"d": "M2 3c4 0 11 0 18 7 2 2 4 7-2 7H2"}),
        (_Path, {"d": "M2 9h3a1 1 0 0 1 0 4H2"}),
        (_Path, {"d": "M9 4c0 4 3 7 11 7"}),
    ],
    "train-track": [
        (_Path, {"d": "M2 17 17 2"}),
        (_Path, {"d": "m2 14 8 8"}),
        (_Path, {"d": "m5 11 8 8"}),
        (_Path, {"d": "m8 8 8 8"}),
        (_Path, {"d": "m11 5 8 8"}),
        (_Path, {"d": "m14 2 8 8"}),
        (_Path, {"d": "M7 22 22 7"}),
    ],
    "tram-front": [
        (_Rect, {"width": 16, "height": 16, "x": 4, "y": 3, "rx": 2}),
        (_Path, {"d": "M4 11h16"}),
        (_Path, {"d": "M12 3v8"}),
        (_Path, {"d": "m8 19-2 3"}),
        (_Path, {"d": "m18 22-2-3"}),
        (_Path, {"d": "M8 15h.01"}),
        (_Path, {"d": "M16 15h.01"}),
    ],
    "transgender": [
        (_Path, {"d": "M12 16v6"}),
        (_Path, {"d": "M14 20h-4"}),
        (_Path, {"d": "M18 2h4v4"}),
        (_Path, {"d": "m2 2 7.17 7.17"}),
        (_Path, {"d": "M2 5.355V2h3.357"}),
        (_Path, {"d": "m22 2-7.17 7.17"}),
        (_Path, {"d": "M8 5 5 8"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 4}),
    ],
    "trash": [
        (_Path, {"d": "M10 11v6"}),
        (_Path, {"d": "M14 11v6"}),
        (_Path, {"d": "M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6"}),
        (_Path, {"d": "M3 6h18"}),
        (_Path, {"d": "M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"}),
    ],
    "trash-2": [
        (_Path, {"d": "M10 11v6"}),
        (_Path, {"d": "M14 11v6"}),
        (_Path, {"d": "M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6"}),
        (_Path, {"d": "M3 6h18"}),
        (_Path, {"d": "M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"}),
    ],
    "trash-leaf": [
        (_Path, {"d": "M10 11v3.123"}),
        (_Path, {"d": "M12 22c0-1.333.84-2.382 2.31-2.667 1.1-.213 2.236-.889 2.69-1.333"}),
        (_Path, {"d": "M14 11h.01"}),
        (_Path, {"d": "M17 22a4 4 0 0 1-.847-7.91c2.723-.587 3.621-.885 4.568-1.996a.253.253 0 0 1 .426.053c.46 1.067.853 2.459.853 4.353 0 3-2.239 5.5-5 5.5"}),
        (_Path, {"d": "M19 6v2.483"}),
        (_Path, {"d": "M3 6h18"}),
        (_Path, {"d": "M8 22H7a2 2 0 0 1-2-2V6"}),
        (_Path, {"d": "M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"}),
    ],
    "trash-off": [
        (_Path, {"d": "M10 11v6"}),
        (_Path, {"d": "M14 17v-3"}),
        (_Path, {"d": "M16 6V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-1.576.768"}),
        (_Path, {"d": "M19 6v7.344"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M21 6h-9.344"}),
        (_Path, {"d": "M3 6h3"}),
        (_Path, {"d": "M5 6v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-1"}),
    ],
    "tree-deciduous": [
        (_Path, {"d": "M8 19a4 4 0 0 1-2.24-7.32A3.5 3.5 0 0 1 9 6.03V6a3 3 0 1 1 6 0v.04a3.5 3.5 0 0 1 3.24 5.65A4 4 0 0 1 16 19Z"}),
        (_Path, {"d": "M12 19v3"}),
    ],
    "tree-palm": [
        (_Path, {"d": "M13 8c0-2.76-2.46-5-5.5-5S2 5.24 2 8h2l1-1 1 1h4"}),
        (_Path, {"d": "M13 7.14A5.82 5.82 0 0 1 16.5 6c3.04 0 5.5 2.24 5.5 5h-3l-1-1-1 1h-3"}),
        (_Path, {"d": "M5.89 9.71c-2.15 2.15-2.3 5.47-.35 7.43l4.24-4.25.7-.7.71-.71 2.12-2.12c-1.95-1.96-5.27-1.8-7.42.35"}),
        (_Path, {"d": "M11 15.5c.5 2.5-.17 4.5-1 6.5h4c2-5.5-.5-12-1-14"}),
    ],
    "tree-pine": [
        (_Path, {"d": "m17 14 3 3.3a1 1 0 0 1-.7 1.7H4.7a1 1 0 0 1-.7-1.7L7 14h-.3a1 1 0 0 1-.7-1.7L9 9h-.2A1 1 0 0 1 8 7.3L12 3l4 4.3a1 1 0 0 1-.8 1.7H15l3 3.3a1 1 0 0 1-.7 1.7z"}),
        (_Path, {"d": "M12 22v-3"}),
    ],
    "trees": [
        (_Path, {"d": "M10 10v.2A3 3 0 0 1 8.9 16H5a3 3 0 0 1-1-5.8V10a3 3 0 0 1 6 0"}),
        (_Path, {"d": "M7 16v6"}),
        (_Path, {"d": "M13 19v3"}),
        (_Path, {"d": "M12 19h8.3a1 1 0 0 0 .7-1.7L18 14h.3a1 1 0 0 0 .7-1.7L16 9h.2a1 1 0 0 0 .8-1.7L13 3l-1.4 1.5"}),
    ],
    "trending-down": [
        (_Path, {"d": "M16 17h6v-6"}),
        (_Path, {"d": "m22 17-8.5-8.5-5 5L2 7"}),
    ],
    "trending-up": [
        (_Path, {"d": "M16 7h6v6"}),
        (_Path, {"d": "m22 7-8.5 8.5-5-5L2 17"}),
    ],
    "trending-up-down": [
        (_Path, {"d": "M14.828 14.828 21 21"}),
        (_Path, {"d": "M21 16v5h-5"}),
        (_Path, {"d": "m21 3-9 9-4-4-6 6"}),
        (_Path, {"d": "M21 8V3h-5"}),
    ],
    "triangle": [
        (_Path, {"d": "M13.73 4a2 2 0 0 0-3.46 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"}),
    ],
    "triangle-alert": [
        (_Path, {"d": "m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"}),
        (_Path, {"d": "M12 9v4"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "triangle-dashed": [
        (_Path, {"d": "M10.17 4.193a2 2 0 0 1 3.666.013"}),
        (_Path, {"d": "M14 21h2"}),
        (_Path, {"d": "m15.874 7.743 1 1.732"}),
        (_Path, {"d": "m18.849 12.952 1 1.732"}),
        (_Path, {"d": "M21.824 18.18a2 2 0 0 1-1.835 2.824"}),
        (_Path, {"d": "M4.024 21a2 2 0 0 1-1.839-2.839"}),
        (_Path, {"d": "m5.136 12.952-1 1.732"}),
        (_Path, {"d": "M8 21h2"}),
        (_Path, {"d": "m8.102 7.743-1 1.732"}),
    ],
    "triangle-exclamation-point": [
        (_Path, {"d": "m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"}),
        (_Path, {"d": "M12 9v4"}),
        (_Path, {"d": "M12 17h.01"}),
    ],
    "triangle-right": [
        (_Path, {"d": "M22 18a2 2 0 0 1-2 2H3c-1.1 0-1.3-.6-.4-1.3L20.4 4.3c.9-.7 1.6-.4 1.6.7Z"}),
    ],
    "triangles-centerline-dashed-horizontal": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
        (_Path, {"d": "M7.298 20.288A1 1 0 0 0 8 22h8a1 1 0 0 0 .703-1.712l-3.991-3.99a1 1 0 0 0-1.424-.001z"}),
        (_Path, {"d": "M7.298 3.712A1 1 0 0 1 8 2h8a1 1 0 0 1 .703 1.712l-3.991 3.99a1 1 0 0 1-1.424.001z"}),
    ],
    "triangles-centerline-dashed-vertical": [
        (_Path, {"d": "M12 14v2"}),
        (_Path, {"d": "M12 20v2"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M12 8v2"}),
        (_Path, {"d": "M20.288 16.703A1 1 0 0 0 22 16V8a1 1 0 0 0-1.712-.703l-3.99 3.991a1 1 0 0 0-.001 1.424z"}),
        (_Path, {"d": "M3.712 16.703A1 1 0 0 1 2 16V8a1 1 0 0 1 1.712-.703l3.99 3.991a1 1 0 0 1 .001 1.424z"}),
    ],
    "trophy": [
        (_Path, {"d": "M10 14.66V17a1 1 0 0 1-1 1 2 2 0 0 0-2 2v2"}),
        (_Path, {"d": "M14 14.66V17a1 1 0 0 0 1 1 2 2 0 0 1 2 2v2"}),
        (_Path, {"d": "M17.916 10H19.5A2.5 2.5 0 0 0 22 7.5V5a1 1 0 0 0-1-1h-3"}),
        (_Path, {"d": "M4 22h16"}),
        (_Path, {"d": "M6 9a6 6 0 0 0 12 0V3a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1z"}),
        (_Path, {"d": "M6.084 10H4.5A2.5 2.5 0 0 1 2 7.5V5a1 1 0 0 1 1-1h3"}),
    ],
    "truck": [
        (_Path, {"d": "M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"}),
        (_Path, {"d": "M15 18H9"}),
        (_Path, {"d": "M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"}),
        (_Circle, {"cx": 17, "cy": 18, "r": 2}),
        (_Circle, {"cx": 7, "cy": 18, "r": 2}),
    ],
    "truck-electric": [
        (_Path, {"d": "M14 19V7a2 2 0 0 0-2-2H9"}),
        (_Path, {"d": "M15 19H9"}),
        (_Path, {"d": "M19 19h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.62L18.3 9.38a1 1 0 0 0-.78-.38H14"}),
        (_Path, {"d": "M2 13v5a1 1 0 0 0 1 1h2"}),
        (_Path, {"d": "M4 3 2.15 5.15a.495.495 0 0 0 .35.86h2.15a.47.47 0 0 1 .35.86L3 9.02"}),
        (_Circle, {"cx": 17, "cy": 19, "r": 2}),
        (_Circle, {"cx": 7, "cy": 19, "r": 2}),
    ],
    "tube-lotion": [
        (_Path, {"d": "M15 18v3a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1v-3"}),
        (_Path, {"d": "M17 2a2 2 0 0 1 1.6 3.2A8 8 0 0 0 17 10v6a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2v-6a8 8 0 0 0-1.6-4.8A2 2 0 0 1 7 2z"}),
        (_Path, {"d": "M7 10a6.47 6.47 0 0 1 5 0 6.47 6.47 0 0 0 5 0"}),
    ],
    "turkish-lira": [
        (_Path, {"d": "m14 10-8 4"}),
        (_Path, {"d": "M14 5 6 9"}),
        (_Path, {"d": "M18 12a8 8 0 0 1-7.003 7.937c-.547.07-.997-.385-.997-.937V4"}),
    ],
    "turntable": [
        (_Path, {"d": "M10 12.01h.01"}),
        (_Path, {"d": "M18 8v4a8 8 0 0 1-1.07 4"}),
        (_Circle, {"cx": 10, "cy": 12, "r": 4}),
        (_Rect, {"x": 2, "y": 4, "width": 20, "height": 16, "rx": 2}),
    ],
    "turtle": [
        (_Path, {"d": "m12 10 2 4v3a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-3a8 8 0 1 0-16 0v3a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-3l2-4z"}),
        (_Path, {"d": "M4.82 7.9 8 10"}),
        (_Path, {"d": "M15.18 7.9 12 10"}),
        (_Path, {"d": "M16.93 10H20a2 2 0 0 1 0 4H2"}),
    ],
    "tv": [
        (_Path, {"d": "m17 2-5 5-5-5"}),
        (_Rect, {"width": 20, "height": 15, "x": 2, "y": 7, "rx": 2}),
    ],
    "tv-2": [
        (_Path, {"d": "M7 21h10"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
    ],
    "tv-minimal": [
        (_Path, {"d": "M7 21h10"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
    ],
    "tv-minimal-play": [
        (_Path, {"d": "M15.033 9.44a.647.647 0 0 1 0 1.12l-4.065 2.352a.645.645 0 0 1-.968-.56V7.648a.645.645 0 0 1 .967-.56z"}),
        (_Path, {"d": "M7 21h10"}),
        (_Rect, {"width": 20, "height": 14, "x": 2, "y": 3, "rx": 2}),
    ],
    "type": [
        (_Path, {"d": "M12 4v16"}),
        (_Path, {"d": "M4 7V5a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v2"}),
        (_Path, {"d": "M9 20h6"}),
    ],
    "type-outline": [
        (_Path, {"d": "M14 16.5a.5.5 0 0 0 .5.5h.5a2 2 0 0 1 0 4H9a2 2 0 0 1 0-4h.5a.5.5 0 0 0 .5-.5v-9a.5.5 0 0 0-.5-.5h-3a.5.5 0 0 0-.5.5V8a2 2 0 0 1-4 0V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v3a2 2 0 0 1-4 0v-.5a.5.5 0 0 0-.5-.5h-3a.5.5 0 0 0-.5.5Z"}),
    ],
    "umbrella": [
        (_Path, {"d": "M12 13v7a2 2 0 0 0 4 0"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M20.992 13a1 1 0 0 0 .97-1.274 10.284 10.284 0 0 0-19.923 0A1 1 0 0 0 3 13z"}),
    ],
    "umbrella-off": [
        (_Path, {"d": "M12 13v7a2 2 0 0 0 4 0"}),
        (_Path, {"d": "M12 2v2"}),
        (_Path, {"d": "M18.656 13h2.336a1 1 0 0 0 .97-1.274 10.284 10.284 0 0 0-12.07-7.51"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M5.961 5.957a10.28 10.28 0 0 0-3.922 5.769A1 1 0 0 0 3 13h10"}),
    ],
    "underline": [
        (_Path, {"d": "M6 4v6a6 6 0 0 0 12 0V4"}),
        (_Line, {"x1": 4, "x2": 20, "y1": 20, "y2": 20}),
    ],
    "undo": [
        (_Path, {"d": "M3 7v6h6"}),
        (_Path, {"d": "M21 17a9 9 0 0 0-9-9 9 9 0 0 0-6 2.3L3 13"}),
    ],
    "undo-2": [
        (_Path, {"d": "M9 14 4 9l5-5"}),
        (_Path, {"d": "M4 9h10.5a5.5 5.5 0 0 1 5.5 5.5 5.5 5.5 0 0 1-5.5 5.5H11"}),
    ],
    "undo-dot": [
        (_Path, {"d": "M21 17a9 9 0 0 0-15-6.7L3 13"}),
        (_Path, {"d": "M3 7v6h6"}),
        (_Circle, {"cx": 12, "cy": 17, "r": 1}),
    ],
    "unfold-horizontal": [
        (_Path, {"d": "M12 10V8"}),
        (_Path, {"d": "M12 16v-2"}),
        (_Path, {"d": "M12 22v-2"}),
        (_Path, {"d": "M12 4V2"}),
        (_Path, {"d": "m19 15 3-3-3-3"}),
        (_Path, {"d": "M22 12h-6"}),
        (_Path, {"d": "m5 15-3-3 3-3"}),
        (_Path, {"d": "M8 12H2"}),
    ],
    "unfold-vertical": [
        (_Path, {"d": "M10 12H8"}),
        (_Path, {"d": "M12 16v6"}),
        (_Path, {"d": "M12 2v6"}),
        (_Path, {"d": "M16 12h-2"}),
        (_Path, {"d": "M22 12h-2"}),
        (_Path, {"d": "M4 12H2"}),
        (_Path, {"d": "m9 19 3 3 3-3"}),
        (_Path, {"d": "m9 5 3-3 3 3"}),
    ],
    "ungroup": [
        (_Rect, {"x": 11, "y": 14, "width": 10, "height": 7, "rx": 2}),
        (_Rect, {"x": 3, "y": 3, "width": 10, "height": 7, "rx": 2}),
    ],
    "university": [
        (_Path, {"d": "M14 21v-3a2 2 0 0 0-4 0v3"}),
        (_Path, {"d": "M18 12h.01"}),
        (_Path, {"d": "M18 16h.01"}),
        (_Path, {"d": "M22 7a1 1 0 0 0-1-1h-2a2 2 0 0 1-1.143-.359L13.143 2.36a2 2 0 0 0-2.286-.001L6.143 5.64A2 2 0 0 1 5 6H3a1 1 0 0 0-1 1v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2z"}),
        (_Path, {"d": "M6 12h.01"}),
        (_Path, {"d": "M6 16h.01"}),
        (_Circle, {"cx": 12, "cy": 10, "r": 2}),
    ],
    "unlink": [
        (_Path, {"d": "m11 6 1.5-1.5a5 5 0 0 1 8.415 3.51A5 5 0 0 1 19.5 11.5L18 13"}),
        (_Path, {"d": "m13 18-1.5 1.5a5 5 0 0 1-8.415-3.51A5 5 0 0 1 4.5 12.5L6 11"}),
        (_Path, {"d": "M17 20v2"}),
        (_Path, {"d": "M2 7h2"}),
        (_Path, {"d": "M20 17h2"}),
        (_Path, {"d": "M7 2v2"}),
    ],
    "unlink-2": [
        (_Path, {"d": "M15 7h2a5 5 0 0 1 0 10h-2m-6 0H7A5 5 0 0 1 7 7h2"}),
    ],
    "unlock": [
        (_Rect, {"width": 18, "height": 11, "x": 3, "y": 11, "rx": 2, "ry": 2}),
        (_Path, {"d": "M7 11V7a5 5 0 0 1 9.9-1"}),
    ],
    "unlock-keyhole": [
        (_Circle, {"cx": 12, "cy": 16, "r": 1}),
        (_Rect, {"width": 18, "height": 12, "x": 3, "y": 10, "rx": 2}),
        (_Path, {"d": "M7 10V7a5 5 0 0 1 9.33-2.5"}),
    ],
    "unplug": [
        (_Path, {"d": "m19 5 3-3"}),
        (_Path, {"d": "m2 22 3-3"}),
        (_Path, {"d": "M6.3 20.3a2.4 2.4 0 0 0 3.4 0L12 18l-6-6-2.3 2.3a2.4 2.4 0 0 0 0 3.4Z"}),
        (_Path, {"d": "M7.5 13.5 10 11"}),
        (_Path, {"d": "M10.5 16.5 13 14"}),
        (_Path, {"d": "m12 6 6 6 2.3-2.3a2.4 2.4 0 0 0 0-3.4l-2.6-2.6a2.4 2.4 0 0 0-3.4 0Z"}),
    ],
    "upload": [
        (_Path, {"d": "M12 3v12"}),
        (_Path, {"d": "m17 8-5-5-5 5"}),
        (_Path, {"d": "M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"}),
    ],
    "upload-cloud": [
        (_Path, {"d": "M12 13v8"}),
        (_Path, {"d": "M5 16.75A7 7 0 1 1 15.71 9h1.79a4.5 4.5 0 0 1 1.5 8.742"}),
        (_Path, {"d": "m9 16 3-3 3 3"}),
    ],
    "usb": [
        (_Circle, {"cx": 10, "cy": 7, "r": 1}),
        (_Circle, {"cx": 4, "cy": 20, "r": 1}),
        (_Path, {"d": "M4.7 19.3 19 5"}),
        (_Path, {"d": "m21 3-3 1 2 2Z"}),
        (_Path, {"d": "M9.26 7.68 5 12l2 5"}),
        (_Path, {"d": "m10 14 5 2 3.5-3.5"}),
        (_Path, {"d": "m18 12 1-1 1 1-1 1Z"}),
    ],
    "usb-c-port": [
        (_Path, {"d": "M6 12h12"}),
        (_Rect, {"x": 2, "y": 8, "width": 20, "height": 8, "rx": 4}),
    ],
    "user": [
        (_Path, {"d": "M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"}),
        (_Circle, {"cx": 12, "cy": 7, "r": 4}),
    ],
    "user-2": [
        (_Circle, {"cx": 12, "cy": 8, "r": 5}),
        (_Path, {"d": "M20 21a8 8 0 0 0-16 0"}),
    ],
    "user-check": [
        (_Path, {"d": "m16 11 2 2 4-4"}),
        (_Path, {"d": "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"}),
        (_Circle, {"cx": 9, "cy": 7, "r": 4}),
    ],
    "user-check-2": [
        (_Path, {"d": "M2 21a8 8 0 0 1 13.292-6"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
    ],
    "user-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "M7 20.662V19a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v1.662"}),
    ],
    "user-circle-2": [
        (_Path, {"d": "M17.925 20.056a6 6 0 0 0-11.851.001"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 4}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "user-cog": [
        (_Path, {"d": "M10 15H6a4 4 0 0 0-4 4v2"}),
        (_Path, {"d": "m14.305 16.53.923-.382"}),
        (_Path, {"d": "m15.228 13.852-.923-.383"}),
        (_Path, {"d": "m16.852 12.228-.383-.923"}),
        (_Path, {"d": "m16.852 17.772-.383.924"}),
        (_Path, {"d": "m19.148 12.228.383-.923"}),
        (_Path, {"d": "m19.53 18.696-.382-.924"}),
        (_Path, {"d": "m20.772 13.852.924-.383"}),
        (_Path, {"d": "m20.772 16.148.924.383"}),
        (_Circle, {"cx": 18, "cy": 15, "r": 3}),
        (_Circle, {"cx": 9, "cy": 7, "r": 4}),
    ],
    "user-cog-2": [
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.228 16.852-.923-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "M2 21a8 8 0 0 1 10.434-7.62"}),
        (_Path, {"d": "m20.772 16.852.924-.383"}),
        (_Path, {"d": "m20.772 19.148.924.383"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "user-exclamation-point": [
        (_Path, {"d": "M15 15H9a4 4 0 0 0-4 4v2"}),
        (_Path, {"d": "M18.988 13v4"}),
        (_Path, {"d": "M18.988 21h.01"}),
        (_Circle, {"cx": 12, "cy": 7, "r": 4}),
    ],
    "user-group": [
        (_Path, {"d": "M17 21v-1a2 2 0 0 0-2-2H9a2 2 0 0 0-2 2v1"}),
        (_Path, {"d": "M19 10h1a2 2 0 0 1 2 2v1"}),
        (_Path, {"d": "M5 10H4a2 2 0 0 0-2 2v1"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 3}),
        (_Circle, {"cx": 18, "cy": 4, "r": 2}),
        (_Circle, {"cx": 6, "cy": 4, "r": 2}),
    ],
    "user-key": [
        (_Path, {"d": "M20 11v6"}),
        (_Path, {"d": "M20 13h2"}),
        (_Path, {"d": "M3 21v-2a4 4 0 0 1 4-4h6a4 4 0 0 1 2.072.578"}),
        (_Circle, {"cx": 10, "cy": 7, "r": 4}),
        (_Circle, {"cx": 20, "cy": 19, "r": 2}),
    ],
    "user-lock": [
        (_Path, {"d": "M19 16v-2a2 2 0 0 0-4 0v2"}),
        (_Path, {"d": "M9.5 15H7a4 4 0 0 0-4 4v2"}),
        (_Circle, {"cx": 10, "cy": 7, "r": 4}),
        (_Rect, {"x": 13, "y": 16, "width": 8, "height": 5, "rx": 0.899}),
    ],
    "user-minus": [
        (_Path, {"d": "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"}),
        (_Circle, {"cx": 9, "cy": 7, "r": 4}),
        (_Line, {"x1": 22, "x2": 16, "y1": 11, "y2": 11}),
    ],
    "user-minus-2": [
        (_Path, {"d": "M2 21a8 8 0 0 1 13.292-6"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "M22 19h-6"}),
    ],
    "user-pen": [
        (_Path, {"d": "M11.5 15H7a4 4 0 0 0-4 4v2"}),
        (_Path, {"d": "M21.378 16.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
        (_Circle, {"cx": 10, "cy": 7, "r": 4}),
    ],
    "user-plus": [
        (_Path, {"d": "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"}),
        (_Circle, {"cx": 9, "cy": 7, "r": 4}),
        (_Line, {"x1": 19, "x2": 19, "y1": 8, "y2": 14}),
        (_Line, {"x1": 22, "x2": 16, "y1": 11, "y2": 11}),
    ],
    "user-plus-2": [
        (_Path, {"d": "M2 21a8 8 0 0 1 13.292-6"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M22 19h-6"}),
    ],
    "user-round": [
        (_Circle, {"cx": 12, "cy": 8, "r": 5}),
        (_Path, {"d": "M20 21a8 8 0 0 0-16 0"}),
    ],
    "user-round-arrow-left": [
        (_Path, {"d": "m19 16-3 3"}),
        (_Path, {"d": "M2 21a8 8 0 0 1 12.664-6.5"}),
        (_Path, {"d": "M22 19h-6l3 3"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
    ],
    "user-round-check": [
        (_Path, {"d": "M2 21a8 8 0 0 1 13.292-6"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "m16 19 2 2 4-4"}),
    ],
    "user-round-clock": [
        (_Path, {"d": "M17 15.5v1.7l1 .625"}),
        (_Path, {"d": "M2 21a8 8 0 0 1 6.898-7.924"}),
        (_Path, {"d": "M8.987 12.897a5 5 0 1 1 6.008-4.673"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 5}),
    ],
    "user-round-cog": [
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.228 16.852-.923-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "M2 21a8 8 0 0 1 10.434-7.62"}),
        (_Path, {"d": "m20.772 16.852.924-.383"}),
        (_Path, {"d": "m20.772 19.148.924.383"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "user-round-exclamation-point": [
        (_Path, {"d": "M19.99 13v4"}),
        (_Path, {"d": "M19.99 21H20"}),
        (_Path, {"d": "M4 21a8 8 0 0 1 11.99-6.934"}),
        (_Circle, {"cx": 12, "cy": 8, "r": 5}),
    ],
    "user-round-group": [
        (_Path, {"d": "M17 21a5 5 0 0 0-10 0"}),
        (_Path, {"d": "M22 10.5a3.5 3.5 0 0 0-5.507-2.868"}),
        (_Path, {"d": "M7.507 7.632A3.5 3.5 0 0 0 2 10.5"}),
        (_Circle, {"cx": 12, "cy": 13, "r": 3}),
        (_Circle, {"cx": 18.5, "cy": 4.5, "r": 2.5}),
        (_Circle, {"cx": 5.5, "cy": 4.5, "r": 2.5}),
    ],
    "user-round-key": [
        (_Path, {"d": "M19 11v6"}),
        (_Path, {"d": "M19 13h2"}),
        (_Path, {"d": "M2 21a8 8 0 0 1 12.868-6.349"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Circle, {"cx": 19, "cy": 19, "r": 2}),
    ],
    "user-round-minus": [
        (_Path, {"d": "M2 21a8 8 0 0 1 13.292-6"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "M22 19h-6"}),
    ],
    "user-round-pen": [
        (_Path, {"d": "M2 21a8 8 0 0 1 10.821-7.487"}),
        (_Path, {"d": "M21.378 16.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
    ],
    "user-round-plus": [
        (_Path, {"d": "M2 21a8 8 0 0 1 13.292-6"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "M19 16v6"}),
        (_Path, {"d": "M22 19h-6"}),
    ],
    "user-round-search": [
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "M2 21a8 8 0 0 1 10.434-7.62"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
        (_Path, {"d": "m22 22-1.9-1.9"}),
    ],
    "user-round-shield": [
        (_Path, {"d": "M2 21a8 8 0 0 1 8-8 5 5 0 1 1 4.845-3.759"}),
        (_Path, {"d": "M22 17.5c0 2.5-1.75 3.75-3.83 4.474a.5.5 0 0 1-.335-.005C15.75 21.25 14 20 14 17.5V14a.5.5 0 0 1 .5-.499c1 0 2.25-.6 3.12-1.36a.6.6 0 0 1 .76-.001c.875.765 2.12 1.36 3.12 1.36a.5.5 0 0 1 .5.5z"}),
    ],
    "user-round-star": [
        (_Path, {"d": "M16.051 12.616a1 1 0 0 1 1.909.024l.737 1.452a1 1 0 0 0 .737.535l1.634.256a1 1 0 0 1 .588 1.806l-1.172 1.168a1 1 0 0 0-.282.866l.259 1.613a1 1 0 0 1-1.541 1.134l-1.465-.75a1 1 0 0 0-.912 0l-1.465.75a1 1 0 0 1-1.539-1.133l.258-1.613a1 1 0 0 0-.282-.867l-1.156-1.152a1 1 0 0 1 .572-1.822l1.633-.256a1 1 0 0 0 .737-.535z"}),
        (_Path, {"d": "M2 21a8 8 0 0 1 6.778-7.905"}),
        (_Path, {"d": "M8.927 12.885a5 5 0 1 1 6.061-4.535"}),
    ],
    "user-round-stethoscope": [
        (_Path, {"d": "M12 21a2 2.5 0 0 1 4 0"}),
        (_Path, {"d": "M14 13.258V18.5"}),
        (_Path, {"d": "M20 21a8 8 0 0 0-16 0"}),
        (_Path, {"d": "M8 14.08V19"}),
        (_Circle, {"cx": 12, "cy": 8, "r": 5}),
    ],
    "user-round-x": [
        (_Path, {"d": "m16.5 16.5 5 5"}),
        (_Path, {"d": "M2 21a8 8 0 0 1 11.531-7.18"}),
        (_Path, {"d": "m21.5 16.5-5 5"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
    ],
    "user-search": [
        (_Circle, {"cx": 10, "cy": 7, "r": 4}),
        (_Path, {"d": "M10.3 15H7a4 4 0 0 0-4 4v2"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 3}),
        (_Path, {"d": "m21 21-1.9-1.9"}),
    ],
    "user-shield": [
        (_Path, {"d": "M10 15H6a4 4 0 0 0-4 4v2"}),
        (_Path, {"d": "M22 17.5c0 2.499-1.75 3.749-3.83 4.474a.5.5 0 0 1-.335-.005c-2.085-.72-3.835-1.97-3.835-4.47V14a.5.5 0 0 1 .5-.499c1 0 2.25-.6 3.12-1.36a.6.6 0 0 1 .76-.001c.875.765 2.12 1.36 3.12 1.36a.5.5 0 0 1 .5.5z"}),
        (_Circle, {"cx": 9, "cy": 7, "r": 4}),
    ],
    "user-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "M7 21v-2a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v2"}),
    ],
    "user-square-2": [
        (_Path, {"d": "M18 21a6 6 0 0 0-12 0"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 4}),
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
    ],
    "user-star": [
        (_Path, {"d": "M16.051 12.616a1 1 0 0 1 1.909.024l.737 1.452a1 1 0 0 0 .737.535l1.634.256a1 1 0 0 1 .588 1.806l-1.172 1.168a1 1 0 0 0-.282.866l.259 1.613a1 1 0 0 1-1.541 1.134l-1.465-.75a1 1 0 0 0-.912 0l-1.465.75a1 1 0 0 1-1.539-1.133l.258-1.613a1 1 0 0 0-.282-.866l-1.156-1.153a1 1 0 0 1 .572-1.822l1.633-.256a1 1 0 0 0 .737-.535z"}),
        (_Path, {"d": "M8 15H7a4 4 0 0 0-4 4v2"}),
        (_Circle, {"cx": 10, "cy": 7, "r": 4}),
    ],
    "user-x": [
        (_Path, {"d": "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"}),
        (_Circle, {"cx": 9, "cy": 7, "r": 4}),
        (_Line, {"x1": 17, "x2": 22, "y1": 8, "y2": 13}),
        (_Line, {"x1": 22, "x2": 17, "y1": 8, "y2": 13}),
    ],
    "user-x-2": [
        (_Path, {"d": "m16.5 16.5 5 5"}),
        (_Path, {"d": "M2 21a8 8 0 0 1 11.531-7.18"}),
        (_Path, {"d": "m21.5 16.5-5 5"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
    ],
    "users": [
        (_Path, {"d": "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"}),
        (_Path, {"d": "M16 3.128a4 4 0 0 1 0 7.744"}),
        (_Path, {"d": "M22 21v-2a4 4 0 0 0-3-3.87"}),
        (_Circle, {"cx": 9, "cy": 7, "r": 4}),
    ],
    "users-2": [
        (_Path, {"d": "M18 21a8 8 0 0 0-16 0"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3"}),
    ],
    "users-collaboration": [
        (_Path, {"d": "M12.925 3.047a9 9 0 0 1 7.616 6.11"}),
        (_Path, {"d": "M13 22a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M3 12a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2"}),
        (_Path, {"d": "M3.889 15.9a9 9 0 0 0 5.247 4.632"}),
        (_Circle, {"cx": 17, "cy": 14, "r": 2}),
        (_Circle, {"cx": 7, "cy": 4, "r": 2}),
    ],
    "users-round": [
        (_Path, {"d": "M18 21a8 8 0 0 0-16 0"}),
        (_Circle, {"cx": 10, "cy": 8, "r": 5}),
        (_Path, {"d": "M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3"}),
    ],
    "users-round-collaboration": [
        (_Path, {"d": "M20.453 8.911a9 9 0 0 0-6.696-5.738"}),
        (_Path, {"d": "M21 22a4 4 0 0 0-8 0"}),
        (_Path, {"d": "M3 12a4 4 0 0 1 7.963-.543"}),
        (_Path, {"d": "M3.889 15.9a9 9 0 0 0 5.247 4.632"}),
        (_Circle, {"cx": 17, "cy": 15, "r": 3}),
        (_Circle, {"cx": 7, "cy": 5, "r": 3}),
    ],
    "utensils": [
        (_Path, {"d": "M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"}),
        (_Path, {"d": "M7 2v20"}),
        (_Path, {"d": "M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2zm0 0v7"}),
    ],
    "utensils-crossed": [
        (_Path, {"d": "m16 2-2.3 2.3a3 3 0 0 0 0 4.2l1.8 1.8a3 3 0 0 0 4.2 0L22 8"}),
        (_Path, {"d": "M15 15 3.3 3.3a4.2 4.2 0 0 0 0 6l7.3 7.3c.7.7 2 .7 2.8 0zm0 0 7 7"}),
        (_Path, {"d": "m2.1 21.8 6.4-6.3"}),
        (_Path, {"d": "m19 5-7 7"}),
    ],
    "utility-pole": [
        (_Path, {"d": "M12 2v20"}),
        (_Path, {"d": "M2 5h20"}),
        (_Path, {"d": "M3 3v2"}),
        (_Path, {"d": "M7 3v2"}),
        (_Path, {"d": "M17 3v2"}),
        (_Path, {"d": "M21 3v2"}),
        (_Path, {"d": "m19 5-7 7-7-7"}),
    ],
    "van": [
        (_Path, {"d": "M13 6v5a1 1 0 0 0 1 1h6.102a1 1 0 0 1 .712.298l.898.91a1 1 0 0 1 .288.702V17a1 1 0 0 1-1 1h-3"}),
        (_Path, {"d": "M5 18H3a1 1 0 0 1-1-1V8a2 2 0 0 1 2-2h12c1.1 0 2.1.8 2.4 1.8l1.176 4.2"}),
        (_Path, {"d": "M9 18h5"}),
        (_Circle, {"cx": 16, "cy": 18, "r": 2}),
        (_Circle, {"cx": 7, "cy": 18, "r": 2}),
    ],
    "variable": [
        (_Path, {"d": "M8 21s-4-3-4-9 4-9 4-9"}),
        (_Path, {"d": "M16 3s4 3 4 9-4 9-4 9"}),
        (_Line, {"x1": 15, "x2": 9, "y1": 9, "y2": 15}),
        (_Line, {"x1": 9, "x2": 15, "y1": 9, "y2": 15}),
    ],
    "vault": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2}),
        (_Circle, {"cx": 7.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
        (_Path, {"d": "m7.9 7.9 2.7 2.7"}),
        (_Circle, {"cx": 16.5, "cy": 7.5, "r": 0.5, "fill": "currentColor"}),
        (_Path, {"d": "m13.4 10.6 2.7-2.7"}),
        (_Circle, {"cx": 7.5, "cy": 16.5, "r": 0.5, "fill": "currentColor"}),
        (_Path, {"d": "m7.9 16.1 2.7-2.7"}),
        (_Circle, {"cx": 16.5, "cy": 16.5, "r": 0.5, "fill": "currentColor"}),
        (_Path, {"d": "m13.4 13.4 2.7 2.7"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 2}),
    ],
    "vector-polygon": [
        (_Path, {"d": "m12.828 4.813 5.344 2.375"}),
        (_Path, {"d": "m15.769 18.153 3.461-8.306"}),
        (_Path, {"d": "m5.687 14.074 7.625 4.852"}),
        (_Path, {"d": "M9.772 5.579 5.228 11.42"}),
        (_Circle, {"cx": 11, "cy": 4, "r": 2}),
        (_Circle, {"cx": 15, "cy": 20, "r": 2}),
        (_Circle, {"cx": 20, "cy": 8, "r": 2}),
        (_Circle, {"cx": 4, "cy": 13, "r": 2}),
    ],
    "vector-square": [
        (_Path, {"d": "M17.055 4.533a24 24 0 0 0-10.11 0"}),
        (_Path, {"d": "M19.467 17.055a24 24 0 0 0 0-10.11"}),
        (_Path, {"d": "M4.533 6.945a24 24 0 0 0 0 10.11"}),
        (_Path, {"d": "M6.945 19.467a24 24 0 0 0 10.11 0"}),
        (_Circle, {"cx": 19, "cy": 19, "r": 2}),
        (_Circle, {"cx": 19, "cy": 5, "r": 2}),
        (_Circle, {"cx": 5, "cy": 19, "r": 2}),
        (_Circle, {"cx": 5, "cy": 5, "r": 2}),
    ],
    "vegan": [
        (_Path, {"d": "M16 8q6 0 6-6-6 0-6 6"}),
        (_Path, {"d": "M17.41 3.59a10 10 0 1 0 3 3"}),
        (_Path, {"d": "M2 2a26.6 26.6 0 0 1 10 20c.9-6.82 1.5-9.5 4-14"}),
    ],
    "venetian-mask": [
        (_Path, {"d": "M18 11c-1.5 0-2.5.5-3 2"}),
        (_Path, {"d": "M4 6a2 2 0 0 0-2 2v4a5 5 0 0 0 5 5 8 8 0 0 1 5 2 8 8 0 0 1 5-2 5 5 0 0 0 5-5V8a2 2 0 0 0-2-2h-3a8 8 0 0 0-5 2 8 8 0 0 0-5-2z"}),
        (_Path, {"d": "M6 11c1.5 0 2.5.5 3 2"}),
    ],
    "venus": [
        (_Path, {"d": "M12 15v7"}),
        (_Path, {"d": "M9 19h6"}),
        (_Circle, {"cx": 12, "cy": 9, "r": 6}),
    ],
    "venus-and-mars": [
        (_Path, {"d": "M10 20h4"}),
        (_Path, {"d": "M12 16v6"}),
        (_Path, {"d": "M17 2h4v4"}),
        (_Path, {"d": "m21 2-5.46 5.46"}),
        (_Circle, {"cx": 12, "cy": 11, "r": 5}),
    ],
    "verified": [
        (_Path, {"d": "M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76"}),
        (_Path, {"d": "m16 9-5.5 5.5L8 12"}),
    ],
    "vibrate": [
        (_Path, {"d": "m2 8 2 2-2 2 2 2-2 2"}),
        (_Path, {"d": "m22 8-2 2 2 2-2 2 2 2"}),
        (_Rect, {"x": 8, "y": 5, "width": 8, "height": 14, "rx": 2}),
    ],
    "vibrate-off": [
        (_Path, {"d": "M10.657 5H14a2 2 0 0 1 2 2v3.343"}),
        (_Path, {"d": "M16 16v1a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2V8"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "m2 8 2 2-2 2 2 2-2 2"}),
        (_Path, {"d": "m22 8-2 2 2 2-2 2 2 2"}),
    ],
    "video": [
        (_Path, {"d": "m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"}),
        (_Rect, {"x": 2, "y": 6, "width": 14, "height": 12, "rx": 2}),
    ],
    "video-camera": [
        (_Path, {"d": "m15.75 10.5 4.72-4.72a.75.75 0 0 1 1.28.53v11.38a.75.75 0 0 1-1.28.53l-4.72-4.72M4.5 18.75h9a2.25 2.25 0 0 0 2.25-2.25v-9a2.25 2.25 0 0 0-2.25-2.25h-9A2.25 2.25 0 0 0 2.25 7.5v9a2.25 2.25 0 0 0 2.25 2.25Z"}),
    ],
    "video-camera-slash": [
        (_Path, {"d": "m15.75 10.5 4.72-4.72a.75.75 0 0 1 1.28.53v11.38a.75.75 0 0 1-1.28.53l-4.72-4.72M12 18.75H4.5a2.25 2.25 0 0 1-2.25-2.25V9m12.841 9.091L16.5 19.5m-1.409-1.409c.407-.407.659-.97.659-1.591v-9a2.25 2.25 0 0 0-2.25-2.25h-9c-.621 0-1.184.252-1.591.659m12.182 12.182L2.909 5.909M1.5 4.5l1.409 1.409"}),
    ],
    "video-off": [
        (_Path, {"d": "M10.66 6H14a2 2 0 0 1 2 2v2.5l5.248-3.062A.5.5 0 0 1 22 7.87v8.196"}),
        (_Path, {"d": "M16 16a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h2"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "videotape": [
        (_Rect, {"width": 20, "height": 16, "x": 2, "y": 4, "rx": 2}),
        (_Path, {"d": "M2 8h20"}),
        (_Circle, {"cx": 8, "cy": 14, "r": 2}),
        (_Path, {"d": "M8 12h8"}),
        (_Circle, {"cx": 16, "cy": 14, "r": 2}),
    ],
    "view": [
        (_Path, {"d": "M21 17v2a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-2"}),
        (_Path, {"d": "M21 7V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v2"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 1}),
        (_Path, {"d": "M18.944 12.33a1 1 0 0 0 0-.66 7.5 7.5 0 0 0-13.888 0 1 1 0 0 0 0 .66 7.5 7.5 0 0 0 13.888 0"}),
    ],
    "view-columns": [
        (_Path, {"d": "M9 4.5v15m6-15v15m-10.875 0h15.75c.621 0 1.125-.504 1.125-1.125V5.625c0-.621-.504-1.125-1.125-1.125H4.125C3.504 4.5 3 5.004 3 5.625v12.75c0 .621.504 1.125 1.125 1.125Z"}),
    ],
    "viewfinder-circle": [
        (_Path, {"d": "M7.5 3.75H6A2.25 2.25 0 0 0 3.75 6v1.5M16.5 3.75H18A2.25 2.25 0 0 1 20.25 6v1.5m0 9V18A2.25 2.25 0 0 1 18 20.25h-1.5m-9 0H6A2.25 2.25 0 0 1 3.75 18v-1.5M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"}),
    ],
    "virus": [
        (_Path, {"d": "M12 14.991h.01"}),
        (_Path, {"d": "M12 22v-3"}),
        (_Path, {"d": "M12 2v3"}),
        (_Path, {"d": "M13 22h-2"}),
        (_Path, {"d": "M13 2h-2"}),
        (_Path, {"d": "M13.99 10H14"}),
        (_Path, {"d": "m16.5 19.794-1-1.733"}),
        (_Path, {"d": "m16.5 4.205-1 1.732"}),
        (_Path, {"d": "m19.794 16.5-1.732-1"}),
        (_Path, {"d": "m19.794 7.5-1.732 1"}),
        (_Path, {"d": "M2 12h3"}),
        (_Path, {"d": "M2 13v-2"}),
        (_Path, {"d": "M22 12h-3"}),
        (_Path, {"d": "M22 13v-2"}),
        (_Path, {"d": "m4.206 16.5 1.732-1"}),
        (_Path, {"d": "m4.206 7.5 1.732 1"}),
        (_Path, {"d": "m7.5 19.794 1-1.733"}),
        (_Path, {"d": "m7.5 4.205 1 1.732"}),
        (_Path, {"d": "M9 12h.01"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 7}),
    ],
    "virus-off": [
        (_Path, {"d": "M10.01 10h.01"}),
        (_Path, {"d": "M12 14.991h.01"}),
        (_Path, {"d": "M12 22v-3"}),
        (_Path, {"d": "M12 2v3"}),
        (_Path, {"d": "M13 22h-2"}),
        (_Path, {"d": "M13 2h-2"}),
        (_Path, {"d": "m16.5 19.794-1-1.733"}),
        (_Path, {"d": "m16.5 4.205-1 1.732"}),
        (_Path, {"d": "M18.891 13.235a7 7 0 0 0-8.126-8.126"}),
        (_Path, {"d": "m19.794 7.5-1.732 1"}),
        (_Path, {"d": "M2 12h3"}),
        (_Path, {"d": "M2 13v-2"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M22 12h-3"}),
        (_Path, {"d": "M22 13v-2"}),
        (_Path, {"d": "m4.206 16.5 1.732-1"}),
        (_Path, {"d": "m4.206 7.5 1.732 1"}),
        (_Path, {"d": "M7.05 7.05a7 7 0 0 0 9.9 9.9"}),
        (_Path, {"d": "m7.5 19.794 1-1.733"}),
        (_Path, {"d": "M9 12h.01"}),
    ],
    "voicemail": [
        (_Circle, {"cx": 6, "cy": 12, "r": 4}),
        (_Circle, {"cx": 18, "cy": 12, "r": 4}),
        (_Line, {"x1": 6, "x2": 18, "y1": 16, "y2": 16}),
    ],
    "volcano": [
        (_Path, {"d": "M12 5V2"}),
        (_Path, {"d": "M19 3a3 3 0 0 0-2.83 2"}),
        (_Path, {"d": "M2 22c1.817-2.18 3.378-4.49 4.551-7a24.6 24.6 0 0 0 1.794-5.316.856.856 0 0 1 1.26-.566l.88.472a3 3 0 0 0 3.03 0l.878-.47a.856.856 0 0 1 1.261.565A25 25 0 0 0 17.942 16c1.104 2.127 2.485 4.112 4.058 6"}),
        (_Path, {"d": "M5 3a3 3 0 0 1 2.83 2"}),
        (_Path, {"d": "M6.551 15H9a2 2 0 0 1 2 2v1a2 2 0 0 0 4 0v-1a1 1 0 0 1 1-1h1.942"}),
    ],
    "volleyball": [
        (_Path, {"d": "M11 7a16 16 20 0 1 10.98 4.362"}),
        (_Path, {"d": "M12 12a13 13 0 0 1-8.66 5"}),
        (_Path, {"d": "M16.83 13.634a16 16 0 0 1-9.267 7.328"}),
        (_Path, {"d": "M20.66 17A13 13 0 0 0 12 12a13 13 0 0 1 0-10"}),
        (_Path, {"d": "M8.17 15.366a16 16 0 0 1-1.713-11.69"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
    ],
    "volume": [
        (_Path, {"d": "M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z"}),
    ],
    "volume-1": [
        (_Path, {"d": "M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z"}),
        (_Path, {"d": "M16 9a5 5 0 0 1 0 6"}),
    ],
    "volume-2": [
        (_Path, {"d": "M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z"}),
        (_Path, {"d": "M16 9a5 5 0 0 1 0 6"}),
        (_Path, {"d": "M19.364 18.364a9 9 0 0 0 0-12.728"}),
    ],
    "volume-off": [
        (_Path, {"d": "M16 9a5 5 0 0 1 .95 2.293"}),
        (_Path, {"d": "M19.364 5.636a9 9 0 0 1 1.889 9.96"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "m7 7-.587.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298V11"}),
        (_Path, {"d": "M9.828 4.172A.686.686 0 0 1 11 4.657v.686"}),
    ],
    "volume-x": [
        (_Path, {"d": "M11 4.702a.7.7 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.7.7 0 0 0 11 19.298z"}),
        (_Path, {"d": "m16.5 14.5 5-5"}),
        (_Path, {"d": "m16.5 9.5 5 5"}),
    ],
    "vote": [
        (_Path, {"d": "m9 12 2 2 4-4"}),
        (_Path, {"d": "M5 7c0-1.1.9-2 2-2h10a2 2 0 0 1 2 2v12H5z"}),
        (_Path, {"d": "M22 19H2"}),
    ],
    "wallet": [
        (_Path, {"d": "M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"}),
        (_Path, {"d": "M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"}),
    ],
    "wallet-2": [
        (_Path, {"d": "M17 14h.01"}),
        (_Path, {"d": "M7 7h12a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14"}),
    ],
    "wallet-cards": [
        (_Path, {"d": "M3 11h3.75a2 2 0 0 1 1.6.8l.45.6a4 4 0 0 0 6.4 0l.45-.6a2 2 0 0 1 1.6-.8H21"}),
        (_Path, {"d": "M3 7h18"}),
        (_Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
    ],
    "wallet-minimal": [
        (_Path, {"d": "M17 14h.01"}),
        (_Path, {"d": "M7 7h12a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14"}),
    ],
    "wallpaper": [
        (_Path, {"d": "M12 17v4"}),
        (_Path, {"d": "M8 21h8"}),
        (_Path, {"d": "m9 17 6.1-6.1a2 2 0 0 1 2.81.01L22 15"}),
        (_Circle, {"cx": 8, "cy": 9, "r": 2}),
        (_Rect, {"x": 2, "y": 3, "width": 20, "height": 14, "rx": 2}),
    ],
    "wand": [
        (_Path, {"d": "M15 4V2"}),
        (_Path, {"d": "M15 16v-2"}),
        (_Path, {"d": "M8 9h2"}),
        (_Path, {"d": "M20 9h2"}),
        (_Path, {"d": "M17.8 11.8 19 13"}),
        (_Path, {"d": "M15 9h.01"}),
        (_Path, {"d": "M17.8 6.2 19 5"}),
        (_Path, {"d": "m3 21 9-9"}),
        (_Path, {"d": "M12.2 6.2 11 5"}),
    ],
    "wand-2": [
        (_Path, {"d": "m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72"}),
        (_Path, {"d": "m14 7 3 3"}),
        (_Path, {"d": "M5 6v4"}),
        (_Path, {"d": "M19 14v4"}),
        (_Path, {"d": "M10 2v2"}),
        (_Path, {"d": "M7 8H3"}),
        (_Path, {"d": "M21 16h-4"}),
        (_Path, {"d": "M11 3H9"}),
    ],
    "wand-sparkles": [
        (_Path, {"d": "m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72"}),
        (_Path, {"d": "m14 7 3 3"}),
        (_Path, {"d": "M5 6v4"}),
        (_Path, {"d": "M19 14v4"}),
        (_Path, {"d": "M10 2v2"}),
        (_Path, {"d": "M7 8H3"}),
        (_Path, {"d": "M21 16h-4"}),
        (_Path, {"d": "M11 3H9"}),
    ],
    "warehouse": [
        (_Path, {"d": "M18 21V10a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1v11"}),
        (_Path, {"d": "M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8a2 2 0 0 1 1.132-1.803l7.95-3.974a2 2 0 0 1 1.837 0l7.948 3.974A2 2 0 0 1 22 8z"}),
        (_Path, {"d": "M6 13h12"}),
        (_Path, {"d": "M6 17h12"}),
    ],
    "warehouse-waves": [
        (_Path, {"d": "M2 11V8a2 2 0 0 1 1.132-1.803l7.95-3.974a2 2 0 0 1 1.837 0l7.948 3.974A2 2 0 0 1 22 8v3"}),
        (_Path, {"d": "M6 11v-1a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"}),
        (_Path, {"d": "M2 16q2.5 2 5 0t5 0 5 0 5 0"}),
        (_Path, {"d": "M2 21q2.5 2 5 0t5 0 5 0 5 0"}),
    ],
    "washing-machine": [
        (_Path, {"d": "M3 6h3"}),
        (_Path, {"d": "M17 6h.01"}),
        (_Rect, {"width": 18, "height": 20, "x": 3, "y": 2, "rx": 2}),
        (_Circle, {"cx": 12, "cy": 13, "r": 5}),
        (_Path, {"d": "M12 18a2.5 2.5 0 0 0 0-5 2.5 2.5 0 0 1 0-5"}),
    ],
    "watch": [
        (_Path, {"d": "M12 10v2.2l1.6 1"}),
        (_Path, {"d": "m16.13 7.66-.81-4.05a2 2 0 0 0-2-1.61h-2.68a2 2 0 0 0-2 1.61l-.78 4.05"}),
        (_Path, {"d": "m7.88 16.36.8 4a2 2 0 0 0 2 1.61h2.72a2 2 0 0 0 2-1.61l.81-4.05"}),
        (_Circle, {"cx": 12, "cy": 12, "r": 6}),
    ],
    "waves": [
        (_Path, {"d": "M2 12q2.5 2 5 0t5 0 5 0 5 0"}),
        (_Path, {"d": "M2 19q2.5 2 5 0t5 0 5 0 5 0"}),
        (_Path, {"d": "M2 5q2.5 2 5 0t5 0 5 0 5 0"}),
    ],
    "waves-arrow-down": [
        (_Path, {"d": "M12 3v6l3-3"}),
        (_Path, {"d": "M2 14c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "M2 20c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "m9 6 3 3"}),
    ],
    "waves-arrow-up": [
        (_Path, {"d": "M12 3v6"}),
        (_Path, {"d": "M2 14c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "M2 20c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "m9 6 3-3 3 3"}),
    ],
    "waves-horizontal": [
        (_Path, {"d": "M2 12q2.5 2 5 0t5 0 5 0 5 0"}),
        (_Path, {"d": "M2 19q2.5 2 5 0t5 0 5 0 5 0"}),
        (_Path, {"d": "M2 5q2.5 2 5 0t5 0 5 0 5 0"}),
    ],
    "waves-ladder": [
        (_Path, {"d": "M19 5a2 2 0 0 0-2 2v11"}),
        (_Path, {"d": "M2 18c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"}),
        (_Path, {"d": "M7 13h10"}),
        (_Path, {"d": "M7 9h10"}),
        (_Path, {"d": "M9 5a2 2 0 0 0-2 2v11"}),
    ],
    "waves-vertical": [
        (_Path, {"d": "M12 2q2 2.5 0 5t0 5 0 5 0 5"}),
        (_Path, {"d": "M19 2q2 2.5 0 5t0 5 0 5 0 5"}),
        (_Path, {"d": "M5 2q2 2.5 0 5t0 5 0 5 0 5"}),
    ],
    "waypoints": [
        (_Path, {"d": "m10.586 5.414-5.172 5.172"}),
        (_Path, {"d": "m18.586 13.414-5.172 5.172"}),
        (_Path, {"d": "M6 12h12"}),
        (_Circle, {"cx": 12, "cy": 20, "r": 2}),
        (_Circle, {"cx": 12, "cy": 4, "r": 2}),
        (_Circle, {"cx": 20, "cy": 12, "r": 2}),
        (_Circle, {"cx": 4, "cy": 12, "r": 2}),
    ],
    "webcam": [
        (_Circle, {"cx": 12, "cy": 10, "r": 8}),
        (_Circle, {"cx": 12, "cy": 10, "r": 3}),
        (_Path, {"d": "M7 22h10"}),
        (_Path, {"d": "M12 22v-4"}),
    ],
    "webcam-off": [
        (_Path, {"d": "M12 22v-4"}),
        (_Path, {"d": "M12.754 7.096a3 3 0 0 1 2.15 2.15"}),
        (_Path, {"d": "M12.863 12.873a3 3 0 0 1-3.736-3.735"}),
        (_Path, {"d": "M16.566 16.57A8 8 0 0 1 5.43 5.433"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "M7 22h10"}),
        (_Path, {"d": "M8.478 2.817a8 8 0 0 1 10.705 10.705"}),
    ],
    "webhook": [
        (_Path, {"d": "M18 16.98h-5.99c-1.1 0-1.95.94-2.48 1.9A4 4 0 0 1 2 17c.01-.7.2-1.4.57-2"}),
        (_Path, {"d": "m6 17 3.13-5.78c.53-.97.1-2.18-.5-3.1a4 4 0 1 1 6.89-4.06"}),
        (_Path, {"d": "m12 6 3.13 5.73C15.66 12.7 16.9 13 18 13a4 4 0 0 1 0 8"}),
    ],
    "webhook-off": [
        (_Path, {"d": "M17 17h-5c-1.09-.02-1.94.92-2.5 1.9A3 3 0 1 1 2.57 15"}),
        (_Path, {"d": "M9 3.4a4 4 0 0 1 6.52.66"}),
        (_Path, {"d": "m6 17 3.1-5.8a2.5 2.5 0 0 0 .057-2.05"}),
        (_Path, {"d": "M20.3 20.3a4 4 0 0 1-2.3.7"}),
        (_Path, {"d": "M18.6 13a4 4 0 0 1 3.357 3.414"}),
        (_Path, {"d": "m12 6 .6 1"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "weight": [
        (_Circle, {"cx": 12, "cy": 5, "r": 3}),
        (_Path, {"d": "M6.5 8a2 2 0 0 0-1.905 1.46L2.1 18.5A2 2 0 0 0 4 21h16a2 2 0 0 0 1.925-2.54L19.4 9.5A2 2 0 0 0 17.48 8Z"}),
    ],
    "weight-tilde": [
        (_Path, {"d": "M6.5 8a2 2 0 0 0-1.906 1.46L2.1 18.5A2 2 0 0 0 4 21h16a2 2 0 0 0 1.925-2.54L19.4 9.5A2 2 0 0 0 17.48 8z"}),
        (_Path, {"d": "M7.999 15a2.5 2.5 0 0 1 4 0 2.5 2.5 0 0 0 4 0"}),
        (_Circle, {"cx": 12, "cy": 5, "r": 3}),
    ],
    "wheat": [
        (_Path, {"d": "M2 22 16 8"}),
        (_Path, {"d": "M3.47 12.53 5 11l1.53 1.53a3.5 3.5 0 0 1 0 4.94L5 19l-1.53-1.53a3.5 3.5 0 0 1 0-4.94"}),
        (_Path, {"d": "M7.47 8.53 9 7l1.53 1.53a3.5 3.5 0 0 1 0 4.94L9 15l-1.53-1.53a3.5 3.5 0 0 1 0-4.94"}),
        (_Path, {"d": "M11.47 4.53 13 3l1.53 1.53a3.5 3.5 0 0 1 0 4.94L13 11l-1.53-1.53a3.5 3.5 0 0 1 0-4.94"}),
        (_Path, {"d": "M20 2h2v2a4 4 0 0 1-4 4h-2V6a4 4 0 0 1 4-4"}),
        (_Path, {"d": "M11.47 17.47 13 19l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L5 19l1.53-1.53a3.5 3.5 0 0 1 4.94 0"}),
        (_Path, {"d": "M15.47 13.47 17 15l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L9 15l1.53-1.53a3.5 3.5 0 0 1 4.94 0"}),
        (_Path, {"d": "M19.47 9.47 21 11l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L13 11l1.53-1.53a3.5 3.5 0 0 1 4.94 0"}),
    ],
    "wheat-off": [
        (_Path, {"d": "m2 22 10-10"}),
        (_Path, {"d": "m16 8-1.17 1.17"}),
        (_Path, {"d": "M3.47 12.53 5 11l1.53 1.53a3.5 3.5 0 0 1 0 4.94L5 19l-1.53-1.53a3.5 3.5 0 0 1 0-4.94"}),
        (_Path, {"d": "m8 8-.53.53a3.5 3.5 0 0 0 0 4.94L9 15l1.53-1.53c.55-.55.88-1.25.98-1.97"}),
        (_Path, {"d": "M10.91 5.26c.15-.26.34-.51.56-.73L13 3l1.53 1.53a3.5 3.5 0 0 1 .28 4.62"}),
        (_Path, {"d": "M20 2h2v2a4 4 0 0 1-4 4h-2V6a4 4 0 0 1 4-4"}),
        (_Path, {"d": "M11.47 17.47 13 19l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L5 19l1.53-1.53a3.5 3.5 0 0 1 4.94 0"}),
        (_Path, {"d": "m16 16-.53.53a3.5 3.5 0 0 1-4.94 0L9 15l1.53-1.53a3.5 3.5 0 0 1 1.97-.98"}),
        (_Path, {"d": "M18.74 13.09c.26-.15.51-.34.73-.56L21 11l-1.53-1.53a3.5 3.5 0 0 0-4.62-.28"}),
        (_Line, {"x1": 2, "x2": 22, "y1": 2, "y2": 22}),
    ],
    "whistle": [
        (_Path, {"d": "M10 6v4"}),
        (_Path, {"d": "M21 6a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-5.675A7 7 0 1 1 9 6z"}),
    ],
    "whole-word": [
        (_Circle, {"cx": 7, "cy": 12, "r": 3}),
        (_Path, {"d": "M10 9v6"}),
        (_Circle, {"cx": 17, "cy": 12, "r": 3}),
        (_Path, {"d": "M14 7v8"}),
        (_Path, {"d": "M22 17v1c0 .5-.5 1-1 1H3c-.5 0-1-.5-1-1v-1"}),
    ],
    "wifi": [
        (_Path, {"d": "M12 20h.01"}),
        (_Path, {"d": "M2 8.82a15 15 0 0 1 20 0"}),
        (_Path, {"d": "M5 12.859a10 10 0 0 1 14 0"}),
        (_Path, {"d": "M8.5 16.429a5 5 0 0 1 7 0"}),
    ],
    "wifi-cog": [
        (_Path, {"d": "m14.305 19.53.923-.382"}),
        (_Path, {"d": "m15.228 16.852-.923-.383"}),
        (_Path, {"d": "m16.852 15.228-.383-.923"}),
        (_Path, {"d": "m16.852 20.772-.383.924"}),
        (_Path, {"d": "m19.148 15.228.383-.923"}),
        (_Path, {"d": "m19.53 21.696-.382-.924"}),
        (_Path, {"d": "M2 8.82a15 15 0 0 1 20 0"}),
        (_Path, {"d": "m20.772 16.852.924-.383"}),
        (_Path, {"d": "m20.772 19.148.924.383"}),
        (_Path, {"d": "M5 12.859a10 10 0 0 1 10.18-2.342"}),
        (_Path, {"d": "M8.5 16.429a5 5 0 0 1 1.998-1.2"}),
        (_Circle, {"cx": 18, "cy": 18, "r": 3}),
    ],
    "wifi-high": [
        (_Path, {"d": "M12 20h.01"}),
        (_Path, {"d": "M5 12.859a10 10 0 0 1 14 0"}),
        (_Path, {"d": "M8.5 16.429a5 5 0 0 1 7 0"}),
    ],
    "wifi-lock": [
        (_Path, {"d": "M2 8.82a15 15 0 0 1 20 0"}),
        (_Path, {"d": "M20 16v-2a2 2 0 0 0-4 0v2"}),
        (_Path, {"d": "M5 12.859a10 10 0 0 1 8.436-2.756"}),
        (_Path, {"d": "M8.5 16.429a5 5 0 0 1 1.794-1.13"}),
        (_Rect, {"x": 14, "y": 16, "width": 8, "height": 5, "rx": 1}),
    ],
    "wifi-low": [
        (_Path, {"d": "M12 20h.01"}),
        (_Path, {"d": "M8.5 16.429a5 5 0 0 1 7 0"}),
    ],
    "wifi-off": [
        (_Path, {"d": "M12 20h.01"}),
        (_Path, {"d": "M8.5 16.429a5 5 0 0 1 7 0"}),
        (_Path, {"d": "M5 12.859a10 10 0 0 1 5.17-2.69"}),
        (_Path, {"d": "M19 12.859a10 10 0 0 0-2.007-1.523"}),
        (_Path, {"d": "M2 8.82a15 15 0 0 1 4.177-2.643"}),
        (_Path, {"d": "M22 8.82a15 15 0 0 0-11.288-3.764"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "wifi-pen": [
        (_Path, {"d": "M2 8.82a15 15 0 0 1 20 0"}),
        (_Path, {"d": "M21.378 16.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"}),
        (_Path, {"d": "M5 12.859a10 10 0 0 1 10.5-2.222"}),
        (_Path, {"d": "M8.5 16.429a5 5 0 0 1 3-1.406"}),
    ],
    "wifi-sync": [
        (_Path, {"d": "M11.965 10.105v4L13.5 12.5a5 5 0 0 1 8 1.5"}),
        (_Path, {"d": "M11.965 14.105h4"}),
        (_Path, {"d": "M17.965 18.105h4L20.43 19.71a5 5 0 0 1-8-1.5"}),
        (_Path, {"d": "M2 8.82a15 15 0 0 1 20 0"}),
        (_Path, {"d": "M21.965 22.105v-4"}),
        (_Path, {"d": "M5 12.86a10 10 0 0 1 3-2.032"}),
        (_Path, {"d": "M8.5 16.429h.01"}),
    ],
    "wifi-zero": [
        (_Path, {"d": "M12 20h.01"}),
    ],
    "wind": [
        (_Path, {"d": "M12.8 19.6A2 2 0 1 0 14 16H2"}),
        (_Path, {"d": "M17.5 8a2.5 2.5 0 1 1 2 4H2"}),
        (_Path, {"d": "M9.8 4.4A2 2 0 1 1 11 8H2"}),
    ],
    "wind-arrow-down": [
        (_Path, {"d": "M11 3v6"}),
        (_Path, {"d": "M12.8 20.6A2 2 0 1 0 14 17H2"}),
        (_Path, {"d": "M17.5 9a2.5 2.5 0 1 1 2 4H2"}),
        (_Path, {"d": "m8 6 3 3 3-3"}),
    ],
    "wind-arrow-up": [
        (_Path, {"d": "M11 3v6"}),
        (_Path, {"d": "M12.8 20.6A2 2 0 1 0 14 17H2"}),
        (_Path, {"d": "M17.5 9a2.5 2.5 0 1 1 2 4H2"}),
        (_Path, {"d": "m8 6 3-3 3 3"}),
    ],
    "window": [
        (_Path, {"d": "M3 8.25V18a2.25 2.25 0 0 0 2.25 2.25h13.5A2.25 2.25 0 0 0 21 18V8.25m-18 0V6a2.25 2.25 0 0 1 2.25-2.25h13.5A2.25 2.25 0 0 1 21 6v2.25m-18 0h18M5.25 6h.008v.008H5.25V6ZM7.5 6h.008v.008H7.5V6Zm2.25 0h.008v.008H9.75V6Z"}),
    ],
    "wine": [
        (_Path, {"d": "M8 22h8"}),
        (_Path, {"d": "M7 10h10"}),
        (_Path, {"d": "M12 15v7"}),
        (_Path, {"d": "M12 15a5 5 0 0 0 5-5c0-2-.5-4-2-8H9c-1.5 4-2 6-2 8a5 5 0 0 0 5 5"}),
    ],
    "wine-off": [
        (_Path, {"d": "M8 22h8"}),
        (_Path, {"d": "M7 10h3m7 0h-1.343"}),
        (_Path, {"d": "M12 15v7"}),
        (_Path, {"d": "M7.307 7.307A12.3 12.3 0 0 0 7 10a5 5 0 0 0 7.391 4.391M8.638 2.981Q8.807 2.511 9 2h6c1.5 4 2 6 2 8q-.001.613-.145 1.198"}),
        (_Line, {"x1": 2, "x2": 22, "y1": 2, "y2": 22}),
    ],
    "workflow": [
        (_Rect, {"width": 8, "height": 8, "x": 3, "y": 3, "rx": 2}),
        (_Path, {"d": "M7 11v4a2 2 0 0 0 2 2h4"}),
        (_Rect, {"width": 8, "height": 8, "x": 13, "y": 13, "rx": 2}),
    ],
    "worm": [
        (_Path, {"d": "m19 12-1.5 3"}),
        (_Path, {"d": "M19.63 18.81 22 20"}),
        (_Path, {"d": "M6.47 8.23a1.68 1.68 0 0 1 2.44 1.93l-.64 2.08a6.76 6.76 0 0 0 10.16 7.67l.42-.27a1 1 0 1 0-2.73-4.21l-.42.27a1.76 1.76 0 0 1-2.63-1.99l.64-2.08A6.66 6.66 0 0 0 3.94 3.9l-.7.4a1 1 0 1 0 2.55 4.34z"}),
    ],
    "wrap-text": [
        (_Path, {"d": "m16 16-3 3 3 3"}),
        (_Path, {"d": "M3 12h14.5a1 1 0 0 1 0 7H13"}),
        (_Path, {"d": "M3 19h6"}),
        (_Path, {"d": "M3 5h18"}),
    ],
    "wrench": [
        (_Path, {"d": "M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.106-3.105c.32-.322.863-.22.983.218a6 6 0 0 1-8.259 7.057l-7.91 7.91a1 1 0 0 1-2.999-3l7.91-7.91a6 6 0 0 1 7.057-8.259c.438.12.54.662.219.984z"}),
    ],
    "wrench-off": [
        (_Path, {"d": "M10.747 5.093a6 6 0 0 1 6.841-2.882c.438.12.54.662.219.984L14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.106-3.105c.32-.322.863-.22.983.218a6 6 0 0 1-2.882 6.842"}),
        (_Path, {"d": "m13.5 13.5-7.88 7.88a1 1 0 0 1-2.999-3l7.88-7.88"}),
        (_Path, {"d": "m2 2 20 20"}),
    ],
    "wrench-screwdriver": [
        (_Path, {"d": "M11.42 15.17 17.25 21A2.652 2.652 0 0 0 21 17.25l-5.877-5.877M11.42 15.17l2.496-3.03c.317-.384.74-.626 1.208-.766M11.42 15.17l-4.655 5.653a2.548 2.548 0 1 1-3.586-3.586l6.837-5.63m5.108-.233c.55-.164 1.163-.188 1.743-.14a4.5 4.5 0 0 0 4.486-6.336l-3.276 3.277a3.004 3.004 0 0 1-2.25-2.25l3.276-3.276a4.5 4.5 0 0 0-6.336 4.486c.091 1.076-.071 2.264-.904 2.95l-.102.085m-1.745 1.437L5.909 7.5H4.5L2.25 3.75l1.5-1.5L7.5 4.5v1.409l4.26 4.26m-1.745 1.437 1.745-1.437m6.615 8.206L15.75 15.75M4.867 19.125h.008v.008h-.008v-.008Z"}),
    ],
    "x": [
        (_Path, {"d": "M18 6 6 18"}),
        (_Path, {"d": "m6 6 12 12"}),
    ],
    "x-circle": [
        (_Circle, {"cx": 12, "cy": 12, "r": 10}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "x-line-top": [
        (_Path, {"d": "M18 4H6"}),
        (_Path, {"d": "M18 8 6 20"}),
        (_Path, {"d": "m6 8 12 12"}),
    ],
    "x-mark": [
        (_Path, {"d": "M6 18 18 6M6 6l12 12"}),
    ],
    "x-octagon": [
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "M2.586 16.726A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2h6.624a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586z"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "x-square": [
        (_Rect, {"width": 18, "height": 18, "x": 3, "y": 3, "rx": 2, "ry": 2}),
        (_Path, {"d": "m15 9-6 6"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "zap": [
        (_Path, {"d": "M15.914 4a1.5 1.5 0 0 0-2.474-1.561l-9 9A1.5 1.5 0 0 0 5.5 14h4.002a.5.5 0 0 1 .471.666L8.086 20a1.5 1.5 0 0 0 2.475 1.56l9-9A1.5 1.5 0 0 0 18.5 10h-3.997a.5.5 0 0 1-.472-.667z"}),
    ],
    "zap-off": [
        (_Path, {"d": "M10.768 5.111 13.44 2.44a1.5 1.5 0 0 1 2.474 1.561l-1.633 4.625"}),
        (_Path, {"d": "m18.889 13.232.672-.672A1.5 1.5 0 0 0 18.5 10h-2.844"}),
        (_Path, {"d": "m2 2 20 20"}),
        (_Path, {"d": "m7.94 7.94-3.5 3.499A1.5 1.5 0 0 0 5.5 14h4.002a.5.5 0 0 1 .471.666L8.086 20a1.5 1.5 0 0 0 2.475 1.56l5.5-5.5"}),
    ],
    "zodiac-aquarius": [
        (_Path, {"d": "m2 10 2.456-3.684a.7.7 0 0 1 1.106-.013l2.39 3.413a.7.7 0 0 0 1.096-.001l2.402-3.432a.7.7 0 0 1 1.098 0l2.402 3.432a.7.7 0 0 0 1.098 0l2.389-3.413a.7.7 0 0 1 1.106.013L22 10"}),
        (_Path, {"d": "m2 18.002 2.456-3.684a.7.7 0 0 1 1.106-.013l2.39 3.413a.7.7 0 0 0 1.097 0l2.402-3.432a.7.7 0 0 1 1.098 0l2.402 3.432a.7.7 0 0 0 1.098 0l2.389-3.413a.7.7 0 0 1 1.106.013L22 18.002"}),
    ],
    "zodiac-aries": [
        (_Path, {"d": "M12 7.5a4.5 4.5 0 1 1 5 4.5"}),
        (_Path, {"d": "M7 12a4.5 4.5 0 1 1 5-4.5V21"}),
    ],
    "zodiac-cancer": [
        (_Path, {"d": "M21 14.5A9 6.5 0 0 1 5.5 19"}),
        (_Path, {"d": "M3 9.5A9 6.5 0 0 1 18.5 5"}),
        (_Circle, {"cx": 17.5, "cy": 14.5, "r": 3.5}),
        (_Circle, {"cx": 6.5, "cy": 9.5, "r": 3.5}),
    ],
    "zodiac-capricorn": [
        (_Path, {"d": "M11 21a3 3 0 0 0 3-3V6.5a1 1 0 0 0-7 0"}),
        (_Path, {"d": "M7 19V6a3 3 0 0 0-3-3"}),
        (_Circle, {"cx": 17, "cy": 17, "r": 3}),
    ],
    "zodiac-gemini": [
        (_Path, {"d": "M16 4.525v14.948"}),
        (_Path, {"d": "M20 3A17 17 0 0 1 4 3"}),
        (_Path, {"d": "M4 21a17 17 0 0 1 16 0"}),
        (_Path, {"d": "M8 4.525v14.948"}),
    ],
    "zodiac-leo": [
        (_Path, {"d": "M10 16c0-4-3-4.5-3-8a5 5 0 0 1 10 0c0 3.466-3 6.196-3 10a3 3 0 0 0 6 0"}),
        (_Circle, {"cx": 7, "cy": 16, "r": 3}),
    ],
    "zodiac-libra": [
        (_Path, {"d": "M3 16h6.857c.162-.012.19-.323.038-.38a6 6 0 1 1 4.212 0c-.153.057-.125.368.038.38H21"}),
        (_Path, {"d": "M3 20h18"}),
    ],
    "zodiac-ophiuchus": [
        (_Path, {"d": "M3 10a6.06 6.06 0 0 1 9 0 6.06 6.06 0 0 0 9 0"}),
        (_Path, {"d": "M6 3v12a6 6 0 0 0 12 0V3"}),
    ],
    "zodiac-pisces": [
        (_Path, {"d": "M19 21a15 15 0 0 1 0-18"}),
        (_Path, {"d": "M20 12H4"}),
        (_Path, {"d": "M5 3a15 15 0 0 1 0 18"}),
    ],
    "zodiac-sagittarius": [
        (_Path, {"d": "M15 3h6v6"}),
        (_Path, {"d": "M21 3 3 21"}),
        (_Path, {"d": "m9 9 6 6"}),
    ],
    "zodiac-scorpio": [
        (_Path, {"d": "M10 19V5.5a1 1 0 0 1 5 0V17a2 2 0 0 0 2 2h5l-3-3"}),
        (_Path, {"d": "m22 19-3 3"}),
        (_Path, {"d": "M5 19V5.5a1 1 0 0 1 5 0"}),
        (_Path, {"d": "M5 5.5A2.5 2.5 0 0 0 2.5 3"}),
    ],
    "zodiac-taurus": [
        (_Circle, {"cx": 12, "cy": 15, "r": 6}),
        (_Path, {"d": "M18 3A6 6 0 0 1 6 3"}),
    ],
    "zodiac-virgo": [
        (_Path, {"d": "M11 5.5a1 1 0 0 1 5 0V16a5 5 0 0 0 5 5"}),
        (_Path, {"d": "M16 11.5a1 1 0 0 1 5 0V16a5 5 0 0 1-5 5"}),
        (_Path, {"d": "M6 19V6a3 3 0 0 0-3-3"}),
        (_Path, {"d": "M6 5.5a1 1 0 0 1 5 0V19"}),
    ],
    "zoom-in": [
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
        (_Line, {"x1": 21, "x2": 16.65, "y1": 21, "y2": 16.65}),
        (_Line, {"x1": 11, "x2": 11, "y1": 8, "y2": 14}),
        (_Line, {"x1": 8, "x2": 14, "y1": 11, "y2": 11}),
    ],
    "zoom-out": [
        (_Circle, {"cx": 11, "cy": 11, "r": 8}),
        (_Line, {"x1": 21, "x2": 16.65, "y1": 21, "y2": 16.65}),
        (_Line, {"x1": 8, "x2": 14, "y1": 11, "y2": 11}),
    ],
}


def _pascal(name: str) -> str:
    return "".join(part.capitalize() for part in name.split("-"))


def _draw(name: str, size: int, color: str | None, strokeWidth: float) -> Element:
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
        >
            {[primitive(**attrs) for primitive, attrs in ICON_NODES[name]]}
        </Svg>
    )


def _make(name: str) -> Any:
    def Icon(
        size: int = 24,
        color: str | None = None,
        strokeWidth: float = 1.5,
    ) -> Element:
        return _draw(name, size, color, strokeWidth)

    Icon.__name__ = _pascal(name)
    Icon.__qualname__ = _pascal(name)
    return Icon


def iconNames() -> tuple[str, ...]:
    """Return every icon name (kebab-case)."""
    return tuple(sorted(ICON_NODES))


# One component per icon: User, Search, ArrowDown01...
# Colliding Pascal names (arrow-down-0-1 / arrow-down-01) get a numeric suffix.
__all__ = ["iconNames"]
AArrowDown = _make("a-arrow-down")
__all__.append("AArrowDown")
AArrowUp = _make("a-arrow-up")
__all__.append("AArrowUp")
ALargeSmall = _make("a-large-small")
__all__.append("ALargeSmall")
AcademicCap = _make("academic-cap")
__all__.append("AcademicCap")
Accessibility = _make("accessibility")
__all__.append("Accessibility")
Activity = _make("activity")
__all__.append("Activity")
ActivitySquare = _make("activity-square")
__all__.append("ActivitySquare")
Ad = _make("ad")
__all__.append("Ad")
AdjustmentsHorizontal = _make("adjustments-horizontal")
__all__.append("AdjustmentsHorizontal")
AdjustmentsVertical = _make("adjustments-vertical")
__all__.append("AdjustmentsVertical")
AirVent = _make("air-vent")
__all__.append("AirVent")
Airplay = _make("airplay")
__all__.append("Airplay")
AlarmCheck = _make("alarm-check")
__all__.append("AlarmCheck")
AlarmClock = _make("alarm-clock")
__all__.append("AlarmClock")
AlarmClockCheck = _make("alarm-clock-check")
__all__.append("AlarmClockCheck")
AlarmClockMinus = _make("alarm-clock-minus")
__all__.append("AlarmClockMinus")
AlarmClockOff = _make("alarm-clock-off")
__all__.append("AlarmClockOff")
AlarmClockPlus = _make("alarm-clock-plus")
__all__.append("AlarmClockPlus")
AlarmMinus = _make("alarm-minus")
__all__.append("AlarmMinus")
AlarmPlus = _make("alarm-plus")
__all__.append("AlarmPlus")
AlarmSmoke = _make("alarm-smoke")
__all__.append("AlarmSmoke")
Album = _make("album")
__all__.append("Album")
AlertCircle = _make("alert-circle")
__all__.append("AlertCircle")
AlertOctagon = _make("alert-octagon")
__all__.append("AlertOctagon")
AlertTriangle = _make("alert-triangle")
__all__.append("AlertTriangle")
AlignCenter = _make("align-center")
__all__.append("AlignCenter")
AlignCenterHorizontal = _make("align-center-horizontal")
__all__.append("AlignCenterHorizontal")
AlignCenterVertical = _make("align-center-vertical")
__all__.append("AlignCenterVertical")
AlignEndHorizontal = _make("align-end-horizontal")
__all__.append("AlignEndHorizontal")
AlignEndVertical = _make("align-end-vertical")
__all__.append("AlignEndVertical")
AlignHorizontalDistributeCenter = _make("align-horizontal-distribute-center")
__all__.append("AlignHorizontalDistributeCenter")
AlignHorizontalDistributeEnd = _make("align-horizontal-distribute-end")
__all__.append("AlignHorizontalDistributeEnd")
AlignHorizontalDistributeStart = _make("align-horizontal-distribute-start")
__all__.append("AlignHorizontalDistributeStart")
AlignHorizontalJustifyCenter = _make("align-horizontal-justify-center")
__all__.append("AlignHorizontalJustifyCenter")
AlignHorizontalJustifyEnd = _make("align-horizontal-justify-end")
__all__.append("AlignHorizontalJustifyEnd")
AlignHorizontalJustifyStart = _make("align-horizontal-justify-start")
__all__.append("AlignHorizontalJustifyStart")
AlignHorizontalSpaceAround = _make("align-horizontal-space-around")
__all__.append("AlignHorizontalSpaceAround")
AlignHorizontalSpaceBetween = _make("align-horizontal-space-between")
__all__.append("AlignHorizontalSpaceBetween")
AlignJustify = _make("align-justify")
__all__.append("AlignJustify")
AlignLeft = _make("align-left")
__all__.append("AlignLeft")
AlignRight = _make("align-right")
__all__.append("AlignRight")
AlignStartHorizontal = _make("align-start-horizontal")
__all__.append("AlignStartHorizontal")
AlignStartVertical = _make("align-start-vertical")
__all__.append("AlignStartVertical")
AlignVerticalDistributeCenter = _make("align-vertical-distribute-center")
__all__.append("AlignVerticalDistributeCenter")
AlignVerticalDistributeEnd = _make("align-vertical-distribute-end")
__all__.append("AlignVerticalDistributeEnd")
AlignVerticalDistributeStart = _make("align-vertical-distribute-start")
__all__.append("AlignVerticalDistributeStart")
AlignVerticalJustifyCenter = _make("align-vertical-justify-center")
__all__.append("AlignVerticalJustifyCenter")
AlignVerticalJustifyEnd = _make("align-vertical-justify-end")
__all__.append("AlignVerticalJustifyEnd")
AlignVerticalJustifyStart = _make("align-vertical-justify-start")
__all__.append("AlignVerticalJustifyStart")
AlignVerticalSpaceAround = _make("align-vertical-space-around")
__all__.append("AlignVerticalSpaceAround")
AlignVerticalSpaceBetween = _make("align-vertical-space-between")
__all__.append("AlignVerticalSpaceBetween")
Ambulance = _make("ambulance")
__all__.append("Ambulance")
Ampersand = _make("ampersand")
__all__.append("Ampersand")
Ampersands = _make("ampersands")
__all__.append("Ampersands")
Amphora = _make("amphora")
__all__.append("Amphora")
Anchor = _make("anchor")
__all__.append("Anchor")
Angle = _make("angle")
__all__.append("Angle")
Angry = _make("angry")
__all__.append("Angry")
Annoyed = _make("annoyed")
__all__.append("Annoyed")
Antenna = _make("antenna")
__all__.append("Antenna")
Anvil = _make("anvil")
__all__.append("Anvil")
Aperture = _make("aperture")
__all__.append("Aperture")
AppWindow = _make("app-window")
__all__.append("AppWindow")
AppWindowMac = _make("app-window-mac")
__all__.append("AppWindowMac")
AppWindowMacMinus = _make("app-window-mac-minus")
__all__.append("AppWindowMacMinus")
AppWindowMacPlus = _make("app-window-mac-plus")
__all__.append("AppWindowMacPlus")
AppWindowMacX = _make("app-window-mac-x")
__all__.append("AppWindowMacX")
AppWindowMinus = _make("app-window-minus")
__all__.append("AppWindowMinus")
AppWindowPlus = _make("app-window-plus")
__all__.append("AppWindowPlus")
AppWindowX = _make("app-window-x")
__all__.append("AppWindowX")
Apple = _make("apple")
__all__.append("Apple")
Archive = _make("archive")
__all__.append("Archive")
ArchiveArrowDown = _make("archive-arrow-down")
__all__.append("ArchiveArrowDown")
ArchiveArrowUp = _make("archive-arrow-up")
__all__.append("ArchiveArrowUp")
ArchiveBox = _make("archive-box")
__all__.append("ArchiveBox")
ArchiveBoxArrowDown = _make("archive-box-arrow-down")
__all__.append("ArchiveBoxArrowDown")
ArchiveBoxXMark = _make("archive-box-x-mark")
__all__.append("ArchiveBoxXMark")
ArchiveRestore = _make("archive-restore")
__all__.append("ArchiveRestore")
ArchiveX = _make("archive-x")
__all__.append("ArchiveX")
AreaChart = _make("area-chart")
__all__.append("AreaChart")
Armchair = _make("armchair")
__all__.append("Armchair")
ArmenianDram = _make("armenian-dram")
__all__.append("ArmenianDram")
ArrowBigDown = _make("arrow-big-down")
__all__.append("ArrowBigDown")
ArrowBigDownDash = _make("arrow-big-down-dash")
__all__.append("ArrowBigDownDash")
ArrowBigLeft = _make("arrow-big-left")
__all__.append("ArrowBigLeft")
ArrowBigLeftDash = _make("arrow-big-left-dash")
__all__.append("ArrowBigLeftDash")
ArrowBigRight = _make("arrow-big-right")
__all__.append("ArrowBigRight")
ArrowBigRightDash = _make("arrow-big-right-dash")
__all__.append("ArrowBigRightDash")
ArrowBigUp = _make("arrow-big-up")
__all__.append("ArrowBigUp")
ArrowBigUpDash = _make("arrow-big-up-dash")
__all__.append("ArrowBigUpDash")
ArrowDown = _make("arrow-down")
__all__.append("ArrowDown")
ArrowDown01 = _make("arrow-down-0-1")
__all__.append("ArrowDown01")
ArrowDown01_2 = _make("arrow-down-01")
__all__.append("ArrowDown01_2")
ArrowDown10 = _make("arrow-down-1-0")
__all__.append("ArrowDown10")
ArrowDown10_2 = _make("arrow-down-10")
__all__.append("ArrowDown10_2")
ArrowDownAZ = _make("arrow-down-a-z")
__all__.append("ArrowDownAZ")
ArrowDownAz = _make("arrow-down-az")
__all__.append("ArrowDownAz")
ArrowDownCircle = _make("arrow-down-circle")
__all__.append("ArrowDownCircle")
ArrowDownFromLine = _make("arrow-down-from-line")
__all__.append("ArrowDownFromLine")
ArrowDownLeft = _make("arrow-down-left")
__all__.append("ArrowDownLeft")
ArrowDownLeftFromCircle = _make("arrow-down-left-from-circle")
__all__.append("ArrowDownLeftFromCircle")
ArrowDownLeftFromSquare = _make("arrow-down-left-from-square")
__all__.append("ArrowDownLeftFromSquare")
ArrowDownLeftSquare = _make("arrow-down-left-square")
__all__.append("ArrowDownLeftSquare")
ArrowDownNarrowWide = _make("arrow-down-narrow-wide")
__all__.append("ArrowDownNarrowWide")
ArrowDownOnSquare = _make("arrow-down-on-square")
__all__.append("ArrowDownOnSquare")
ArrowDownOnSquareStack = _make("arrow-down-on-square-stack")
__all__.append("ArrowDownOnSquareStack")
ArrowDownRight = _make("arrow-down-right")
__all__.append("ArrowDownRight")
ArrowDownRightFromCircle = _make("arrow-down-right-from-circle")
__all__.append("ArrowDownRightFromCircle")
ArrowDownRightFromSquare = _make("arrow-down-right-from-square")
__all__.append("ArrowDownRightFromSquare")
ArrowDownRightSquare = _make("arrow-down-right-square")
__all__.append("ArrowDownRightSquare")
ArrowDownSquare = _make("arrow-down-square")
__all__.append("ArrowDownSquare")
ArrowDownToDot = _make("arrow-down-to-dot")
__all__.append("ArrowDownToDot")
ArrowDownToLine = _make("arrow-down-to-line")
__all__.append("ArrowDownToLine")
ArrowDownTray = _make("arrow-down-tray")
__all__.append("ArrowDownTray")
ArrowDownUp = _make("arrow-down-up")
__all__.append("ArrowDownUp")
ArrowDownWideNarrow = _make("arrow-down-wide-narrow")
__all__.append("ArrowDownWideNarrow")
ArrowDownZA = _make("arrow-down-z-a")
__all__.append("ArrowDownZA")
ArrowDownZa = _make("arrow-down-za")
__all__.append("ArrowDownZa")
ArrowLeft = _make("arrow-left")
__all__.append("ArrowLeft")
ArrowLeftCircle = _make("arrow-left-circle")
__all__.append("ArrowLeftCircle")
ArrowLeftEndOnRectangle = _make("arrow-left-end-on-rectangle")
__all__.append("ArrowLeftEndOnRectangle")
ArrowLeftFromLine = _make("arrow-left-from-line")
__all__.append("ArrowLeftFromLine")
ArrowLeftOnRectangle = _make("arrow-left-on-rectangle")
__all__.append("ArrowLeftOnRectangle")
ArrowLeftRight = _make("arrow-left-right")
__all__.append("ArrowLeftRight")
ArrowLeftSquare = _make("arrow-left-square")
__all__.append("ArrowLeftSquare")
ArrowLeftStartOnRectangle = _make("arrow-left-start-on-rectangle")
__all__.append("ArrowLeftStartOnRectangle")
ArrowLeftToLine = _make("arrow-left-to-line")
__all__.append("ArrowLeftToLine")
ArrowLongDown = _make("arrow-long-down")
__all__.append("ArrowLongDown")
ArrowLongLeft = _make("arrow-long-left")
__all__.append("ArrowLongLeft")
ArrowLongRight = _make("arrow-long-right")
__all__.append("ArrowLongRight")
ArrowLongUp = _make("arrow-long-up")
__all__.append("ArrowLongUp")
ArrowPath = _make("arrow-path")
__all__.append("ArrowPath")
ArrowPathRoundedSquare = _make("arrow-path-rounded-square")
__all__.append("ArrowPathRoundedSquare")
ArrowRight = _make("arrow-right")
__all__.append("ArrowRight")
ArrowRightCircle = _make("arrow-right-circle")
__all__.append("ArrowRightCircle")
ArrowRightEndOnRectangle = _make("arrow-right-end-on-rectangle")
__all__.append("ArrowRightEndOnRectangle")
ArrowRightFromLine = _make("arrow-right-from-line")
__all__.append("ArrowRightFromLine")
ArrowRightLeft = _make("arrow-right-left")
__all__.append("ArrowRightLeft")
ArrowRightOnRectangle = _make("arrow-right-on-rectangle")
__all__.append("ArrowRightOnRectangle")
ArrowRightSquare = _make("arrow-right-square")
__all__.append("ArrowRightSquare")
ArrowRightStartOnRectangle = _make("arrow-right-start-on-rectangle")
__all__.append("ArrowRightStartOnRectangle")
ArrowRightToLine = _make("arrow-right-to-line")
__all__.append("ArrowRightToLine")
ArrowSmallDown = _make("arrow-small-down")
__all__.append("ArrowSmallDown")
ArrowSmallLeft = _make("arrow-small-left")
__all__.append("ArrowSmallLeft")
ArrowSmallRight = _make("arrow-small-right")
__all__.append("ArrowSmallRight")
ArrowSmallUp = _make("arrow-small-up")
__all__.append("ArrowSmallUp")
ArrowTopRightOnSquare = _make("arrow-top-right-on-square")
__all__.append("ArrowTopRightOnSquare")
ArrowTrendingDown = _make("arrow-trending-down")
__all__.append("ArrowTrendingDown")
ArrowTrendingUp = _make("arrow-trending-up")
__all__.append("ArrowTrendingUp")
ArrowTurnDownLeft = _make("arrow-turn-down-left")
__all__.append("ArrowTurnDownLeft")
ArrowTurnDownRight = _make("arrow-turn-down-right")
__all__.append("ArrowTurnDownRight")
ArrowTurnLeftDown = _make("arrow-turn-left-down")
__all__.append("ArrowTurnLeftDown")
ArrowTurnLeftUp = _make("arrow-turn-left-up")
__all__.append("ArrowTurnLeftUp")
ArrowTurnRightDown = _make("arrow-turn-right-down")
__all__.append("ArrowTurnRightDown")
ArrowTurnRightUp = _make("arrow-turn-right-up")
__all__.append("ArrowTurnRightUp")
ArrowTurnUpLeft = _make("arrow-turn-up-left")
__all__.append("ArrowTurnUpLeft")
ArrowTurnUpRight = _make("arrow-turn-up-right")
__all__.append("ArrowTurnUpRight")
ArrowUp = _make("arrow-up")
__all__.append("ArrowUp")
ArrowUp01 = _make("arrow-up-0-1")
__all__.append("ArrowUp01")
ArrowUp01_2 = _make("arrow-up-01")
__all__.append("ArrowUp01_2")
ArrowUp10 = _make("arrow-up-1-0")
__all__.append("ArrowUp10")
ArrowUp10_2 = _make("arrow-up-10")
__all__.append("ArrowUp10_2")
ArrowUpAZ = _make("arrow-up-a-z")
__all__.append("ArrowUpAZ")
ArrowUpAz = _make("arrow-up-az")
__all__.append("ArrowUpAz")
ArrowUpCircle = _make("arrow-up-circle")
__all__.append("ArrowUpCircle")
ArrowUpDown = _make("arrow-up-down")
__all__.append("ArrowUpDown")
ArrowUpFromDot = _make("arrow-up-from-dot")
__all__.append("ArrowUpFromDot")
ArrowUpFromLine = _make("arrow-up-from-line")
__all__.append("ArrowUpFromLine")
ArrowUpLeft = _make("arrow-up-left")
__all__.append("ArrowUpLeft")
ArrowUpLeftFromCircle = _make("arrow-up-left-from-circle")
__all__.append("ArrowUpLeftFromCircle")
ArrowUpLeftFromSquare = _make("arrow-up-left-from-square")
__all__.append("ArrowUpLeftFromSquare")
ArrowUpLeftSquare = _make("arrow-up-left-square")
__all__.append("ArrowUpLeftSquare")
ArrowUpNarrowWide = _make("arrow-up-narrow-wide")
__all__.append("ArrowUpNarrowWide")
ArrowUpOnSquare = _make("arrow-up-on-square")
__all__.append("ArrowUpOnSquare")
ArrowUpOnSquareStack = _make("arrow-up-on-square-stack")
__all__.append("ArrowUpOnSquareStack")
ArrowUpRight = _make("arrow-up-right")
__all__.append("ArrowUpRight")
ArrowUpRightFromCircle = _make("arrow-up-right-from-circle")
__all__.append("ArrowUpRightFromCircle")
ArrowUpRightFromSquare = _make("arrow-up-right-from-square")
__all__.append("ArrowUpRightFromSquare")
ArrowUpRightSquare = _make("arrow-up-right-square")
__all__.append("ArrowUpRightSquare")
ArrowUpSquare = _make("arrow-up-square")
__all__.append("ArrowUpSquare")
ArrowUpToLine = _make("arrow-up-to-line")
__all__.append("ArrowUpToLine")
ArrowUpTray = _make("arrow-up-tray")
__all__.append("ArrowUpTray")
ArrowUpWideNarrow = _make("arrow-up-wide-narrow")
__all__.append("ArrowUpWideNarrow")
ArrowUpZA = _make("arrow-up-z-a")
__all__.append("ArrowUpZA")
ArrowUpZa = _make("arrow-up-za")
__all__.append("ArrowUpZa")
ArrowUturnDown = _make("arrow-uturn-down")
__all__.append("ArrowUturnDown")
ArrowUturnLeft = _make("arrow-uturn-left")
__all__.append("ArrowUturnLeft")
ArrowUturnRight = _make("arrow-uturn-right")
__all__.append("ArrowUturnRight")
ArrowUturnUp = _make("arrow-uturn-up")
__all__.append("ArrowUturnUp")
ArrowsFromAxisDashedHorizontal = _make("arrows-from-axis-dashed-horizontal")
__all__.append("ArrowsFromAxisDashedHorizontal")
ArrowsFromAxisDashedVertical = _make("arrows-from-axis-dashed-vertical")
__all__.append("ArrowsFromAxisDashedVertical")
ArrowsFromAxisHorizontal = _make("arrows-from-axis-horizontal")
__all__.append("ArrowsFromAxisHorizontal")
ArrowsFromAxisVertical = _make("arrows-from-axis-vertical")
__all__.append("ArrowsFromAxisVertical")
ArrowsPointingIn = _make("arrows-pointing-in")
__all__.append("ArrowsPointingIn")
ArrowsPointingOut = _make("arrows-pointing-out")
__all__.append("ArrowsPointingOut")
ArrowsRightLeft = _make("arrows-right-left")
__all__.append("ArrowsRightLeft")
ArrowsToAxisDashedHorizontal = _make("arrows-to-axis-dashed-horizontal")
__all__.append("ArrowsToAxisDashedHorizontal")
ArrowsToAxisDashedVertical = _make("arrows-to-axis-dashed-vertical")
__all__.append("ArrowsToAxisDashedVertical")
ArrowsToAxisHorizontal = _make("arrows-to-axis-horizontal")
__all__.append("ArrowsToAxisHorizontal")
ArrowsToAxisVertical = _make("arrows-to-axis-vertical")
__all__.append("ArrowsToAxisVertical")
ArrowsUpDown = _make("arrows-up-down")
__all__.append("ArrowsUpDown")
ArrowsUpFromLine = _make("arrows-up-from-line")
__all__.append("ArrowsUpFromLine")
Asterisk = _make("asterisk")
__all__.append("Asterisk")
AsteriskSquare = _make("asterisk-square")
__all__.append("AsteriskSquare")
Asterism = _make("asterism")
__all__.append("Asterism")
Astroid = _make("astroid")
__all__.append("Astroid")
AtSign = _make("at-sign")
__all__.append("AtSign")
AtSymbol = _make("at-symbol")
__all__.append("AtSymbol")
Atom = _make("atom")
__all__.append("Atom")
AudioLines = _make("audio-lines")
__all__.append("AudioLines")
AudioLinesOff = _make("audio-lines-off")
__all__.append("AudioLinesOff")
AudioLinesX = _make("audio-lines-x")
__all__.append("AudioLinesX")
AudioWaveform = _make("audio-waveform")
__all__.append("AudioWaveform")
Avocado = _make("avocado")
__all__.append("Avocado")
Award = _make("award")
__all__.append("Award")
Axe = _make("axe")
__all__.append("Axe")
Axis3D = _make("axis-3-d")
__all__.append("Axis3D")
Axis3d = _make("axis-3d")
__all__.append("Axis3d")
AzerbaijaniManat = _make("azerbaijani-manat")
__all__.append("AzerbaijaniManat")
Baby = _make("baby")
__all__.append("Baby")
Backpack = _make("backpack")
__all__.append("Backpack")
Backspace = _make("backspace")
__all__.append("Backspace")
Backward = _make("backward")
__all__.append("Backward")
Bacon = _make("bacon")
__all__.append("Bacon")
Badge = _make("badge")
__all__.append("Badge")
BadgeAlert = _make("badge-alert")
__all__.append("BadgeAlert")
BadgeCent = _make("badge-cent")
__all__.append("BadgeCent")
BadgeCheck = _make("badge-check")
__all__.append("BadgeCheck")
BadgeDollarSign = _make("badge-dollar-sign")
__all__.append("BadgeDollarSign")
BadgeEuro = _make("badge-euro")
__all__.append("BadgeEuro")
BadgeExclamationPoint = _make("badge-exclamation-point")
__all__.append("BadgeExclamationPoint")
BadgeHelp = _make("badge-help")
__all__.append("BadgeHelp")
BadgeIndianRupee = _make("badge-indian-rupee")
__all__.append("BadgeIndianRupee")
BadgeInfo = _make("badge-info")
__all__.append("BadgeInfo")
BadgeJapaneseYen = _make("badge-japanese-yen")
__all__.append("BadgeJapaneseYen")
BadgeMinus = _make("badge-minus")
__all__.append("BadgeMinus")
BadgePercent = _make("badge-percent")
__all__.append("BadgePercent")
BadgePlus = _make("badge-plus")
__all__.append("BadgePlus")
BadgePoundSterling = _make("badge-pound-sterling")
__all__.append("BadgePoundSterling")
BadgeQuestionMark = _make("badge-question-mark")
__all__.append("BadgeQuestionMark")
BadgeRussianRuble = _make("badge-russian-ruble")
__all__.append("BadgeRussianRuble")
BadgeSwissFranc = _make("badge-swiss-franc")
__all__.append("BadgeSwissFranc")
BadgeTurkishLira = _make("badge-turkish-lira")
__all__.append("BadgeTurkishLira")
BadgeX = _make("badge-x")
__all__.append("BadgeX")
BaggageClaim = _make("baggage-claim")
__all__.append("BaggageClaim")
Balcony = _make("balcony")
__all__.append("Balcony")
BallWave = _make("ball-wave")
__all__.append("BallWave")
Balloon = _make("balloon")
__all__.append("Balloon")
Ban = _make("ban")
__all__.append("Ban")
Banana = _make("banana")
__all__.append("Banana")
Bandage = _make("bandage")
__all__.append("Bandage")
BangladeshiTaka = _make("bangladeshi-taka")
__all__.append("BangladeshiTaka")
Banknote = _make("banknote")
__all__.append("Banknote")
BanknoteArrowDown = _make("banknote-arrow-down")
__all__.append("BanknoteArrowDown")
BanknoteArrowUp = _make("banknote-arrow-up")
__all__.append("BanknoteArrowUp")
BanknoteCheck = _make("banknote-check")
__all__.append("BanknoteCheck")
BanknoteX = _make("banknote-x")
__all__.append("BanknoteX")
Banknotes = _make("banknotes")
__all__.append("Banknotes")
BarChart = _make("bar-chart")
__all__.append("BarChart")
BarChart2 = _make("bar-chart-2")
__all__.append("BarChart2")
BarChart3 = _make("bar-chart-3")
__all__.append("BarChart3")
BarChart4 = _make("bar-chart-4")
__all__.append("BarChart4")
BarChartBig = _make("bar-chart-big")
__all__.append("BarChartBig")
BarChartHorizontal = _make("bar-chart-horizontal")
__all__.append("BarChartHorizontal")
BarChartHorizontalBig = _make("bar-chart-horizontal-big")
__all__.append("BarChartHorizontalBig")
Barcode = _make("barcode")
__all__.append("Barcode")
Barrel = _make("barrel")
__all__.append("Barrel")
Bars2 = _make("bars-2")
__all__.append("Bars2")
Bars3 = _make("bars-3")
__all__.append("Bars3")
Bars3BottomLeft = _make("bars-3-bottom-left")
__all__.append("Bars3BottomLeft")
Bars3BottomRight = _make("bars-3-bottom-right")
__all__.append("Bars3BottomRight")
Bars3CenterLeft = _make("bars-3-center-left")
__all__.append("Bars3CenterLeft")
Bars4 = _make("bars-4")
__all__.append("Bars4")
BarsArrowDown = _make("bars-arrow-down")
__all__.append("BarsArrowDown")
BarsArrowUp = _make("bars-arrow-up")
__all__.append("BarsArrowUp")
Baseball = _make("baseball")
__all__.append("Baseball")
Baseline = _make("baseline")
__all__.append("Baseline")
Basketball = _make("basketball")
__all__.append("Basketball")
Bath = _make("bath")
__all__.append("Bath")
Battery = _make("battery")
__all__.append("Battery")
Battery0 = _make("battery-0")
__all__.append("Battery0")
Battery100 = _make("battery-100")
__all__.append("Battery100")
Battery50 = _make("battery-50")
__all__.append("Battery50")
BatteryCharging = _make("battery-charging")
__all__.append("BatteryCharging")
BatteryExclamationPoint = _make("battery-exclamation-point")
__all__.append("BatteryExclamationPoint")
BatteryFull = _make("battery-full")
__all__.append("BatteryFull")
BatteryLow = _make("battery-low")
__all__.append("BatteryLow")
BatteryMedium = _make("battery-medium")
__all__.append("BatteryMedium")
BatteryPlus = _make("battery-plus")
__all__.append("BatteryPlus")
BatteryWarning = _make("battery-warning")
__all__.append("BatteryWarning")
BeachBall = _make("beach-ball")
__all__.append("BeachBall")
Beaker = _make("beaker")
__all__.append("Beaker")
Bean = _make("bean")
__all__.append("Bean")
BeanOff = _make("bean-off")
__all__.append("BeanOff")
Bed = _make("bed")
__all__.append("Bed")
BedDouble = _make("bed-double")
__all__.append("BedDouble")
BedSingle = _make("bed-single")
__all__.append("BedSingle")
Beef = _make("beef")
__all__.append("Beef")
BeefOff = _make("beef-off")
__all__.append("BeefOff")
Beer = _make("beer")
__all__.append("Beer")
BeerOff = _make("beer-off")
__all__.append("BeerOff")
BelarusianRuble = _make("belarusian-ruble")
__all__.append("BelarusianRuble")
Bell = _make("bell")
__all__.append("Bell")
BellAlert = _make("bell-alert")
__all__.append("BellAlert")
BellCheck = _make("bell-check")
__all__.append("BellCheck")
BellDot = _make("bell-dot")
__all__.append("BellDot")
BellElectric = _make("bell-electric")
__all__.append("BellElectric")
BellMinus = _make("bell-minus")
__all__.append("BellMinus")
BellOff = _make("bell-off")
__all__.append("BellOff")
BellPlus = _make("bell-plus")
__all__.append("BellPlus")
BellRing = _make("bell-ring")
__all__.append("BellRing")
BellSlash = _make("bell-slash")
__all__.append("BellSlash")
BellSnooze = _make("bell-snooze")
__all__.append("BellSnooze")
BetweenHorizonalEnd = _make("between-horizonal-end")
__all__.append("BetweenHorizonalEnd")
BetweenHorizonalStart = _make("between-horizonal-start")
__all__.append("BetweenHorizonalStart")
BetweenHorizontalEnd = _make("between-horizontal-end")
__all__.append("BetweenHorizontalEnd")
BetweenHorizontalStart = _make("between-horizontal-start")
__all__.append("BetweenHorizontalStart")
BetweenVerticalEnd = _make("between-vertical-end")
__all__.append("BetweenVerticalEnd")
BetweenVerticalStart = _make("between-vertical-start")
__all__.append("BetweenVerticalStart")
BicepsFlexed = _make("biceps-flexed")
__all__.append("BicepsFlexed")
BigWave = _make("big-wave")
__all__.append("BigWave")
Bike = _make("bike")
__all__.append("Bike")
Binary = _make("binary")
__all__.append("Binary")
Binoculars = _make("binoculars")
__all__.append("Binoculars")
Biohazard = _make("biohazard")
__all__.append("Biohazard")
Bird = _make("bird")
__all__.append("Bird")
Birdhouse = _make("birdhouse")
__all__.append("Birdhouse")
Bitcoin = _make("bitcoin")
__all__.append("Bitcoin")
Blend = _make("blend")
__all__.append("Blend")
Blender = _make("blender")
__all__.append("Blender")
Blinds = _make("blinds")
__all__.append("Blinds")
Blocks = _make("blocks")
__all__.append("Blocks")
Bluetooth = _make("bluetooth")
__all__.append("Bluetooth")
BluetoothConnected = _make("bluetooth-connected")
__all__.append("BluetoothConnected")
BluetoothOff = _make("bluetooth-off")
__all__.append("BluetoothOff")
BluetoothSearching = _make("bluetooth-searching")
__all__.append("BluetoothSearching")
Bold = _make("bold")
__all__.append("Bold")
Bolt = _make("bolt")
__all__.append("Bolt")
BoltSlash = _make("bolt-slash")
__all__.append("BoltSlash")
Bomb = _make("bomb")
__all__.append("Bomb")
Bone = _make("bone")
__all__.append("Bone")
BoneFracture = _make("bone-fracture")
__all__.append("BoneFracture")
Book = _make("book")
__all__.append("Book")
BookA = _make("book-a")
__all__.append("BookA")
BookAlert = _make("book-alert")
__all__.append("BookAlert")
BookAudio = _make("book-audio")
__all__.append("BookAudio")
BookBookmark = _make("book-bookmark")
__all__.append("BookBookmark")
BookCheck = _make("book-check")
__all__.append("BookCheck")
BookCopy = _make("book-copy")
__all__.append("BookCopy")
BookDashed = _make("book-dashed")
__all__.append("BookDashed")
BookDown = _make("book-down")
__all__.append("BookDown")
BookExclamationPoint = _make("book-exclamation-point")
__all__.append("BookExclamationPoint")
BookHeadphones = _make("book-headphones")
__all__.append("BookHeadphones")
BookHeart = _make("book-heart")
__all__.append("BookHeart")
BookImage = _make("book-image")
__all__.append("BookImage")
BookKey = _make("book-key")
__all__.append("BookKey")
BookLock = _make("book-lock")
__all__.append("BookLock")
BookMarked = _make("book-marked")
__all__.append("BookMarked")
BookMinus = _make("book-minus")
__all__.append("BookMinus")
BookOpen = _make("book-open")
__all__.append("BookOpen")
BookOpenCheck = _make("book-open-check")
__all__.append("BookOpenCheck")
BookOpenText = _make("book-open-text")
__all__.append("BookOpenText")
BookPlus = _make("book-plus")
__all__.append("BookPlus")
BookSearch = _make("book-search")
__all__.append("BookSearch")
BookTemplate = _make("book-template")
__all__.append("BookTemplate")
BookText = _make("book-text")
__all__.append("BookText")
BookType = _make("book-type")
__all__.append("BookType")
BookUp = _make("book-up")
__all__.append("BookUp")
BookUp2 = _make("book-up-2")
__all__.append("BookUp2")
BookUser = _make("book-user")
__all__.append("BookUser")
BookX = _make("book-x")
__all__.append("BookX")
Bookmark = _make("bookmark")
__all__.append("Bookmark")
BookmarkCheck = _make("bookmark-check")
__all__.append("BookmarkCheck")
BookmarkMinus = _make("bookmark-minus")
__all__.append("BookmarkMinus")
BookmarkOff = _make("bookmark-off")
__all__.append("BookmarkOff")
BookmarkPlus = _make("bookmark-plus")
__all__.append("BookmarkPlus")
BookmarkSlash = _make("bookmark-slash")
__all__.append("BookmarkSlash")
BookmarkSquare = _make("bookmark-square")
__all__.append("BookmarkSquare")
BookmarkX = _make("bookmark-x")
__all__.append("BookmarkX")
BoomBox = _make("boom-box")
__all__.append("BoomBox")
Bot = _make("bot")
__all__.append("Bot")
BotCheck = _make("bot-check")
__all__.append("BotCheck")
BotMessageSquare = _make("bot-message-square")
__all__.append("BotMessageSquare")
BotMinus = _make("bot-minus")
__all__.append("BotMinus")
BotOff = _make("bot-off")
__all__.append("BotOff")
BotPlus = _make("bot-plus")
__all__.append("BotPlus")
BotX = _make("bot-x")
__all__.append("BotX")
BottleWine = _make("bottle-wine")
__all__.append("BottleWine")
BowArrow = _make("bow-arrow")
__all__.append("BowArrow")
BowlChopsticks = _make("bowl-chopsticks")
__all__.append("BowlChopsticks")
Bowling = _make("bowling")
__all__.append("Bowling")
Box = _make("box")
__all__.append("Box")
BoxDashed = _make("box-dashed")
__all__.append("BoxDashed")
BoxSelect = _make("box-select")
__all__.append("BoxSelect")
Boxes = _make("boxes")
__all__.append("Boxes")
BoxesLinked = _make("boxes-linked")
__all__.append("BoxesLinked")
BoxingGlove = _make("boxing-glove")
__all__.append("BoxingGlove")
Braces = _make("braces")
__all__.append("Braces")
BracesSigma = _make("braces-sigma")
__all__.append("BracesSigma")
Brackets = _make("brackets")
__all__.append("Brackets")
Brain = _make("brain")
__all__.append("Brain")
BrainCircuit = _make("brain-circuit")
__all__.append("BrainCircuit")
BrainCog = _make("brain-cog")
__all__.append("BrainCog")
BrainOff = _make("brain-off")
__all__.append("BrainOff")
BrickWall = _make("brick-wall")
__all__.append("BrickWall")
BrickWallFire = _make("brick-wall-fire")
__all__.append("BrickWallFire")
BrickWallShield = _make("brick-wall-shield")
__all__.append("BrickWallShield")
Bridge = _make("bridge")
__all__.append("Bridge")
Briefcase = _make("briefcase")
__all__.append("Briefcase")
BriefcaseBusiness = _make("briefcase-business")
__all__.append("BriefcaseBusiness")
BriefcaseConveyorBelt = _make("briefcase-conveyor-belt")
__all__.append("BriefcaseConveyorBelt")
BriefcaseMedical = _make("briefcase-medical")
__all__.append("BriefcaseMedical")
BriefcasePlus = _make("briefcase-plus")
__all__.append("BriefcasePlus")
BringToFront = _make("bring-to-front")
__all__.append("BringToFront")
Broccoli = _make("broccoli")
__all__.append("Broccoli")
Broom = _make("broom")
__all__.append("Broom")
BroomSparkles = _make("broom-sparkles")
__all__.append("BroomSparkles")
Brush = _make("brush")
__all__.append("Brush")
BrushCleaning = _make("brush-cleaning")
__all__.append("BrushCleaning")
Bubbles = _make("bubbles")
__all__.append("Bubbles")
Bug = _make("bug")
__all__.append("Bug")
BugAnt = _make("bug-ant")
__all__.append("BugAnt")
BugOff = _make("bug-off")
__all__.append("BugOff")
BugPlay = _make("bug-play")
__all__.append("BugPlay")
BugStop = _make("bug-stop")
__all__.append("BugStop")
BugX = _make("bug-x")
__all__.append("BugX")
Building = _make("building")
__all__.append("Building")
Building2 = _make("building-2")
__all__.append("Building2")
BuildingComplex = _make("building-complex")
__all__.append("BuildingComplex")
BuildingComplexPlus = _make("building-complex-plus")
__all__.append("BuildingComplexPlus")
BuildingLibrary = _make("building-library")
__all__.append("BuildingLibrary")
BuildingOffice = _make("building-office")
__all__.append("BuildingOffice")
BuildingOffice2 = _make("building-office-2")
__all__.append("BuildingOffice2")
BuildingStorefront = _make("building-storefront")
__all__.append("BuildingStorefront")
Bus = _make("bus")
__all__.append("Bus")
BusFront = _make("bus-front")
__all__.append("BusFront")
Cable = _make("cable")
__all__.append("Cable")
CableCar = _make("cable-car")
__all__.append("CableCar")
Cake = _make("cake")
__all__.append("Cake")
CakeSlice = _make("cake-slice")
__all__.append("CakeSlice")
Calculator = _make("calculator")
__all__.append("Calculator")
Calendar = _make("calendar")
__all__.append("Calendar")
Calendar1 = _make("calendar-1")
__all__.append("Calendar1")
CalendarArrowDown = _make("calendar-arrow-down")
__all__.append("CalendarArrowDown")
CalendarArrowLeft = _make("calendar-arrow-left")
__all__.append("CalendarArrowLeft")
CalendarArrowRight = _make("calendar-arrow-right")
__all__.append("CalendarArrowRight")
CalendarArrowUp = _make("calendar-arrow-up")
__all__.append("CalendarArrowUp")
CalendarCheck = _make("calendar-check")
__all__.append("CalendarCheck")
CalendarCheck2 = _make("calendar-check-2")
__all__.append("CalendarCheck2")
CalendarChevronsLeft = _make("calendar-chevrons-left")
__all__.append("CalendarChevronsLeft")
CalendarChevronsRight = _make("calendar-chevrons-right")
__all__.append("CalendarChevronsRight")
CalendarClock = _make("calendar-clock")
__all__.append("CalendarClock")
CalendarCog = _make("calendar-cog")
__all__.append("CalendarCog")
CalendarDateRange = _make("calendar-date-range")
__all__.append("CalendarDateRange")
CalendarDays = _make("calendar-days")
__all__.append("CalendarDays")
CalendarFold = _make("calendar-fold")
__all__.append("CalendarFold")
CalendarHeart = _make("calendar-heart")
__all__.append("CalendarHeart")
CalendarMinus = _make("calendar-minus")
__all__.append("CalendarMinus")
CalendarMinus2 = _make("calendar-minus-2")
__all__.append("CalendarMinus2")
CalendarOff = _make("calendar-off")
__all__.append("CalendarOff")
CalendarPlus = _make("calendar-plus")
__all__.append("CalendarPlus")
CalendarPlus2 = _make("calendar-plus-2")
__all__.append("CalendarPlus2")
CalendarRange = _make("calendar-range")
__all__.append("CalendarRange")
CalendarRss = _make("calendar-rss")
__all__.append("CalendarRss")
CalendarSearch = _make("calendar-search")
__all__.append("CalendarSearch")
CalendarSync = _make("calendar-sync")
__all__.append("CalendarSync")
CalendarX = _make("calendar-x")
__all__.append("CalendarX")
CalendarX2 = _make("calendar-x-2")
__all__.append("CalendarX2")
Calendars = _make("calendars")
__all__.append("Calendars")
Camcorder = _make("camcorder")
__all__.append("Camcorder")
CamcorderOff = _make("camcorder-off")
__all__.append("CamcorderOff")
Camera = _make("camera")
__all__.append("Camera")
CameraOff = _make("camera-off")
__all__.append("CameraOff")
Can = _make("can")
__all__.append("Can")
CanSoda = _make("can-soda")
__all__.append("CanSoda")
CandlestickChart = _make("candlestick-chart")
__all__.append("CandlestickChart")
Candy = _make("candy")
__all__.append("Candy")
CandyCane = _make("candy-cane")
__all__.append("CandyCane")
CandyOff = _make("candy-off")
__all__.append("CandyOff")
Cannabis = _make("cannabis")
__all__.append("Cannabis")
CannabisOff = _make("cannabis-off")
__all__.append("CannabisOff")
Cap = _make("cap")
__all__.append("Cap")
Captions = _make("captions")
__all__.append("Captions")
CaptionsOff = _make("captions-off")
__all__.append("CaptionsOff")
Car = _make("car")
__all__.append("Car")
CarBattery = _make("car-battery")
__all__.append("CarBattery")
CarFront = _make("car-front")
__all__.append("CarFront")
CarTaxiFront = _make("car-taxi-front")
__all__.append("CarTaxiFront")
Caravan = _make("caravan")
__all__.append("Caravan")
CardSim = _make("card-sim")
__all__.append("CardSim")
CaretsFromAxisDashedHorizontal = _make("carets-from-axis-dashed-horizontal")
__all__.append("CaretsFromAxisDashedHorizontal")
CaretsFromAxisDashedVertical = _make("carets-from-axis-dashed-vertical")
__all__.append("CaretsFromAxisDashedVertical")
CaretsFromAxisHorizontal = _make("carets-from-axis-horizontal")
__all__.append("CaretsFromAxisHorizontal")
CaretsFromAxisVertical = _make("carets-from-axis-vertical")
__all__.append("CaretsFromAxisVertical")
CaretsToAxisDashedHorizontal = _make("carets-to-axis-dashed-horizontal")
__all__.append("CaretsToAxisDashedHorizontal")
CaretsToAxisDashedVertical = _make("carets-to-axis-dashed-vertical")
__all__.append("CaretsToAxisDashedVertical")
CaretsToAxisHorizontal = _make("carets-to-axis-horizontal")
__all__.append("CaretsToAxisHorizontal")
CaretsToAxisVertical = _make("carets-to-axis-vertical")
__all__.append("CaretsToAxisVertical")
Carrot = _make("carrot")
__all__.append("Carrot")
Carton = _make("carton")
__all__.append("Carton")
CartonOff = _make("carton-off")
__all__.append("CartonOff")
CaseLower = _make("case-lower")
__all__.append("CaseLower")
CaseSensitive = _make("case-sensitive")
__all__.append("CaseSensitive")
CaseUpper = _make("case-upper")
__all__.append("CaseUpper")
CassetteTape = _make("cassette-tape")
__all__.append("CassetteTape")
Cast = _make("cast")
__all__.append("Cast")
Castle = _make("castle")
__all__.append("Castle")
Cat = _make("cat")
__all__.append("Cat")
Cctv = _make("cctv")
__all__.append("Cctv")
CctvOff = _make("cctv-off")
__all__.append("CctvOff")
Certificate = _make("certificate")
__all__.append("Certificate")
ChartArea = _make("chart-area")
__all__.append("ChartArea")
ChartBar = _make("chart-bar")
__all__.append("ChartBar")
ChartBarBig = _make("chart-bar-big")
__all__.append("ChartBarBig")
ChartBarDecreasing = _make("chart-bar-decreasing")
__all__.append("ChartBarDecreasing")
ChartBarIncreasing = _make("chart-bar-increasing")
__all__.append("ChartBarIncreasing")
ChartBarSquare = _make("chart-bar-square")
__all__.append("ChartBarSquare")
ChartBarStacked = _make("chart-bar-stacked")
__all__.append("ChartBarStacked")
ChartBellCurve = _make("chart-bell-curve")
__all__.append("ChartBellCurve")
ChartCandlestick = _make("chart-candlestick")
__all__.append("ChartCandlestick")
ChartColumn = _make("chart-column")
__all__.append("ChartColumn")
ChartColumnBig = _make("chart-column-big")
__all__.append("ChartColumnBig")
ChartColumnDecreasing = _make("chart-column-decreasing")
__all__.append("ChartColumnDecreasing")
ChartColumnIncreasing = _make("chart-column-increasing")
__all__.append("ChartColumnIncreasing")
ChartColumnStacked = _make("chart-column-stacked")
__all__.append("ChartColumnStacked")
ChartGantt = _make("chart-gantt")
__all__.append("ChartGantt")
ChartLine = _make("chart-line")
__all__.append("ChartLine")
ChartNetwork = _make("chart-network")
__all__.append("ChartNetwork")
ChartNoAxesColumn = _make("chart-no-axes-column")
__all__.append("ChartNoAxesColumn")
ChartNoAxesColumnDecreasing = _make("chart-no-axes-column-decreasing")
__all__.append("ChartNoAxesColumnDecreasing")
ChartNoAxesColumnIncreasing = _make("chart-no-axes-column-increasing")
__all__.append("ChartNoAxesColumnIncreasing")
ChartNoAxesCombined = _make("chart-no-axes-combined")
__all__.append("ChartNoAxesCombined")
ChartNoAxesGantt = _make("chart-no-axes-gantt")
__all__.append("ChartNoAxesGantt")
ChartPie = _make("chart-pie")
__all__.append("ChartPie")
ChartQuadrant = _make("chart-quadrant")
__all__.append("ChartQuadrant")
ChartRadar = _make("chart-radar")
__all__.append("ChartRadar")
ChartScatter = _make("chart-scatter")
__all__.append("ChartScatter")
ChartSpline = _make("chart-spline")
__all__.append("ChartSpline")
ChatBubbleBottomCenter = _make("chat-bubble-bottom-center")
__all__.append("ChatBubbleBottomCenter")
ChatBubbleBottomCenterText = _make("chat-bubble-bottom-center-text")
__all__.append("ChatBubbleBottomCenterText")
ChatBubbleLeft = _make("chat-bubble-left")
__all__.append("ChatBubbleLeft")
ChatBubbleLeftEllipsis = _make("chat-bubble-left-ellipsis")
__all__.append("ChatBubbleLeftEllipsis")
ChatBubbleLeftRight = _make("chat-bubble-left-right")
__all__.append("ChatBubbleLeftRight")
ChatBubbleOvalLeft = _make("chat-bubble-oval-left")
__all__.append("ChatBubbleOvalLeft")
ChatBubbleOvalLeftEllipsis = _make("chat-bubble-oval-left-ellipsis")
__all__.append("ChatBubbleOvalLeftEllipsis")
Check = _make("check")
__all__.append("Check")
CheckBadge = _make("check-badge")
__all__.append("CheckBadge")
CheckCheck = _make("check-check")
__all__.append("CheckCheck")
CheckCircle = _make("check-circle")
__all__.append("CheckCircle")
CheckCircle2 = _make("check-circle-2")
__all__.append("CheckCircle2")
CheckLine = _make("check-line")
__all__.append("CheckLine")
CheckSquare = _make("check-square")
__all__.append("CheckSquare")
CheckSquare2 = _make("check-square-2")
__all__.append("CheckSquare2")
Cheese = _make("cheese")
__all__.append("Cheese")
ChefHat = _make("chef-hat")
__all__.append("ChefHat")
Cherry = _make("cherry")
__all__.append("Cherry")
ChessBishop = _make("chess-bishop")
__all__.append("ChessBishop")
ChessKing = _make("chess-king")
__all__.append("ChessKing")
ChessKnight = _make("chess-knight")
__all__.append("ChessKnight")
ChessPawn = _make("chess-pawn")
__all__.append("ChessPawn")
ChessQueen = _make("chess-queen")
__all__.append("ChessQueen")
ChessRook = _make("chess-rook")
__all__.append("ChessRook")
ChevronDoubleDown = _make("chevron-double-down")
__all__.append("ChevronDoubleDown")
ChevronDoubleLeft = _make("chevron-double-left")
__all__.append("ChevronDoubleLeft")
ChevronDoubleRight = _make("chevron-double-right")
__all__.append("ChevronDoubleRight")
ChevronDoubleUp = _make("chevron-double-up")
__all__.append("ChevronDoubleUp")
ChevronDown = _make("chevron-down")
__all__.append("ChevronDown")
ChevronDownCircle = _make("chevron-down-circle")
__all__.append("ChevronDownCircle")
ChevronDownSquare = _make("chevron-down-square")
__all__.append("ChevronDownSquare")
ChevronFirst = _make("chevron-first")
__all__.append("ChevronFirst")
ChevronLast = _make("chevron-last")
__all__.append("ChevronLast")
ChevronLeft = _make("chevron-left")
__all__.append("ChevronLeft")
ChevronLeftCircle = _make("chevron-left-circle")
__all__.append("ChevronLeftCircle")
ChevronLeftSquare = _make("chevron-left-square")
__all__.append("ChevronLeftSquare")
ChevronRight = _make("chevron-right")
__all__.append("ChevronRight")
ChevronRightCircle = _make("chevron-right-circle")
__all__.append("ChevronRightCircle")
ChevronRightSquare = _make("chevron-right-square")
__all__.append("ChevronRightSquare")
ChevronUp = _make("chevron-up")
__all__.append("ChevronUp")
ChevronUpCircle = _make("chevron-up-circle")
__all__.append("ChevronUpCircle")
ChevronUpDown = _make("chevron-up-down")
__all__.append("ChevronUpDown")
ChevronUpSquare = _make("chevron-up-square")
__all__.append("ChevronUpSquare")
ChevronsDown = _make("chevrons-down")
__all__.append("ChevronsDown")
ChevronsDownUp = _make("chevrons-down-up")
__all__.append("ChevronsDownUp")
ChevronsDownUpOffset = _make("chevrons-down-up-offset")
__all__.append("ChevronsDownUpOffset")
ChevronsFromAxisDashedHorizontal = _make("chevrons-from-axis-dashed-horizontal")
__all__.append("ChevronsFromAxisDashedHorizontal")
ChevronsFromAxisDashedVertical = _make("chevrons-from-axis-dashed-vertical")
__all__.append("ChevronsFromAxisDashedVertical")
ChevronsFromAxisHorizontal = _make("chevrons-from-axis-horizontal")
__all__.append("ChevronsFromAxisHorizontal")
ChevronsFromAxisVertical = _make("chevrons-from-axis-vertical")
__all__.append("ChevronsFromAxisVertical")
ChevronsLeft = _make("chevrons-left")
__all__.append("ChevronsLeft")
ChevronsLeftRight = _make("chevrons-left-right")
__all__.append("ChevronsLeftRight")
ChevronsLeftRightEllipsis = _make("chevrons-left-right-ellipsis")
__all__.append("ChevronsLeftRightEllipsis")
ChevronsRight = _make("chevrons-right")
__all__.append("ChevronsRight")
ChevronsRightLeft = _make("chevrons-right-left")
__all__.append("ChevronsRightLeft")
ChevronsRightLeftOffset = _make("chevrons-right-left-offset")
__all__.append("ChevronsRightLeftOffset")
ChevronsToAxisDashedHorizontal = _make("chevrons-to-axis-dashed-horizontal")
__all__.append("ChevronsToAxisDashedHorizontal")
ChevronsToAxisDashedVertical = _make("chevrons-to-axis-dashed-vertical")
__all__.append("ChevronsToAxisDashedVertical")
ChevronsToAxisHorizontal = _make("chevrons-to-axis-horizontal")
__all__.append("ChevronsToAxisHorizontal")
ChevronsToAxisVertical = _make("chevrons-to-axis-vertical")
__all__.append("ChevronsToAxisVertical")
ChevronsUp = _make("chevrons-up")
__all__.append("ChevronsUp")
ChevronsUpDown = _make("chevrons-up-down")
__all__.append("ChevronsUpDown")
ChocolateBar = _make("chocolate-bar")
__all__.append("ChocolateBar")
Church = _make("church")
__all__.append("Church")
Cigarette = _make("cigarette")
__all__.append("Cigarette")
CigaretteOff = _make("cigarette-off")
__all__.append("CigaretteOff")
Cinema = _make("cinema")
__all__.append("Cinema")
Circle = _make("circle")
__all__.append("Circle")
CircleAlert = _make("circle-alert")
__all__.append("CircleAlert")
CircleArrowDown = _make("circle-arrow-down")
__all__.append("CircleArrowDown")
CircleArrowDownLeftExit = _make("circle-arrow-down-left-exit")
__all__.append("CircleArrowDownLeftExit")
CircleArrowDownRightExit = _make("circle-arrow-down-right-exit")
__all__.append("CircleArrowDownRightExit")
CircleArrowLeft = _make("circle-arrow-left")
__all__.append("CircleArrowLeft")
CircleArrowOutDownLeft = _make("circle-arrow-out-down-left")
__all__.append("CircleArrowOutDownLeft")
CircleArrowOutDownRight = _make("circle-arrow-out-down-right")
__all__.append("CircleArrowOutDownRight")
CircleArrowOutUpLeft = _make("circle-arrow-out-up-left")
__all__.append("CircleArrowOutUpLeft")
CircleArrowOutUpRight = _make("circle-arrow-out-up-right")
__all__.append("CircleArrowOutUpRight")
CircleArrowRight = _make("circle-arrow-right")
__all__.append("CircleArrowRight")
CircleArrowUp = _make("circle-arrow-up")
__all__.append("CircleArrowUp")
CircleArrowUpLeftExit = _make("circle-arrow-up-left-exit")
__all__.append("CircleArrowUpLeftExit")
CircleArrowUpRightExit = _make("circle-arrow-up-right-exit")
__all__.append("CircleArrowUpRightExit")
CircleBounce = _make("circle-bounce")
__all__.append("CircleBounce")
CircleCheck = _make("circle-check")
__all__.append("CircleCheck")
CircleCheckBig = _make("circle-check-big")
__all__.append("CircleCheckBig")
CircleChevronDown = _make("circle-chevron-down")
__all__.append("CircleChevronDown")
CircleChevronLeft = _make("circle-chevron-left")
__all__.append("CircleChevronLeft")
CircleChevronRight = _make("circle-chevron-right")
__all__.append("CircleChevronRight")
CircleChevronUp = _make("circle-chevron-up")
__all__.append("CircleChevronUp")
CircleChevronsDown = _make("circle-chevrons-down")
__all__.append("CircleChevronsDown")
CircleChevronsLeft = _make("circle-chevrons-left")
__all__.append("CircleChevronsLeft")
CircleChevronsRight = _make("circle-chevrons-right")
__all__.append("CircleChevronsRight")
CircleChevronsUp = _make("circle-chevrons-up")
__all__.append("CircleChevronsUp")
CircleDashed = _make("circle-dashed")
__all__.append("CircleDashed")
CircleDashedCheck = _make("circle-dashed-check")
__all__.append("CircleDashedCheck")
CircleDivide = _make("circle-divide")
__all__.append("CircleDivide")
CircleDollarSign = _make("circle-dollar-sign")
__all__.append("CircleDollarSign")
CircleDot = _make("circle-dot")
__all__.append("CircleDot")
CircleDotDashed = _make("circle-dot-dashed")
__all__.append("CircleDotDashed")
CircleEllipsis = _make("circle-ellipsis")
__all__.append("CircleEllipsis")
CircleEqual = _make("circle-equal")
__all__.append("CircleEqual")
CircleEuro = _make("circle-euro")
__all__.append("CircleEuro")
CircleExclamationPoint = _make("circle-exclamation-point")
__all__.append("CircleExclamationPoint")
CircleFadingArrowUp = _make("circle-fading-arrow-up")
__all__.append("CircleFadingArrowUp")
CircleFadingCheck = _make("circle-fading-check")
__all__.append("CircleFadingCheck")
CircleFadingPlay = _make("circle-fading-play")
__all__.append("CircleFadingPlay")
CircleFadingPlus = _make("circle-fading-plus")
__all__.append("CircleFadingPlus")
CircleGauge = _make("circle-gauge")
__all__.append("CircleGauge")
CircleHelp = _make("circle-help")
__all__.append("CircleHelp")
CircleLetterA = _make("circle-letter-a")
__all__.append("CircleLetterA")
CircleLetterB = _make("circle-letter-b")
__all__.append("CircleLetterB")
CircleLetterC = _make("circle-letter-c")
__all__.append("CircleLetterC")
CircleLetterD = _make("circle-letter-d")
__all__.append("CircleLetterD")
CircleLetterE = _make("circle-letter-e")
__all__.append("CircleLetterE")
CircleLetterF = _make("circle-letter-f")
__all__.append("CircleLetterF")
CircleLetterG = _make("circle-letter-g")
__all__.append("CircleLetterG")
CircleLetterH = _make("circle-letter-h")
__all__.append("CircleLetterH")
CircleLetterI = _make("circle-letter-i")
__all__.append("CircleLetterI")
CircleLetterJ = _make("circle-letter-j")
__all__.append("CircleLetterJ")
CircleLetterK = _make("circle-letter-k")
__all__.append("CircleLetterK")
CircleLetterL = _make("circle-letter-l")
__all__.append("CircleLetterL")
CircleLetterM = _make("circle-letter-m")
__all__.append("CircleLetterM")
CircleLetterN = _make("circle-letter-n")
__all__.append("CircleLetterN")
CircleLetterO = _make("circle-letter-o")
__all__.append("CircleLetterO")
CircleLetterP = _make("circle-letter-p")
__all__.append("CircleLetterP")
CircleLetterPOff = _make("circle-letter-p-off")
__all__.append("CircleLetterPOff")
CircleLetterQ = _make("circle-letter-q")
__all__.append("CircleLetterQ")
CircleLetterR = _make("circle-letter-r")
__all__.append("CircleLetterR")
CircleLetterS = _make("circle-letter-s")
__all__.append("CircleLetterS")
CircleLetterT = _make("circle-letter-t")
__all__.append("CircleLetterT")
CircleLetterU = _make("circle-letter-u")
__all__.append("CircleLetterU")
CircleLetterV = _make("circle-letter-v")
__all__.append("CircleLetterV")
CircleLetterW = _make("circle-letter-w")
__all__.append("CircleLetterW")
CircleLetterX = _make("circle-letter-x")
__all__.append("CircleLetterX")
CircleLetterY = _make("circle-letter-y")
__all__.append("CircleLetterY")
CircleLetterZ = _make("circle-letter-z")
__all__.append("CircleLetterZ")
CircleList = _make("circle-list")
__all__.append("CircleList")
CircleMinus = _make("circle-minus")
__all__.append("CircleMinus")
CircleOff = _make("circle-off")
__all__.append("CircleOff")
CircleParking = _make("circle-parking")
__all__.append("CircleParking")
CircleParkingOff = _make("circle-parking-off")
__all__.append("CircleParkingOff")
CirclePause = _make("circle-pause")
__all__.append("CirclePause")
CirclePercent = _make("circle-percent")
__all__.append("CirclePercent")
CirclePersonArmsSpread = _make("circle-person-arms-spread")
__all__.append("CirclePersonArmsSpread")
CirclePile = _make("circle-pile")
__all__.append("CirclePile")
CirclePlay = _make("circle-play")
__all__.append("CirclePlay")
CirclePlus = _make("circle-plus")
__all__.append("CirclePlus")
CirclePoundSterling = _make("circle-pound-sterling")
__all__.append("CirclePoundSterling")
CirclePower = _make("circle-power")
__all__.append("CirclePower")
CircleQuestionMark = _make("circle-question-mark")
__all__.append("CircleQuestionMark")
CircleSlash = _make("circle-slash")
__all__.append("CircleSlash")
CircleSlash2 = _make("circle-slash-2")
__all__.append("CircleSlash2")
CircleSlashed = _make("circle-slashed")
__all__.append("CircleSlashed")
CircleSmall = _make("circle-small")
__all__.append("CircleSmall")
CircleSpeedLines = _make("circle-speed-lines")
__all__.append("CircleSpeedLines")
CircleStack = _make("circle-stack")
__all__.append("CircleStack")
CircleStar = _make("circle-star")
__all__.append("CircleStar")
CircleStop = _make("circle-stop")
__all__.append("CircleStop")
CircleUser = _make("circle-user")
__all__.append("CircleUser")
CircleUserRound = _make("circle-user-round")
__all__.append("CircleUserRound")
CircleX = _make("circle-x")
__all__.append("CircleX")
CircuitBoard = _make("circuit-board")
__all__.append("CircuitBoard")
Citrus = _make("citrus")
__all__.append("Citrus")
Clapperboard = _make("clapperboard")
__all__.append("Clapperboard")
ClefAlto = _make("clef-alto")
__all__.append("ClefAlto")
ClefBass = _make("clef-bass")
__all__.append("ClefBass")
ClefTreble = _make("clef-treble")
__all__.append("ClefTreble")
Clipboard = _make("clipboard")
__all__.append("Clipboard")
ClipboardCheck = _make("clipboard-check")
__all__.append("ClipboardCheck")
ClipboardClock = _make("clipboard-clock")
__all__.append("ClipboardClock")
ClipboardCopy = _make("clipboard-copy")
__all__.append("ClipboardCopy")
ClipboardDocument = _make("clipboard-document")
__all__.append("ClipboardDocument")
ClipboardDocumentCheck = _make("clipboard-document-check")
__all__.append("ClipboardDocumentCheck")
ClipboardDocumentList = _make("clipboard-document-list")
__all__.append("ClipboardDocumentList")
ClipboardEdit = _make("clipboard-edit")
__all__.append("ClipboardEdit")
ClipboardList = _make("clipboard-list")
__all__.append("ClipboardList")
ClipboardMinus = _make("clipboard-minus")
__all__.append("ClipboardMinus")
ClipboardPaste = _make("clipboard-paste")
__all__.append("ClipboardPaste")
ClipboardPen = _make("clipboard-pen")
__all__.append("ClipboardPen")
ClipboardPenLine = _make("clipboard-pen-line")
__all__.append("ClipboardPenLine")
ClipboardPlus = _make("clipboard-plus")
__all__.append("ClipboardPlus")
ClipboardSignature = _make("clipboard-signature")
__all__.append("ClipboardSignature")
ClipboardType = _make("clipboard-type")
__all__.append("ClipboardType")
ClipboardX = _make("clipboard-x")
__all__.append("ClipboardX")
Clock = _make("clock")
__all__.append("Clock")
Clock1 = _make("clock-1")
__all__.append("Clock1")
Clock10 = _make("clock-10")
__all__.append("Clock10")
Clock11 = _make("clock-11")
__all__.append("Clock11")
Clock12 = _make("clock-12")
__all__.append("Clock12")
Clock2 = _make("clock-2")
__all__.append("Clock2")
Clock3 = _make("clock-3")
__all__.append("Clock3")
Clock4 = _make("clock-4")
__all__.append("Clock4")
Clock5 = _make("clock-5")
__all__.append("Clock5")
Clock6 = _make("clock-6")
__all__.append("Clock6")
Clock7 = _make("clock-7")
__all__.append("Clock7")
Clock8 = _make("clock-8")
__all__.append("Clock8")
Clock9 = _make("clock-9")
__all__.append("Clock9")
ClockAlert = _make("clock-alert")
__all__.append("ClockAlert")
ClockArrowDown = _make("clock-arrow-down")
__all__.append("ClockArrowDown")
ClockArrowLeft = _make("clock-arrow-left")
__all__.append("ClockArrowLeft")
ClockArrowRight = _make("clock-arrow-right")
__all__.append("ClockArrowRight")
ClockArrowUp = _make("clock-arrow-up")
__all__.append("ClockArrowUp")
ClockCheck = _make("clock-check")
__all__.append("ClockCheck")
ClockExclamationPoint = _make("clock-exclamation-point")
__all__.append("ClockExclamationPoint")
ClockFading = _make("clock-fading")
__all__.append("ClockFading")
ClockPlus = _make("clock-plus")
__all__.append("ClockPlus")
ClosedCaption = _make("closed-caption")
__all__.append("ClosedCaption")
Cloud = _make("cloud")
__all__.append("Cloud")
CloudAlert = _make("cloud-alert")
__all__.append("CloudAlert")
CloudArrowDown = _make("cloud-arrow-down")
__all__.append("CloudArrowDown")
CloudArrowUp = _make("cloud-arrow-up")
__all__.append("CloudArrowUp")
CloudBackup = _make("cloud-backup")
__all__.append("CloudBackup")
CloudCheck = _make("cloud-check")
__all__.append("CloudCheck")
CloudCog = _make("cloud-cog")
__all__.append("CloudCog")
CloudDownload = _make("cloud-download")
__all__.append("CloudDownload")
CloudDrizzle = _make("cloud-drizzle")
__all__.append("CloudDrizzle")
CloudExclamationPoint = _make("cloud-exclamation-point")
__all__.append("CloudExclamationPoint")
CloudFog = _make("cloud-fog")
__all__.append("CloudFog")
CloudHail = _make("cloud-hail")
__all__.append("CloudHail")
CloudLightning = _make("cloud-lightning")
__all__.append("CloudLightning")
CloudMoon = _make("cloud-moon")
__all__.append("CloudMoon")
CloudMoonRain = _make("cloud-moon-rain")
__all__.append("CloudMoonRain")
CloudOff = _make("cloud-off")
__all__.append("CloudOff")
CloudRain = _make("cloud-rain")
__all__.append("CloudRain")
CloudRainWind = _make("cloud-rain-wind")
__all__.append("CloudRainWind")
CloudSnow = _make("cloud-snow")
__all__.append("CloudSnow")
CloudSun = _make("cloud-sun")
__all__.append("CloudSun")
CloudSunRain = _make("cloud-sun-rain")
__all__.append("CloudSunRain")
CloudSync = _make("cloud-sync")
__all__.append("CloudSync")
CloudUpload = _make("cloud-upload")
__all__.append("CloudUpload")
Cloudy = _make("cloudy")
__all__.append("Cloudy")
Clover = _make("clover")
__all__.append("Clover")
Club = _make("club")
__all__.append("Club")
Code = _make("code")
__all__.append("Code")
Code2 = _make("code-2")
__all__.append("Code2")
CodeBracket = _make("code-bracket")
__all__.append("CodeBracket")
CodeBracketSquare = _make("code-bracket-square")
__all__.append("CodeBracketSquare")
CodeSquare = _make("code-square")
__all__.append("CodeSquare")
CodeXml = _make("code-xml")
__all__.append("CodeXml")
Coffee = _make("coffee")
__all__.append("Coffee")
Cog = _make("cog")
__all__.append("Cog")
Cog6Tooth = _make("cog-6-tooth")
__all__.append("Cog6Tooth")
Cog8Tooth = _make("cog-8-tooth")
__all__.append("Cog8Tooth")
Coins = _make("coins")
__all__.append("Coins")
Columns = _make("columns")
__all__.append("Columns")
Columns2 = _make("columns-2")
__all__.append("Columns2")
Columns2PlusLeft = _make("columns-2-plus-left")
__all__.append("Columns2PlusLeft")
Columns2PlusRight = _make("columns-2-plus-right")
__all__.append("Columns2PlusRight")
Columns3 = _make("columns-3")
__all__.append("Columns3")
Columns3Cog = _make("columns-3-cog")
__all__.append("Columns3Cog")
Columns4 = _make("columns-4")
__all__.append("Columns4")
ColumnsSettings = _make("columns-settings")
__all__.append("ColumnsSettings")
Combine = _make("combine")
__all__.append("Combine")
Command = _make("command")
__all__.append("Command")
CommandLine = _make("command-line")
__all__.append("CommandLine")
Compass = _make("compass")
__all__.append("Compass")
Component = _make("component")
__all__.append("Component")
Computer = _make("computer")
__all__.append("Computer")
ComputerDesktop = _make("computer-desktop")
__all__.append("ComputerDesktop")
ConciergeBell = _make("concierge-bell")
__all__.append("ConciergeBell")
Cone = _make("cone")
__all__.append("Cone")
Construction = _make("construction")
__all__.append("Construction")
Contact = _make("contact")
__all__.append("Contact")
Contact2 = _make("contact-2")
__all__.append("Contact2")
ContactRound = _make("contact-round")
__all__.append("ContactRound")
Container = _make("container")
__all__.append("Container")
Contrast = _make("contrast")
__all__.append("Contrast")
Cookie = _make("cookie")
__all__.append("Cookie")
CookingPot = _make("cooking-pot")
__all__.append("CookingPot")
Copy = _make("copy")
__all__.append("Copy")
CopyCheck = _make("copy-check")
__all__.append("CopyCheck")
CopyMinus = _make("copy-minus")
__all__.append("CopyMinus")
CopyPlus = _make("copy-plus")
__all__.append("CopyPlus")
CopySlash = _make("copy-slash")
__all__.append("CopySlash")
CopyX = _make("copy-x")
__all__.append("CopyX")
Copyleft = _make("copyleft")
__all__.append("Copyleft")
Copyright = _make("copyright")
__all__.append("Copyright")
CornerDownLeft = _make("corner-down-left")
__all__.append("CornerDownLeft")
CornerDownRight = _make("corner-down-right")
__all__.append("CornerDownRight")
CornerLeftDown = _make("corner-left-down")
__all__.append("CornerLeftDown")
CornerLeftUp = _make("corner-left-up")
__all__.append("CornerLeftUp")
CornerRightDown = _make("corner-right-down")
__all__.append("CornerRightDown")
CornerRightUp = _make("corner-right-up")
__all__.append("CornerRightUp")
CornerUpLeft = _make("corner-up-left")
__all__.append("CornerUpLeft")
CornerUpRight = _make("corner-up-right")
__all__.append("CornerUpRight")
Cpu = _make("cpu")
__all__.append("Cpu")
CpuAi = _make("cpu-ai")
__all__.append("CpuAi")
CpuChip = _make("cpu-chip")
__all__.append("CpuChip")
CreativeCommons = _make("creative-commons")
__all__.append("CreativeCommons")
CreditCard = _make("credit-card")
__all__.append("CreditCard")
CreditCardCheck = _make("credit-card-check")
__all__.append("CreditCardCheck")
CreditCardMinus = _make("credit-card-minus")
__all__.append("CreditCardMinus")
CreditCardPlus = _make("credit-card-plus")
__all__.append("CreditCardPlus")
CreditCardReader = _make("credit-card-reader")
__all__.append("CreditCardReader")
CreditCardX = _make("credit-card-x")
__all__.append("CreditCardX")
Croissant = _make("croissant")
__all__.append("Croissant")
Crop = _make("crop")
__all__.append("Crop")
Cross = _make("cross")
__all__.append("Cross")
Crosshair = _make("crosshair")
__all__.append("Crosshair")
Crown = _make("crown")
__all__.append("Crown")
Cube = _make("cube")
__all__.append("Cube")
CubeTransparent = _make("cube-transparent")
__all__.append("CubeTransparent")
Cuboid = _make("cuboid")
__all__.append("Cuboid")
CupSoda = _make("cup-soda")
__all__.append("CupSoda")
Cupcake = _make("cupcake")
__all__.append("Cupcake")
CurlyBraces = _make("curly-braces")
__all__.append("CurlyBraces")
Currency = _make("currency")
__all__.append("Currency")
CurrencyBangladeshi = _make("currency-bangladeshi")
__all__.append("CurrencyBangladeshi")
CurrencyDollar = _make("currency-dollar")
__all__.append("CurrencyDollar")
CurrencyEuro = _make("currency-euro")
__all__.append("CurrencyEuro")
CurrencyPound = _make("currency-pound")
__all__.append("CurrencyPound")
CurrencyRupee = _make("currency-rupee")
__all__.append("CurrencyRupee")
CurrencyYen = _make("currency-yen")
__all__.append("CurrencyYen")
CursorArrowRays = _make("cursor-arrow-rays")
__all__.append("CursorArrowRays")
CursorArrowRipple = _make("cursor-arrow-ripple")
__all__.append("CursorArrowRipple")
Cylinder = _make("cylinder")
__all__.append("Cylinder")
Dam = _make("dam")
__all__.append("Dam")
Database = _make("database")
__all__.append("Database")
DatabaseArrowDown = _make("database-arrow-down")
__all__.append("DatabaseArrowDown")
DatabaseArrowUp = _make("database-arrow-up")
__all__.append("DatabaseArrowUp")
DatabaseBackup = _make("database-backup")
__all__.append("DatabaseBackup")
DatabaseCheck = _make("database-check")
__all__.append("DatabaseCheck")
DatabaseCog = _make("database-cog")
__all__.append("DatabaseCog")
DatabaseMinus = _make("database-minus")
__all__.append("DatabaseMinus")
DatabasePlus = _make("database-plus")
__all__.append("DatabasePlus")
DatabaseSearch = _make("database-search")
__all__.append("DatabaseSearch")
DatabaseX = _make("database-x")
__all__.append("DatabaseX")
DatabaseZap = _make("database-zap")
__all__.append("DatabaseZap")
DecimalsArrowLeft = _make("decimals-arrow-left")
__all__.append("DecimalsArrowLeft")
DecimalsArrowRight = _make("decimals-arrow-right")
__all__.append("DecimalsArrowRight")
Delete = _make("delete")
__all__.append("Delete")
Dessert = _make("dessert")
__all__.append("Dessert")
DevicePhoneMobile = _make("device-phone-mobile")
__all__.append("DevicePhoneMobile")
DeviceTablet = _make("device-tablet")
__all__.append("DeviceTablet")
DiagramFlowHorizontal = _make("diagram-flow-horizontal")
__all__.append("DiagramFlowHorizontal")
DiagramFlowVertical = _make("diagram-flow-vertical")
__all__.append("DiagramFlowVertical")
DiagramSankey = _make("diagram-sankey")
__all__.append("DiagramSankey")
Diameter = _make("diameter")
__all__.append("Diameter")
Diamond = _make("diamond")
__all__.append("Diamond")
DiamondMinus = _make("diamond-minus")
__all__.append("DiamondMinus")
DiamondPercent = _make("diamond-percent")
__all__.append("DiamondPercent")
DiamondPlus = _make("diamond-plus")
__all__.append("DiamondPlus")
Dice1 = _make("dice-1")
__all__.append("Dice1")
Dice2 = _make("dice-2")
__all__.append("Dice2")
Dice3 = _make("dice-3")
__all__.append("Dice3")
Dice4 = _make("dice-4")
__all__.append("Dice4")
Dice5 = _make("dice-5")
__all__.append("Dice5")
Dice6 = _make("dice-6")
__all__.append("Dice6")
Dices = _make("dices")
__all__.append("Dices")
Diff = _make("diff")
__all__.append("Diff")
Disc = _make("disc")
__all__.append("Disc")
Disc2 = _make("disc-2")
__all__.append("Disc2")
Disc3 = _make("disc-3")
__all__.append("Disc3")
DiscAlbum = _make("disc-album")
__all__.append("DiscAlbum")
DisplayPort = _make("display-port")
__all__.append("DisplayPort")
Divide = _make("divide")
__all__.append("Divide")
DivideCircle = _make("divide-circle")
__all__.append("DivideCircle")
DivideSquare = _make("divide-square")
__all__.append("DivideSquare")
Dna = _make("dna")
__all__.append("Dna")
DnaOff = _make("dna-off")
__all__.append("DnaOff")
Dock = _make("dock")
__all__.append("Dock")
Document = _make("document")
__all__.append("Document")
DocumentArrowDown = _make("document-arrow-down")
__all__.append("DocumentArrowDown")
DocumentArrowUp = _make("document-arrow-up")
__all__.append("DocumentArrowUp")
DocumentChartBar = _make("document-chart-bar")
__all__.append("DocumentChartBar")
DocumentCheck = _make("document-check")
__all__.append("DocumentCheck")
DocumentCurrencyBangladeshi = _make("document-currency-bangladeshi")
__all__.append("DocumentCurrencyBangladeshi")
DocumentCurrencyDollar = _make("document-currency-dollar")
__all__.append("DocumentCurrencyDollar")
DocumentCurrencyEuro = _make("document-currency-euro")
__all__.append("DocumentCurrencyEuro")
DocumentCurrencyPound = _make("document-currency-pound")
__all__.append("DocumentCurrencyPound")
DocumentCurrencyRupee = _make("document-currency-rupee")
__all__.append("DocumentCurrencyRupee")
DocumentCurrencyYen = _make("document-currency-yen")
__all__.append("DocumentCurrencyYen")
DocumentDuplicate = _make("document-duplicate")
__all__.append("DocumentDuplicate")
DocumentMagnifyingGlass = _make("document-magnifying-glass")
__all__.append("DocumentMagnifyingGlass")
DocumentMinus = _make("document-minus")
__all__.append("DocumentMinus")
DocumentPlus = _make("document-plus")
__all__.append("DocumentPlus")
DocumentText = _make("document-text")
__all__.append("DocumentText")
Dog = _make("dog")
__all__.append("Dog")
Doghouse = _make("doghouse")
__all__.append("Doghouse")
DollarSign = _make("dollar-sign")
__all__.append("DollarSign")
Dome = _make("dome")
__all__.append("Dome")
Donut = _make("donut")
__all__.append("Donut")
DoorClosed = _make("door-closed")
__all__.append("DoorClosed")
DoorClosedCog = _make("door-closed-cog")
__all__.append("DoorClosedCog")
DoorClosedLocked = _make("door-closed-locked")
__all__.append("DoorClosedLocked")
DoorClosedPackage = _make("door-closed-package")
__all__.append("DoorClosedPackage")
DoorOpen = _make("door-open")
__all__.append("DoorOpen")
DoorStairwell = _make("door-stairwell")
__all__.append("DoorStairwell")
Dot = _make("dot")
__all__.append("Dot")
DotSquare = _make("dot-square")
__all__.append("DotSquare")
Download = _make("download")
__all__.append("Download")
DownloadCloud = _make("download-cloud")
__all__.append("DownloadCloud")
DraftingCompass = _make("drafting-compass")
__all__.append("DraftingCompass")
Drama = _make("drama")
__all__.append("Drama")
Drill = _make("drill")
__all__.append("Drill")
Drone = _make("drone")
__all__.append("Drone")
Droplet = _make("droplet")
__all__.append("Droplet")
DropletOff = _make("droplet-off")
__all__.append("DropletOff")
Droplets = _make("droplets")
__all__.append("Droplets")
Drum = _make("drum")
__all__.append("Drum")
Drumstick = _make("drumstick")
__all__.append("Drumstick")
Dumbbell = _make("dumbbell")
__all__.append("Dumbbell")
Ear = _make("ear")
__all__.append("Ear")
EarOff = _make("ear-off")
__all__.append("EarOff")
Earbuds = _make("earbuds")
__all__.append("Earbuds")
EarbudsOff = _make("earbuds-off")
__all__.append("EarbudsOff")
Earth = _make("earth")
__all__.append("Earth")
EarthLock = _make("earth-lock")
__all__.append("EarthLock")
Eclipse = _make("eclipse")
__all__.append("Eclipse")
Edit = _make("edit")
__all__.append("Edit")
Edit2 = _make("edit-2")
__all__.append("Edit2")
Edit3 = _make("edit-3")
__all__.append("Edit3")
Egg = _make("egg")
__all__.append("Egg")
EggFried = _make("egg-fried")
__all__.append("EggFried")
EggOff = _make("egg-off")
__all__.append("EggOff")
EighthNote = _make("eighth-note")
__all__.append("EighthNote")
EighthNotes = _make("eighth-notes")
__all__.append("EighthNotes")
Eject = _make("eject")
__all__.append("Eject")
Elevator = _make("elevator")
__all__.append("Elevator")
Ellipse = _make("ellipse")
__all__.append("Ellipse")
Ellipsis = _make("ellipsis")
__all__.append("Ellipsis")
EllipsisHorizontal = _make("ellipsis-horizontal")
__all__.append("EllipsisHorizontal")
EllipsisHorizontalCircle = _make("ellipsis-horizontal-circle")
__all__.append("EllipsisHorizontalCircle")
EllipsisVertical = _make("ellipsis-vertical")
__all__.append("EllipsisVertical")
EmiratiDirham = _make("emirati-dirham")
__all__.append("EmiratiDirham")
Engine = _make("engine")
__all__.append("Engine")
Envelope = _make("envelope")
__all__.append("Envelope")
EnvelopeOpen = _make("envelope-open")
__all__.append("EnvelopeOpen")
Equal = _make("equal")
__all__.append("Equal")
EqualApproximately = _make("equal-approximately")
__all__.append("EqualApproximately")
EqualApproximatelyNot = _make("equal-approximately-not")
__all__.append("EqualApproximatelyNot")
EqualNot = _make("equal-not")
__all__.append("EqualNot")
EqualSquare = _make("equal-square")
__all__.append("EqualSquare")
Equals = _make("equals")
__all__.append("Equals")
Eraser = _make("eraser")
__all__.append("Eraser")
EthernetPort = _make("ethernet-port")
__all__.append("EthernetPort")
Euro = _make("euro")
__all__.append("Euro")
EvCharger = _make("ev-charger")
__all__.append("EvCharger")
ExclamationCircle = _make("exclamation-circle")
__all__.append("ExclamationCircle")
ExclamationMark = _make("exclamation-mark")
__all__.append("ExclamationMark")
ExclamationTriangle = _make("exclamation-triangle")
__all__.append("ExclamationTriangle")
Expand = _make("expand")
__all__.append("Expand")
ExternalLink = _make("external-link")
__all__.append("ExternalLink")
Eye = _make("eye")
__all__.append("Eye")
EyeClosed = _make("eye-closed")
__all__.append("EyeClosed")
EyeDashed = _make("eye-dashed")
__all__.append("EyeDashed")
EyeDropper = _make("eye-dropper")
__all__.append("EyeDropper")
EyeOff = _make("eye-off")
__all__.append("EyeOff")
EyeSlash = _make("eye-slash")
__all__.append("EyeSlash")
FaceAngry = _make("face-angry")
__all__.append("FaceAngry")
FaceExpressionless = _make("face-expressionless")
__all__.append("FaceExpressionless")
FaceFrown = _make("face-frown")
__all__.append("FaceFrown")
FaceGrinning = _make("face-grinning")
__all__.append("FaceGrinning")
FaceNeutral = _make("face-neutral")
__all__.append("FaceNeutral")
FaceSlightlyFrowning = _make("face-slightly-frowning")
__all__.append("FaceSlightlyFrowning")
FaceSlightlySmiling = _make("face-slightly-smiling")
__all__.append("FaceSlightlySmiling")
FaceSlightlySmilingPlus = _make("face-slightly-smiling-plus")
__all__.append("FaceSlightlySmilingPlus")
FaceSmile = _make("face-smile")
__all__.append("FaceSmile")
Factory = _make("factory")
__all__.append("Factory")
Fan = _make("fan")
__all__.append("Fan")
FastForward = _make("fast-forward")
__all__.append("FastForward")
Faucet = _make("faucet")
__all__.append("Faucet")
Feather = _make("feather")
__all__.append("Feather")
Fence = _make("fence")
__all__.append("Fence")
FerrisWheel = _make("ferris-wheel")
__all__.append("FerrisWheel")
File = _make("file")
__all__.append("File")
FileArchive = _make("file-archive")
__all__.append("FileArchive")
FileAudio = _make("file-audio")
__all__.append("FileAudio")
FileAudio2 = _make("file-audio-2")
__all__.append("FileAudio2")
FileAxis3D = _make("file-axis-3-d")
__all__.append("FileAxis3D")
FileAxis3d = _make("file-axis-3d")
__all__.append("FileAxis3d")
FileBadge = _make("file-badge")
__all__.append("FileBadge")
FileBadge2 = _make("file-badge-2")
__all__.append("FileBadge2")
FileBarChart = _make("file-bar-chart")
__all__.append("FileBarChart")
FileBarChart2 = _make("file-bar-chart-2")
__all__.append("FileBarChart2")
FileBox = _make("file-box")
__all__.append("FileBox")
FileBraces = _make("file-braces")
__all__.append("FileBraces")
FileBracesCorner = _make("file-braces-corner")
__all__.append("FileBracesCorner")
FileChartColumn = _make("file-chart-column")
__all__.append("FileChartColumn")
FileChartColumnIncreasing = _make("file-chart-column-increasing")
__all__.append("FileChartColumnIncreasing")
FileChartLine = _make("file-chart-line")
__all__.append("FileChartLine")
FileChartPie = _make("file-chart-pie")
__all__.append("FileChartPie")
FileCheck = _make("file-check")
__all__.append("FileCheck")
FileCheck2 = _make("file-check-2")
__all__.append("FileCheck2")
FileCheckCorner = _make("file-check-corner")
__all__.append("FileCheckCorner")
FileClock = _make("file-clock")
__all__.append("FileClock")
FileCode = _make("file-code")
__all__.append("FileCode")
FileCode2 = _make("file-code-2")
__all__.append("FileCode2")
FileCodeCorner = _make("file-code-corner")
__all__.append("FileCodeCorner")
FileCog = _make("file-cog")
__all__.append("FileCog")
FileCog2 = _make("file-cog-2")
__all__.append("FileCog2")
FileDatabase = _make("file-database")
__all__.append("FileDatabase")
FileDiff = _make("file-diff")
__all__.append("FileDiff")
FileDigit = _make("file-digit")
__all__.append("FileDigit")
FileDown = _make("file-down")
__all__.append("FileDown")
FileEdit = _make("file-edit")
__all__.append("FileEdit")
FileExclamationPoint = _make("file-exclamation-point")
__all__.append("FileExclamationPoint")
FileHeadphone = _make("file-headphone")
__all__.append("FileHeadphone")
FileHeart = _make("file-heart")
__all__.append("FileHeart")
FileImage = _make("file-image")
__all__.append("FileImage")
FileInput = _make("file-input")
__all__.append("FileInput")
FileJson = _make("file-json")
__all__.append("FileJson")
FileJson2 = _make("file-json-2")
__all__.append("FileJson2")
FileKey = _make("file-key")
__all__.append("FileKey")
FileKey2 = _make("file-key-2")
__all__.append("FileKey2")
FileLineChart = _make("file-line-chart")
__all__.append("FileLineChart")
FileLock = _make("file-lock")
__all__.append("FileLock")
FileLock2 = _make("file-lock-2")
__all__.append("FileLock2")
FileMinus = _make("file-minus")
__all__.append("FileMinus")
FileMinus2 = _make("file-minus-2")
__all__.append("FileMinus2")
FileMinusCorner = _make("file-minus-corner")
__all__.append("FileMinusCorner")
FileMusic = _make("file-music")
__all__.append("FileMusic")
FileOutput = _make("file-output")
__all__.append("FileOutput")
FilePen = _make("file-pen")
__all__.append("FilePen")
FilePenLine = _make("file-pen-line")
__all__.append("FilePenLine")
FilePieChart = _make("file-pie-chart")
__all__.append("FilePieChart")
FilePlay = _make("file-play")
__all__.append("FilePlay")
FilePlus = _make("file-plus")
__all__.append("FilePlus")
FilePlus2 = _make("file-plus-2")
__all__.append("FilePlus2")
FilePlusCorner = _make("file-plus-corner")
__all__.append("FilePlusCorner")
FileQuestion = _make("file-question")
__all__.append("FileQuestion")
FileQuestionMark = _make("file-question-mark")
__all__.append("FileQuestionMark")
FileScan = _make("file-scan")
__all__.append("FileScan")
FileSearch = _make("file-search")
__all__.append("FileSearch")
FileSearch2 = _make("file-search-2")
__all__.append("FileSearch2")
FileSearchCorner = _make("file-search-corner")
__all__.append("FileSearchCorner")
FileSignal = _make("file-signal")
__all__.append("FileSignal")
FileSignature = _make("file-signature")
__all__.append("FileSignature")
FileSliders = _make("file-sliders")
__all__.append("FileSliders")
FileSpreadsheet = _make("file-spreadsheet")
__all__.append("FileSpreadsheet")
FileStack = _make("file-stack")
__all__.append("FileStack")
FileSymlink = _make("file-symlink")
__all__.append("FileSymlink")
FileTerminal = _make("file-terminal")
__all__.append("FileTerminal")
FileText = _make("file-text")
__all__.append("FileText")
FileTextSparkles = _make("file-text-sparkles")
__all__.append("FileTextSparkles")
FileType = _make("file-type")
__all__.append("FileType")
FileType2 = _make("file-type-2")
__all__.append("FileType2")
FileTypeCorner = _make("file-type-corner")
__all__.append("FileTypeCorner")
FileUp = _make("file-up")
__all__.append("FileUp")
FileUser = _make("file-user")
__all__.append("FileUser")
FileVideo = _make("file-video")
__all__.append("FileVideo")
FileVideo2 = _make("file-video-2")
__all__.append("FileVideo2")
FileVideoCamera = _make("file-video-camera")
__all__.append("FileVideoCamera")
FileVolume = _make("file-volume")
__all__.append("FileVolume")
FileVolume2 = _make("file-volume-2")
__all__.append("FileVolume2")
FileWarning = _make("file-warning")
__all__.append("FileWarning")
FileX = _make("file-x")
__all__.append("FileX")
FileX2 = _make("file-x-2")
__all__.append("FileX2")
FileXCorner = _make("file-x-corner")
__all__.append("FileXCorner")
Files = _make("files")
__all__.append("Files")
Film = _make("film")
__all__.append("Film")
Filter = _make("filter")
__all__.append("Filter")
FilterX = _make("filter-x")
__all__.append("FilterX")
FingerPrint = _make("finger-print")
__all__.append("FingerPrint")
Fingerprint = _make("fingerprint")
__all__.append("Fingerprint")
FingerprintPattern = _make("fingerprint-pattern")
__all__.append("FingerprintPattern")
Fire = _make("fire")
__all__.append("Fire")
FireExtinguisher = _make("fire-extinguisher")
__all__.append("FireExtinguisher")
Fish = _make("fish")
__all__.append("Fish")
FishOff = _make("fish-off")
__all__.append("FishOff")
FishSymbol = _make("fish-symbol")
__all__.append("FishSymbol")
FishingHook = _make("fishing-hook")
__all__.append("FishingHook")
FishingRod = _make("fishing-rod")
__all__.append("FishingRod")
Flag = _make("flag")
__all__.append("Flag")
FlagOff = _make("flag-off")
__all__.append("FlagOff")
FlagTriangleLeft = _make("flag-triangle-left")
__all__.append("FlagTriangleLeft")
FlagTriangleRight = _make("flag-triangle-right")
__all__.append("FlagTriangleRight")
Flame = _make("flame")
__all__.append("Flame")
FlameKindling = _make("flame-kindling")
__all__.append("FlameKindling")
Flashlight = _make("flashlight")
__all__.append("Flashlight")
FlashlightOff = _make("flashlight-off")
__all__.append("FlashlightOff")
FlaskConical = _make("flask-conical")
__all__.append("FlaskConical")
FlaskConicalOff = _make("flask-conical-off")
__all__.append("FlaskConicalOff")
FlaskRound = _make("flask-round")
__all__.append("FlaskRound")
FlipHorizontal = _make("flip-horizontal")
__all__.append("FlipHorizontal")
FlipHorizontal2 = _make("flip-horizontal-2")
__all__.append("FlipHorizontal2")
FlipVertical = _make("flip-vertical")
__all__.append("FlipVertical")
FlipVertical2 = _make("flip-vertical-2")
__all__.append("FlipVertical2")
Flower = _make("flower")
__all__.append("Flower")
Flower2 = _make("flower-2")
__all__.append("Flower2")
Focus = _make("focus")
__all__.append("Focus")
FoldHorizontal = _make("fold-horizontal")
__all__.append("FoldHorizontal")
FoldVertical = _make("fold-vertical")
__all__.append("FoldVertical")
Folder = _make("folder")
__all__.append("Folder")
FolderArchive = _make("folder-archive")
__all__.append("FolderArchive")
FolderArrowDown = _make("folder-arrow-down")
__all__.append("FolderArrowDown")
FolderBookmark = _make("folder-bookmark")
__all__.append("FolderBookmark")
FolderCheck = _make("folder-check")
__all__.append("FolderCheck")
FolderClock = _make("folder-clock")
__all__.append("FolderClock")
FolderClosed = _make("folder-closed")
__all__.append("FolderClosed")
FolderCode = _make("folder-code")
__all__.append("FolderCode")
FolderCog = _make("folder-cog")
__all__.append("FolderCog")
FolderCog2 = _make("folder-cog-2")
__all__.append("FolderCog2")
FolderDot = _make("folder-dot")
__all__.append("FolderDot")
FolderDown = _make("folder-down")
__all__.append("FolderDown")
FolderEdit = _make("folder-edit")
__all__.append("FolderEdit")
FolderGit = _make("folder-git")
__all__.append("FolderGit")
FolderGit2 = _make("folder-git-2")
__all__.append("FolderGit2")
FolderHeart = _make("folder-heart")
__all__.append("FolderHeart")
FolderInput = _make("folder-input")
__all__.append("FolderInput")
FolderKanban = _make("folder-kanban")
__all__.append("FolderKanban")
FolderKey = _make("folder-key")
__all__.append("FolderKey")
FolderLock = _make("folder-lock")
__all__.append("FolderLock")
FolderMinus = _make("folder-minus")
__all__.append("FolderMinus")
FolderNetwork = _make("folder-network")
__all__.append("FolderNetwork")
FolderOpen = _make("folder-open")
__all__.append("FolderOpen")
FolderOpenDot = _make("folder-open-dot")
__all__.append("FolderOpenDot")
FolderOutput = _make("folder-output")
__all__.append("FolderOutput")
FolderPen = _make("folder-pen")
__all__.append("FolderPen")
FolderPlus = _make("folder-plus")
__all__.append("FolderPlus")
FolderPlusCorner = _make("folder-plus-corner")
__all__.append("FolderPlusCorner")
FolderRoot = _make("folder-root")
__all__.append("FolderRoot")
FolderSearch = _make("folder-search")
__all__.append("FolderSearch")
FolderSearch2 = _make("folder-search-2")
__all__.append("FolderSearch2")
FolderSymlink = _make("folder-symlink")
__all__.append("FolderSymlink")
FolderSync = _make("folder-sync")
__all__.append("FolderSync")
FolderTree = _make("folder-tree")
__all__.append("FolderTree")
FolderUp = _make("folder-up")
__all__.append("FolderUp")
FolderUser = _make("folder-user")
__all__.append("FolderUser")
FolderUsers = _make("folder-users")
__all__.append("FolderUsers")
FolderX = _make("folder-x")
__all__.append("FolderX")
Folders = _make("folders")
__all__.append("Folders")
Football = _make("football")
__all__.append("Football")
FootballHelmet = _make("football-helmet")
__all__.append("FootballHelmet")
Footprints = _make("footprints")
__all__.append("Footprints")
ForkKnife = _make("fork-knife")
__all__.append("ForkKnife")
ForkKnifeCrossed = _make("fork-knife-crossed")
__all__.append("ForkKnifeCrossed")
Forklift = _make("forklift")
__all__.append("Forklift")
Form = _make("form")
__all__.append("Form")
FormInput = _make("form-input")
__all__.append("FormInput")
Forward = _make("forward")
__all__.append("Forward")
Frame = _make("frame")
__all__.append("Frame")
Frown = _make("frown")
__all__.append("Frown")
Fuel = _make("fuel")
__all__.append("Fuel")
Fullscreen = _make("fullscreen")
__all__.append("Fullscreen")
FunctionSquare = _make("function-square")
__all__.append("FunctionSquare")
Funnel = _make("funnel")
__all__.append("Funnel")
FunnelPlus = _make("funnel-plus")
__all__.append("FunnelPlus")
FunnelX = _make("funnel-x")
__all__.append("FunnelX")
Galaxy = _make("galaxy")
__all__.append("Galaxy")
GalleryHorizontal = _make("gallery-horizontal")
__all__.append("GalleryHorizontal")
GalleryHorizontalEnd = _make("gallery-horizontal-end")
__all__.append("GalleryHorizontalEnd")
GalleryThumbnails = _make("gallery-thumbnails")
__all__.append("GalleryThumbnails")
GalleryVertical = _make("gallery-vertical")
__all__.append("GalleryVertical")
GalleryVerticalEnd = _make("gallery-vertical-end")
__all__.append("GalleryVerticalEnd")
Gamepad = _make("gamepad")
__all__.append("Gamepad")
Gamepad2 = _make("gamepad-2")
__all__.append("Gamepad2")
GamepadDirectional = _make("gamepad-directional")
__all__.append("GamepadDirectional")
GanttChart = _make("gantt-chart")
__all__.append("GanttChart")
GanttChartSquare = _make("gantt-chart-square")
__all__.append("GanttChartSquare")
GapHorizontal = _make("gap-horizontal")
__all__.append("GapHorizontal")
GapVertical = _make("gap-vertical")
__all__.append("GapVertical")
Gauge = _make("gauge")
__all__.append("Gauge")
GaugeCircle = _make("gauge-circle")
__all__.append("GaugeCircle")
Gavel = _make("gavel")
__all__.append("Gavel")
Gem = _make("gem")
__all__.append("Gem")
GeorgianLari = _make("georgian-lari")
__all__.append("GeorgianLari")
Germ = _make("germ")
__all__.append("Germ")
GermOff = _make("germ-off")
__all__.append("GermOff")
Ghost = _make("ghost")
__all__.append("Ghost")
Gif = _make("gif")
__all__.append("Gif")
Gift = _make("gift")
__all__.append("Gift")
GiftTop = _make("gift-top")
__all__.append("GiftTop")
GitBranch = _make("git-branch")
__all__.append("GitBranch")
GitBranchMinus = _make("git-branch-minus")
__all__.append("GitBranchMinus")
GitBranchPlus = _make("git-branch-plus")
__all__.append("GitBranchPlus")
GitCommit = _make("git-commit")
__all__.append("GitCommit")
GitCommitHorizontal = _make("git-commit-horizontal")
__all__.append("GitCommitHorizontal")
GitCommitVertical = _make("git-commit-vertical")
__all__.append("GitCommitVertical")
GitCompare = _make("git-compare")
__all__.append("GitCompare")
GitCompareArrows = _make("git-compare-arrows")
__all__.append("GitCompareArrows")
GitFork = _make("git-fork")
__all__.append("GitFork")
GitGraph = _make("git-graph")
__all__.append("GitGraph")
GitMerge = _make("git-merge")
__all__.append("GitMerge")
GitMergeConflict = _make("git-merge-conflict")
__all__.append("GitMergeConflict")
GitPullRequest = _make("git-pull-request")
__all__.append("GitPullRequest")
GitPullRequestArrow = _make("git-pull-request-arrow")
__all__.append("GitPullRequestArrow")
GitPullRequestClosed = _make("git-pull-request-closed")
__all__.append("GitPullRequestClosed")
GitPullRequestCreate = _make("git-pull-request-create")
__all__.append("GitPullRequestCreate")
GitPullRequestCreateArrow = _make("git-pull-request-create-arrow")
__all__.append("GitPullRequestCreateArrow")
GitPullRequestDraft = _make("git-pull-request-draft")
__all__.append("GitPullRequestDraft")
GlassWater = _make("glass-water")
__all__.append("GlassWater")
Glasses = _make("glasses")
__all__.append("Glasses")
Globe = _make("globe")
__all__.append("Globe")
Globe2 = _make("globe-2")
__all__.append("Globe2")
GlobeAlt = _make("globe-alt")
__all__.append("GlobeAlt")
GlobeAmericas = _make("globe-americas")
__all__.append("GlobeAmericas")
GlobeAsiaAustralia = _make("globe-asia-australia")
__all__.append("GlobeAsiaAustralia")
GlobeBan = _make("globe-ban")
__all__.append("GlobeBan")
GlobeCheck = _make("globe-check")
__all__.append("GlobeCheck")
GlobeClock = _make("globe-clock")
__all__.append("GlobeClock")
GlobeCode = _make("globe-code")
__all__.append("GlobeCode")
GlobeEuropeAfrica = _make("globe-europe-africa")
__all__.append("GlobeEuropeAfrica")
GlobeLock = _make("globe-lock")
__all__.append("GlobeLock")
GlobeOff = _make("globe-off")
__all__.append("GlobeOff")
GlobePlus = _make("globe-plus")
__all__.append("GlobePlus")
GlobeX = _make("globe-x")
__all__.append("GlobeX")
Goal = _make("goal")
__all__.append("Goal")
GolfBall = _make("golf-ball")
__all__.append("GolfBall")
Gpu = _make("gpu")
__all__.append("Gpu")
Grab = _make("grab")
__all__.append("Grab")
GraduationCap = _make("graduation-cap")
__all__.append("GraduationCap")
Grape = _make("grape")
__all__.append("Grape")
GraphHub = _make("graph-hub")
__all__.append("GraphHub")
GraphPath = _make("graph-path")
__all__.append("GraphPath")
GraphRing = _make("graph-ring")
__all__.append("GraphRing")
GraphStar = _make("graph-star")
__all__.append("GraphStar")
Grid = _make("grid")
__all__.append("Grid")
Grid2X2 = _make("grid-2-x-2")
__all__.append("Grid2X2")
Grid2X2Check = _make("grid-2-x-2-check")
__all__.append("Grid2X2Check")
Grid2X2Plus = _make("grid-2-x-2-plus")
__all__.append("Grid2X2Plus")
Grid2X2X = _make("grid-2-x-2-x")
__all__.append("Grid2X2X")
Grid2x2 = _make("grid-2x2")
__all__.append("Grid2x2")
Grid2x2Check = _make("grid-2x2-check")
__all__.append("Grid2x2Check")
Grid2x2Plus = _make("grid-2x2-plus")
__all__.append("Grid2x2Plus")
Grid2x2X = _make("grid-2x2-x")
__all__.append("Grid2x2X")
Grid3X2 = _make("grid-3-x-2")
__all__.append("Grid3X2")
Grid3X3 = _make("grid-3-x-3")
__all__.append("Grid3X3")
Grid3X3Off = _make("grid-3-x-3-off")
__all__.append("Grid3X3Off")
Grid3x2 = _make("grid-3x2")
__all__.append("Grid3x2")
Grid3x3 = _make("grid-3x3")
__all__.append("Grid3x3")
Grid3x3Off = _make("grid-3x3-off")
__all__.append("Grid3x3Off")
GridLines = _make("grid-lines")
__all__.append("GridLines")
GridLinesHorizontal = _make("grid-lines-horizontal")
__all__.append("GridLinesHorizontal")
GridLinesVertical = _make("grid-lines-vertical")
__all__.append("GridLinesVertical")
Grip = _make("grip")
__all__.append("Grip")
GripHorizontal = _make("grip-horizontal")
__all__.append("GripHorizontal")
GripVertical = _make("grip-vertical")
__all__.append("GripVertical")
Groceries = _make("groceries")
__all__.append("Groceries")
Group = _make("group")
__all__.append("Group")
Guitar = _make("guitar")
__all__.append("Guitar")
GuitarElectric = _make("guitar-electric")
__all__.append("GuitarElectric")
H1 = _make("h1")
__all__.append("H1")
H2 = _make("h2")
__all__.append("H2")
H3 = _make("h3")
__all__.append("H3")
HalfNote = _make("half-note")
__all__.append("HalfNote")
Ham = _make("ham")
__all__.append("Ham")
Hamburger = _make("hamburger")
__all__.append("Hamburger")
Hammer = _make("hammer")
__all__.append("Hammer")
Hand = _make("hand")
__all__.append("Hand")
HandCoins = _make("hand-coins")
__all__.append("HandCoins")
HandFist = _make("hand-fist")
__all__.append("HandFist")
HandGrab = _make("hand-grab")
__all__.append("HandGrab")
HandHeart = _make("hand-heart")
__all__.append("HandHeart")
HandHelping = _make("hand-helping")
__all__.append("HandHelping")
HandMetal = _make("hand-metal")
__all__.append("HandMetal")
HandPlatter = _make("hand-platter")
__all__.append("HandPlatter")
HandRaised = _make("hand-raised")
__all__.append("HandRaised")
HandThumbDown = _make("hand-thumb-down")
__all__.append("HandThumbDown")
HandThumbUp = _make("hand-thumb-up")
__all__.append("HandThumbUp")
HandTruck = _make("hand-truck")
__all__.append("HandTruck")
Handbag = _make("handbag")
__all__.append("Handbag")
HandleBottomRight = _make("handle-bottom-right")
__all__.append("HandleBottomRight")
HandsFolded = _make("hands-folded")
__all__.append("HandsFolded")
Handshake = _make("handshake")
__all__.append("Handshake")
HardDrive = _make("hard-drive")
__all__.append("HardDrive")
HardDriveDownload = _make("hard-drive-download")
__all__.append("HardDriveDownload")
HardDriveUpload = _make("hard-drive-upload")
__all__.append("HardDriveUpload")
HardHat = _make("hard-hat")
__all__.append("HardHat")
Hash = _make("hash")
__all__.append("Hash")
Hashtag = _make("hashtag")
__all__.append("Hashtag")
HatGlasses = _make("hat-glasses")
__all__.append("HatGlasses")
Haze = _make("haze")
__all__.append("Haze")
Hd = _make("hd")
__all__.append("Hd")
HdmiPort = _make("hdmi-port")
__all__.append("HdmiPort")
Heading = _make("heading")
__all__.append("Heading")
Heading1 = _make("heading-1")
__all__.append("Heading1")
Heading2 = _make("heading-2")
__all__.append("Heading2")
Heading3 = _make("heading-3")
__all__.append("Heading3")
Heading4 = _make("heading-4")
__all__.append("Heading4")
Heading5 = _make("heading-5")
__all__.append("Heading5")
Heading6 = _make("heading-6")
__all__.append("Heading6")
HeadphoneOff = _make("headphone-off")
__all__.append("HeadphoneOff")
Headphones = _make("headphones")
__all__.append("Headphones")
Headset = _make("headset")
__all__.append("Headset")
Heart = _make("heart")
__all__.append("Heart")
HeartCrack = _make("heart-crack")
__all__.append("HeartCrack")
HeartHandshake = _make("heart-handshake")
__all__.append("HeartHandshake")
HeartMinus = _make("heart-minus")
__all__.append("HeartMinus")
HeartOff = _make("heart-off")
__all__.append("HeartOff")
HeartPlus = _make("heart-plus")
__all__.append("HeartPlus")
HeartPulse = _make("heart-pulse")
__all__.append("HeartPulse")
HeartX = _make("heart-x")
__all__.append("HeartX")
Heater = _make("heater")
__all__.append("Heater")
Helicopter = _make("helicopter")
__all__.append("Helicopter")
HelpCircle = _make("help-circle")
__all__.append("HelpCircle")
HelpingHand = _make("helping-hand")
__all__.append("HelpingHand")
Hexagon = _make("hexagon")
__all__.append("Hexagon")
Highlighter = _make("highlighter")
__all__.append("Highlighter")
HikingStick = _make("hiking-stick")
__all__.append("HikingStick")
History = _make("history")
__all__.append("History")
HockeyStick = _make("hockey-stick")
__all__.append("HockeyStick")
Hole = _make("hole")
__all__.append("Hole")
Home = _make("home")
__all__.append("Home")
HomeModern = _make("home-modern")
__all__.append("HomeModern")
Hop = _make("hop")
__all__.append("Hop")
HopOff = _make("hop-off")
__all__.append("HopOff")
Hospital = _make("hospital")
__all__.append("Hospital")
HotAirBalloon = _make("hot-air-balloon")
__all__.append("HotAirBalloon")
Hotel = _make("hotel")
__all__.append("Hotel")
Hourglass = _make("hourglass")
__all__.append("Hourglass")
HourglassCog = _make("hourglass-cog")
__all__.append("HourglassCog")
House = _make("house")
__all__.append("House")
HouseArrowLeft = _make("house-arrow-left")
__all__.append("HouseArrowLeft")
HouseArrowRight = _make("house-arrow-right")
__all__.append("HouseArrowRight")
HouseCog = _make("house-cog")
__all__.append("HouseCog")
HouseCrackGround = _make("house-crack-ground")
__all__.append("HouseCrackGround")
HouseHeart = _make("house-heart")
__all__.append("HouseHeart")
HousePlug = _make("house-plug")
__all__.append("HousePlug")
HousePlus = _make("house-plus")
__all__.append("HousePlus")
HousePlusCenter = _make("house-plus-center")
__all__.append("HousePlusCenter")
HouseWifi = _make("house-wifi")
__all__.append("HouseWifi")
Houses = _make("houses")
__all__.append("Houses")
IceCream = _make("ice-cream")
__all__.append("IceCream")
IceCream2 = _make("ice-cream-2")
__all__.append("IceCream2")
IceCreamBowl = _make("ice-cream-bowl")
__all__.append("IceCreamBowl")
IceCreamCone = _make("ice-cream-cone")
__all__.append("IceCreamCone")
IceHockey = _make("ice-hockey")
__all__.append("IceHockey")
IceSkate = _make("ice-skate")
__all__.append("IceSkate")
IdCard = _make("id-card")
__all__.append("IdCard")
IdCardLanyard = _make("id-card-lanyard")
__all__.append("IdCardLanyard")
Identification = _make("identification")
__all__.append("Identification")
Image = _make("image")
__all__.append("Image")
ImageDown = _make("image-down")
__all__.append("ImageDown")
ImageExclamationPoint = _make("image-exclamation-point")
__all__.append("ImageExclamationPoint")
ImageMinus = _make("image-minus")
__all__.append("ImageMinus")
ImageOff = _make("image-off")
__all__.append("ImageOff")
ImagePlay = _make("image-play")
__all__.append("ImagePlay")
ImagePlus = _make("image-plus")
__all__.append("ImagePlus")
ImageSparkles = _make("image-sparkles")
__all__.append("ImageSparkles")
ImageUp = _make("image-up")
__all__.append("ImageUp")
ImageUpscale = _make("image-upscale")
__all__.append("ImageUpscale")
Images = _make("images")
__all__.append("Images")
Import = _make("import")
__all__.append("Import")
Inbox = _make("inbox")
__all__.append("Inbox")
InboxArrowDown = _make("inbox-arrow-down")
__all__.append("InboxArrowDown")
InboxStack = _make("inbox-stack")
__all__.append("InboxStack")
Indent = _make("indent")
__all__.append("Indent")
IndentDecrease = _make("indent-decrease")
__all__.append("IndentDecrease")
IndentIncrease = _make("indent-increase")
__all__.append("IndentIncrease")
IndianRupee = _make("indian-rupee")
__all__.append("IndianRupee")
Infinity = _make("infinity")
__all__.append("Infinity")
Info = _make("info")
__all__.append("Info")
InformationCircle = _make("information-circle")
__all__.append("InformationCircle")
Inspect = _make("inspect")
__all__.append("Inspect")
InspectionPanel = _make("inspection-panel")
__all__.append("InspectionPanel")
Italic = _make("italic")
__all__.append("Italic")
IterationCcw = _make("iteration-ccw")
__all__.append("IterationCcw")
IterationCw = _make("iteration-cw")
__all__.append("IterationCw")
IvBag = _make("iv-bag")
__all__.append("IvBag")
Jacket = _make("jacket")
__all__.append("Jacket")
JapaneseYen = _make("japanese-yen")
__all__.append("JapaneseYen")
Joystick = _make("joystick")
__all__.append("Joystick")
Kanban = _make("kanban")
__all__.append("Kanban")
KanbanSquare = _make("kanban-square")
__all__.append("KanbanSquare")
KanbanSquareDashed = _make("kanban-square-dashed")
__all__.append("KanbanSquareDashed")
Kayak = _make("kayak")
__all__.append("Kayak")
KazakhTenge = _make("kazakh-tenge")
__all__.append("KazakhTenge")
Key = _make("key")
__all__.append("Key")
KeyRound = _make("key-round")
__all__.append("KeyRound")
KeySquare = _make("key-square")
__all__.append("KeySquare")
Keyboard = _make("keyboard")
__all__.append("Keyboard")
KeyboardMusic = _make("keyboard-music")
__all__.append("KeyboardMusic")
KeyboardOff = _make("keyboard-off")
__all__.append("KeyboardOff")
Lambda = _make("lambda")
__all__.append("Lambda")
Lamp = _make("lamp")
__all__.append("Lamp")
LampCeiling = _make("lamp-ceiling")
__all__.append("LampCeiling")
LampDesk = _make("lamp-desk")
__all__.append("LampDesk")
LampFloor = _make("lamp-floor")
__all__.append("LampFloor")
LampWallDown = _make("lamp-wall-down")
__all__.append("LampWallDown")
LampWallUp = _make("lamp-wall-up")
__all__.append("LampWallUp")
LandPlot = _make("land-plot")
__all__.append("LandPlot")
Landmark = _make("landmark")
__all__.append("Landmark")
Language = _make("language")
__all__.append("Language")
Languages = _make("languages")
__all__.append("Languages")
Laptop = _make("laptop")
__all__.append("Laptop")
Laptop2 = _make("laptop-2")
__all__.append("Laptop2")
LaptopMinimal = _make("laptop-minimal")
__all__.append("LaptopMinimal")
LaptopMinimalCheck = _make("laptop-minimal-check")
__all__.append("LaptopMinimalCheck")
Laser = _make("laser")
__all__.append("Laser")
Lasso = _make("lasso")
__all__.append("Lasso")
LassoSelect = _make("lasso-select")
__all__.append("LassoSelect")
Laugh = _make("laugh")
__all__.append("Laugh")
LayerArrowDown = _make("layer-arrow-down")
__all__.append("LayerArrowDown")
LayerArrowUp = _make("layer-arrow-up")
__all__.append("LayerArrowUp")
Layers = _make("layers")
__all__.append("Layers")
Layers2 = _make("layers-2")
__all__.append("Layers2")
Layers3 = _make("layers-3")
__all__.append("Layers3")
LayersArrowDown = _make("layers-arrow-down")
__all__.append("LayersArrowDown")
LayersArrowUp = _make("layers-arrow-up")
__all__.append("LayersArrowUp")
LayersMinus = _make("layers-minus")
__all__.append("LayersMinus")
LayersPlus = _make("layers-plus")
__all__.append("LayersPlus")
Layout = _make("layout")
__all__.append("Layout")
LayoutArrowDown = _make("layout-arrow-down")
__all__.append("LayoutArrowDown")
LayoutArrowRight = _make("layout-arrow-right")
__all__.append("LayoutArrowRight")
LayoutDashboard = _make("layout-dashboard")
__all__.append("LayoutDashboard")
LayoutFreeform = _make("layout-freeform")
__all__.append("LayoutFreeform")
LayoutGrid = _make("layout-grid")
__all__.append("LayoutGrid")
LayoutGridCircles = _make("layout-grid-circles")
__all__.append("LayoutGridCircles")
LayoutGridPlus = _make("layout-grid-plus")
__all__.append("LayoutGridPlus")
LayoutList = _make("layout-list")
__all__.append("LayoutList")
LayoutPanelLeft = _make("layout-panel-left")
__all__.append("LayoutPanelLeft")
LayoutPanelTop = _make("layout-panel-top")
__all__.append("LayoutPanelTop")
LayoutTemplate = _make("layout-template")
__all__.append("LayoutTemplate")
Leaf = _make("leaf")
__all__.append("Leaf")
LeafyGreen = _make("leafy-green")
__all__.append("LeafyGreen")
Lectern = _make("lectern")
__all__.append("Lectern")
Lens = _make("lens")
__all__.append("Lens")
LensConcave = _make("lens-concave")
__all__.append("LensConcave")
LensConvex = _make("lens-convex")
__all__.append("LensConvex")
LetterA = _make("letter-a")
__all__.append("LetterA")
LetterB = _make("letter-b")
__all__.append("LetterB")
LetterC = _make("letter-c")
__all__.append("LetterC")
LetterD = _make("letter-d")
__all__.append("LetterD")
LetterE = _make("letter-e")
__all__.append("LetterE")
LetterF = _make("letter-f")
__all__.append("LetterF")
LetterG = _make("letter-g")
__all__.append("LetterG")
LetterH = _make("letter-h")
__all__.append("LetterH")
LetterI = _make("letter-i")
__all__.append("LetterI")
LetterJ = _make("letter-j")
__all__.append("LetterJ")
LetterK = _make("letter-k")
__all__.append("LetterK")
LetterL = _make("letter-l")
__all__.append("LetterL")
LetterM = _make("letter-m")
__all__.append("LetterM")
LetterN = _make("letter-n")
__all__.append("LetterN")
LetterO = _make("letter-o")
__all__.append("LetterO")
LetterP = _make("letter-p")
__all__.append("LetterP")
LetterQ = _make("letter-q")
__all__.append("LetterQ")
LetterR = _make("letter-r")
__all__.append("LetterR")
LetterS = _make("letter-s")
__all__.append("LetterS")
LetterSpacing = _make("letter-spacing")
__all__.append("LetterSpacing")
LetterT = _make("letter-t")
__all__.append("LetterT")
LetterText = _make("letter-text")
__all__.append("LetterText")
LetterU = _make("letter-u")
__all__.append("LetterU")
LetterV = _make("letter-v")
__all__.append("LetterV")
LetterW = _make("letter-w")
__all__.append("LetterW")
LetterX = _make("letter-x")
__all__.append("LetterX")
LetterY = _make("letter-y")
__all__.append("LetterY")
LetterZ = _make("letter-z")
__all__.append("LetterZ")
Letters = _make("letters")
__all__.append("Letters")
Library = _make("library")
__all__.append("Library")
LibraryBig = _make("library-big")
__all__.append("LibraryBig")
LibrarySquare = _make("library-square")
__all__.append("LibrarySquare")
LifeBuoy = _make("life-buoy")
__all__.append("LifeBuoy")
Lifebuoy = _make("lifebuoy")
__all__.append("Lifebuoy")
Ligature = _make("ligature")
__all__.append("Ligature")
LightBulb = _make("light-bulb")
__all__.append("LightBulb")
Lightbulb = _make("lightbulb")
__all__.append("Lightbulb")
LightbulbOff = _make("lightbulb-off")
__all__.append("LightbulbOff")
Lighthouse = _make("lighthouse")
__all__.append("Lighthouse")
LineChart = _make("line-chart")
__all__.append("LineChart")
LineDotBottomVertical = _make("line-dot-bottom-vertical")
__all__.append("LineDotBottomVertical")
LineDotLeftHorizontal = _make("line-dot-left-horizontal")
__all__.append("LineDotLeftHorizontal")
LineDotRightHorizontal = _make("line-dot-right-horizontal")
__all__.append("LineDotRightHorizontal")
LineDotTopVertical = _make("line-dot-top-vertical")
__all__.append("LineDotTopVertical")
LineHeight = _make("line-height")
__all__.append("LineHeight")
LineSquiggle = _make("line-squiggle")
__all__.append("LineSquiggle")
LineStyle = _make("line-style")
__all__.append("LineStyle")
Link = _make("link")
__all__.append("Link")
Link2 = _make("link-2")
__all__.append("Link2")
Link2Off = _make("link-2-off")
__all__.append("Link2Off")
LinkBroken = _make("link-broken")
__all__.append("LinkBroken")
LinkHorizontal = _make("link-horizontal")
__all__.append("LinkHorizontal")
LinkHorizontalBroken = _make("link-horizontal-broken")
__all__.append("LinkHorizontalBroken")
LinkHorizontalOff = _make("link-horizontal-off")
__all__.append("LinkHorizontalOff")
LinkInterlocked = _make("link-interlocked")
__all__.append("LinkInterlocked")
LinkOff = _make("link-off")
__all__.append("LinkOff")
LinkSlash = _make("link-slash")
__all__.append("LinkSlash")
List = _make("list")
__all__.append("List")
ListBullet = _make("list-bullet")
__all__.append("ListBullet")
ListCheck = _make("list-check")
__all__.append("ListCheck")
ListChecks = _make("list-checks")
__all__.append("ListChecks")
ListChevronsDownUp = _make("list-chevrons-down-up")
__all__.append("ListChevronsDownUp")
ListChevronsUpDown = _make("list-chevrons-up-down")
__all__.append("ListChevronsUpDown")
ListClock = _make("list-clock")
__all__.append("ListClock")
ListCollapse = _make("list-collapse")
__all__.append("ListCollapse")
ListEnd = _make("list-end")
__all__.append("ListEnd")
ListFilter = _make("list-filter")
__all__.append("ListFilter")
ListFilterPlus = _make("list-filter-plus")
__all__.append("ListFilterPlus")
ListIndentDecrease = _make("list-indent-decrease")
__all__.append("ListIndentDecrease")
ListIndentIncrease = _make("list-indent-increase")
__all__.append("ListIndentIncrease")
ListMinus = _make("list-minus")
__all__.append("ListMinus")
ListMusic = _make("list-music")
__all__.append("ListMusic")
ListOrdered = _make("list-ordered")
__all__.append("ListOrdered")
ListPlus = _make("list-plus")
__all__.append("ListPlus")
ListRestart = _make("list-restart")
__all__.append("ListRestart")
ListSortAscending = _make("list-sort-ascending")
__all__.append("ListSortAscending")
ListSortDescending = _make("list-sort-descending")
__all__.append("ListSortDescending")
ListStart = _make("list-start")
__all__.append("ListStart")
ListTodo = _make("list-todo")
__all__.append("ListTodo")
ListTree = _make("list-tree")
__all__.append("ListTree")
ListVideo = _make("list-video")
__all__.append("ListVideo")
ListX = _make("list-x")
__all__.append("ListX")
ListXCorner = _make("list-x-corner")
__all__.append("ListXCorner")
Loader = _make("loader")
__all__.append("Loader")
Loader2 = _make("loader-2")
__all__.append("Loader2")
LoaderCircle = _make("loader-circle")
__all__.append("LoaderCircle")
LoaderPinwheel = _make("loader-pinwheel")
__all__.append("LoaderPinwheel")
Locate = _make("locate")
__all__.append("Locate")
LocateFixed = _make("locate-fixed")
__all__.append("LocateFixed")
LocateOff = _make("locate-off")
__all__.append("LocateOff")
LocationEdit = _make("location-edit")
__all__.append("LocationEdit")
Lock = _make("lock")
__all__.append("Lock")
LockClosed = _make("lock-closed")
__all__.append("LockClosed")
LockKeyhole = _make("lock-keyhole")
__all__.append("LockKeyhole")
LockKeyholeOpen = _make("lock-keyhole-open")
__all__.append("LockKeyholeOpen")
LockOpen = _make("lock-open")
__all__.append("LockOpen")
LogIn = _make("log-in")
__all__.append("LogIn")
LogOut = _make("log-out")
__all__.append("LogOut")
Logs = _make("logs")
__all__.append("Logs")
Lollipop = _make("lollipop")
__all__.append("Lollipop")
Luggage = _make("luggage")
__all__.append("Luggage")
MSquare = _make("m-square")
__all__.append("MSquare")
Magnet = _make("magnet")
__all__.append("Magnet")
MagnifyingGlass = _make("magnifying-glass")
__all__.append("MagnifyingGlass")
MagnifyingGlassCircle = _make("magnifying-glass-circle")
__all__.append("MagnifyingGlassCircle")
MagnifyingGlassMinus = _make("magnifying-glass-minus")
__all__.append("MagnifyingGlassMinus")
MagnifyingGlassPlus = _make("magnifying-glass-plus")
__all__.append("MagnifyingGlassPlus")
Mail = _make("mail")
__all__.append("Mail")
MailAlert = _make("mail-alert")
__all__.append("MailAlert")
MailBadge = _make("mail-badge")
__all__.append("MailBadge")
MailCheck = _make("mail-check")
__all__.append("MailCheck")
MailClock = _make("mail-clock")
__all__.append("MailClock")
MailDot = _make("mail-dot")
__all__.append("MailDot")
MailExclamationPoint = _make("mail-exclamation-point")
__all__.append("MailExclamationPoint")
MailMinus = _make("mail-minus")
__all__.append("MailMinus")
MailOpen = _make("mail-open")
__all__.append("MailOpen")
MailPen = _make("mail-pen")
__all__.append("MailPen")
MailPlus = _make("mail-plus")
__all__.append("MailPlus")
MailQuestion = _make("mail-question")
__all__.append("MailQuestion")
MailQuestionMark = _make("mail-question-mark")
__all__.append("MailQuestionMark")
MailSearch = _make("mail-search")
__all__.append("MailSearch")
MailSend = _make("mail-send")
__all__.append("MailSend")
MailWarning = _make("mail-warning")
__all__.append("MailWarning")
MailX = _make("mail-x")
__all__.append("MailX")
Mailbox = _make("mailbox")
__all__.append("Mailbox")
Mails = _make("mails")
__all__.append("Mails")
Mango = _make("mango")
__all__.append("Mango")
Map = _make("map")
__all__.append("Map")
MapMinus = _make("map-minus")
__all__.append("MapMinus")
MapPin = _make("map-pin")
__all__.append("MapPin")
MapPinCheck = _make("map-pin-check")
__all__.append("MapPinCheck")
MapPinCheckInside = _make("map-pin-check-inside")
__all__.append("MapPinCheckInside")
MapPinHouse = _make("map-pin-house")
__all__.append("MapPinHouse")
MapPinMinus = _make("map-pin-minus")
__all__.append("MapPinMinus")
MapPinMinusInside = _make("map-pin-minus-inside")
__all__.append("MapPinMinusInside")
MapPinOff = _make("map-pin-off")
__all__.append("MapPinOff")
MapPinPen = _make("map-pin-pen")
__all__.append("MapPinPen")
MapPinPlus = _make("map-pin-plus")
__all__.append("MapPinPlus")
MapPinPlusInside = _make("map-pin-plus-inside")
__all__.append("MapPinPlusInside")
MapPinSearch = _make("map-pin-search")
__all__.append("MapPinSearch")
MapPinX = _make("map-pin-x")
__all__.append("MapPinX")
MapPinXInside = _make("map-pin-x-inside")
__all__.append("MapPinXInside")
MapPinned = _make("map-pinned")
__all__.append("MapPinned")
MapPlus = _make("map-plus")
__all__.append("MapPlus")
Margin = _make("margin")
__all__.append("Margin")
MarginBottom = _make("margin-bottom")
__all__.append("MarginBottom")
MarginHorizontal = _make("margin-horizontal")
__all__.append("MarginHorizontal")
MarginLeft = _make("margin-left")
__all__.append("MarginLeft")
MarginRight = _make("margin-right")
__all__.append("MarginRight")
MarginTop = _make("margin-top")
__all__.append("MarginTop")
MarginVertical = _make("margin-vertical")
__all__.append("MarginVertical")
Mars = _make("mars")
__all__.append("Mars")
MarsStroke = _make("mars-stroke")
__all__.append("MarsStroke")
Martini = _make("martini")
__all__.append("Martini")
Maximize = _make("maximize")
__all__.append("Maximize")
Maximize2 = _make("maximize-2")
__all__.append("Maximize2")
Medal = _make("medal")
__all__.append("Medal")
Megaphone = _make("megaphone")
__all__.append("Megaphone")
MegaphoneOff = _make("megaphone-off")
__all__.append("MegaphoneOff")
Meh = _make("meh")
__all__.append("Meh")
MemoryStick = _make("memory-stick")
__all__.append("MemoryStick")
Menu = _make("menu")
__all__.append("Menu")
MenuSquare = _make("menu-square")
__all__.append("MenuSquare")
Merge = _make("merge")
__all__.append("Merge")
MessageCircle = _make("message-circle")
__all__.append("MessageCircle")
MessageCircleAlert = _make("message-circle-alert")
__all__.append("MessageCircleAlert")
MessageCircleCheck = _make("message-circle-check")
__all__.append("MessageCircleCheck")
MessageCircleCode = _make("message-circle-code")
__all__.append("MessageCircleCode")
MessageCircleDashed = _make("message-circle-dashed")
__all__.append("MessageCircleDashed")
MessageCircleDashedCheck = _make("message-circle-dashed-check")
__all__.append("MessageCircleDashedCheck")
MessageCircleExclamationPoint = _make("message-circle-exclamation-point")
__all__.append("MessageCircleExclamationPoint")
MessageCircleHeart = _make("message-circle-heart")
__all__.append("MessageCircleHeart")
MessageCircleMore = _make("message-circle-more")
__all__.append("MessageCircleMore")
MessageCircleOff = _make("message-circle-off")
__all__.append("MessageCircleOff")
MessageCirclePlus = _make("message-circle-plus")
__all__.append("MessageCirclePlus")
MessageCircleQuestion = _make("message-circle-question")
__all__.append("MessageCircleQuestion")
MessageCircleQuestionMark = _make("message-circle-question-mark")
__all__.append("MessageCircleQuestionMark")
MessageCircleReply = _make("message-circle-reply")
__all__.append("MessageCircleReply")
MessageCircleText = _make("message-circle-text")
__all__.append("MessageCircleText")
MessageCircleWarning = _make("message-circle-warning")
__all__.append("MessageCircleWarning")
MessageCircleX = _make("message-circle-x")
__all__.append("MessageCircleX")
MessageSquare = _make("message-square")
__all__.append("MessageSquare")
MessageSquareAlert = _make("message-square-alert")
__all__.append("MessageSquareAlert")
MessageSquareCheck = _make("message-square-check")
__all__.append("MessageSquareCheck")
MessageSquareCode = _make("message-square-code")
__all__.append("MessageSquareCode")
MessageSquareDashed = _make("message-square-dashed")
__all__.append("MessageSquareDashed")
MessageSquareDiff = _make("message-square-diff")
__all__.append("MessageSquareDiff")
MessageSquareDot = _make("message-square-dot")
__all__.append("MessageSquareDot")
MessageSquareExclamationPoint = _make("message-square-exclamation-point")
__all__.append("MessageSquareExclamationPoint")
MessageSquareHeart = _make("message-square-heart")
__all__.append("MessageSquareHeart")
MessageSquareLock = _make("message-square-lock")
__all__.append("MessageSquareLock")
MessageSquareMore = _make("message-square-more")
__all__.append("MessageSquareMore")
MessageSquareOff = _make("message-square-off")
__all__.append("MessageSquareOff")
MessageSquarePlus = _make("message-square-plus")
__all__.append("MessageSquarePlus")
MessageSquareQuote = _make("message-square-quote")
__all__.append("MessageSquareQuote")
MessageSquareReply = _make("message-square-reply")
__all__.append("MessageSquareReply")
MessageSquareShare = _make("message-square-share")
__all__.append("MessageSquareShare")
MessageSquareText = _make("message-square-text")
__all__.append("MessageSquareText")
MessageSquareWarning = _make("message-square-warning")
__all__.append("MessageSquareWarning")
MessageSquareX = _make("message-square-x")
__all__.append("MessageSquareX")
MessagesCircle = _make("messages-circle")
__all__.append("MessagesCircle")
MessagesSquare = _make("messages-square")
__all__.append("MessagesSquare")
Metronome = _make("metronome")
__all__.append("Metronome")
Mic = _make("mic")
__all__.append("Mic")
Mic2 = _make("mic-2")
__all__.append("Mic2")
MicAudioLines = _make("mic-audio-lines")
__all__.append("MicAudioLines")
MicOff = _make("mic-off")
__all__.append("MicOff")
MicSignal = _make("mic-signal")
__all__.append("MicSignal")
MicVocal = _make("mic-vocal")
__all__.append("MicVocal")
Microchip = _make("microchip")
__all__.append("Microchip")
Microphone = _make("microphone")
__all__.append("Microphone")
Microscope = _make("microscope")
__all__.append("Microscope")
Microwave = _make("microwave")
__all__.append("Microwave")
MidiPort = _make("midi-port")
__all__.append("MidiPort")
Milestone = _make("milestone")
__all__.append("Milestone")
Milk = _make("milk")
__all__.append("Milk")
MilkOff = _make("milk-off")
__all__.append("MilkOff")
Minimize = _make("minimize")
__all__.append("Minimize")
Minimize2 = _make("minimize-2")
__all__.append("Minimize2")
Minus = _make("minus")
__all__.append("Minus")
MinusCircle = _make("minus-circle")
__all__.append("MinusCircle")
MinusSmall = _make("minus-small")
__all__.append("MinusSmall")
MinusSquare = _make("minus-square")
__all__.append("MinusSquare")
MirrorRectangular = _make("mirror-rectangular")
__all__.append("MirrorRectangular")
MirrorRound = _make("mirror-round")
__all__.append("MirrorRound")
Monitor = _make("monitor")
__all__.append("Monitor")
MonitorActivity = _make("monitor-activity")
__all__.append("MonitorActivity")
MonitorCheck = _make("monitor-check")
__all__.append("MonitorCheck")
MonitorCloud = _make("monitor-cloud")
__all__.append("MonitorCloud")
MonitorCog = _make("monitor-cog")
__all__.append("MonitorCog")
MonitorDot = _make("monitor-dot")
__all__.append("MonitorDot")
MonitorDown = _make("monitor-down")
__all__.append("MonitorDown")
MonitorOff = _make("monitor-off")
__all__.append("MonitorOff")
MonitorPause = _make("monitor-pause")
__all__.append("MonitorPause")
MonitorPc = _make("monitor-pc")
__all__.append("MonitorPc")
MonitorPlay = _make("monitor-play")
__all__.append("MonitorPlay")
MonitorSmartphone = _make("monitor-smartphone")
__all__.append("MonitorSmartphone")
MonitorSpeaker = _make("monitor-speaker")
__all__.append("MonitorSpeaker")
MonitorStop = _make("monitor-stop")
__all__.append("MonitorStop")
MonitorUp = _make("monitor-up")
__all__.append("MonitorUp")
MonitorX = _make("monitor-x")
__all__.append("MonitorX")
Moon = _make("moon")
__all__.append("Moon")
MoonStar = _make("moon-star")
__all__.append("MoonStar")
Mop = _make("mop")
__all__.append("Mop")
MopSparkles = _make("mop-sparkles")
__all__.append("MopSparkles")
Moped = _make("moped")
__all__.append("Moped")
MoreHorizontal = _make("more-horizontal")
__all__.append("MoreHorizontal")
MoreVertical = _make("more-vertical")
__all__.append("MoreVertical")
Mosque = _make("mosque")
__all__.append("Mosque")
Motorbike = _make("motorbike")
__all__.append("Motorbike")
MoundShovel = _make("mound-shovel")
__all__.append("MoundShovel")
Mountain = _make("mountain")
__all__.append("Mountain")
MountainSnow = _make("mountain-snow")
__all__.append("MountainSnow")
Mouse = _make("mouse")
__all__.append("Mouse")
MouseLeft = _make("mouse-left")
__all__.append("MouseLeft")
MouseOff = _make("mouse-off")
__all__.append("MouseOff")
MousePointer = _make("mouse-pointer")
__all__.append("MousePointer")
MousePointer2 = _make("mouse-pointer-2")
__all__.append("MousePointer2")
MousePointer2Off = _make("mouse-pointer-2-off")
__all__.append("MousePointer2Off")
MousePointerBan = _make("mouse-pointer-ban")
__all__.append("MousePointerBan")
MousePointerClick = _make("mouse-pointer-click")
__all__.append("MousePointerClick")
MousePointerSquareDashed = _make("mouse-pointer-square-dashed")
__all__.append("MousePointerSquareDashed")
MouseRight = _make("mouse-right")
__all__.append("MouseRight")
Mouth = _make("mouth")
__all__.append("Mouth")
MouthOff = _make("mouth-off")
__all__.append("MouthOff")
Move = _make("move")
__all__.append("Move")
Move3D = _make("move-3-d")
__all__.append("Move3D")
Move3d = _make("move-3d")
__all__.append("Move3d")
MoveDiagonal = _make("move-diagonal")
__all__.append("MoveDiagonal")
MoveDiagonal2 = _make("move-diagonal-2")
__all__.append("MoveDiagonal2")
MoveDown = _make("move-down")
__all__.append("MoveDown")
MoveDownLeft = _make("move-down-left")
__all__.append("MoveDownLeft")
MoveDownRight = _make("move-down-right")
__all__.append("MoveDownRight")
MoveHorizontal = _make("move-horizontal")
__all__.append("MoveHorizontal")
MoveLeft = _make("move-left")
__all__.append("MoveLeft")
MoveRight = _make("move-right")
__all__.append("MoveRight")
MoveUp = _make("move-up")
__all__.append("MoveUp")
MoveUpLeft = _make("move-up-left")
__all__.append("MoveUpLeft")
MoveUpRight = _make("move-up-right")
__all__.append("MoveUpRight")
MoveVertical = _make("move-vertical")
__all__.append("MoveVertical")
Music = _make("music")
__all__.append("Music")
Music2 = _make("music-2")
__all__.append("Music2")
Music3 = _make("music-3")
__all__.append("Music3")
Music4 = _make("music-4")
__all__.append("Music4")
MusicalNote = _make("musical-note")
__all__.append("MusicalNote")
Navigation = _make("navigation")
__all__.append("Navigation")
Navigation2 = _make("navigation-2")
__all__.append("Navigation2")
Navigation2Off = _make("navigation-2-off")
__all__.append("Navigation2Off")
NavigationOff = _make("navigation-off")
__all__.append("NavigationOff")
NavigationVertical = _make("navigation-vertical")
__all__.append("NavigationVertical")
NavigationVerticalOff = _make("navigation-vertical-off")
__all__.append("NavigationVerticalOff")
NepaliRupee = _make("nepali-rupee")
__all__.append("NepaliRupee")
Network = _make("network")
__all__.append("Network")
Newspaper = _make("newspaper")
__all__.append("Newspaper")
Nfc = _make("nfc")
__all__.append("Nfc")
NigerianNaira = _make("nigerian-naira")
__all__.append("NigerianNaira")
NoSymbol = _make("no-symbol")
__all__.append("NoSymbol")
NonBinary = _make("non-binary")
__all__.append("NonBinary")
Notebook = _make("notebook")
__all__.append("Notebook")
NotebookDot = _make("notebook-dot")
__all__.append("NotebookDot")
NotebookPen = _make("notebook-pen")
__all__.append("NotebookPen")
NotebookTabs = _make("notebook-tabs")
__all__.append("NotebookTabs")
NotebookText = _make("notebook-text")
__all__.append("NotebookText")
NotepadText = _make("notepad-text")
__all__.append("NotepadText")
NotepadTextDashed = _make("notepad-text-dashed")
__all__.append("NotepadTextDashed")
NumberedList = _make("numbered-list")
__all__.append("NumberedList")
Numbers = _make("numbers")
__all__.append("Numbers")
Nut = _make("nut")
__all__.append("Nut")
NutOff = _make("nut-off")
__all__.append("NutOff")
Octagon = _make("octagon")
__all__.append("Octagon")
OctagonAlert = _make("octagon-alert")
__all__.append("OctagonAlert")
OctagonExclamationPoint = _make("octagon-exclamation-point")
__all__.append("OctagonExclamationPoint")
OctagonMinus = _make("octagon-minus")
__all__.append("OctagonMinus")
OctagonPause = _make("octagon-pause")
__all__.append("OctagonPause")
OctagonX = _make("octagon-x")
__all__.append("OctagonX")
Omega = _make("omega")
__all__.append("Omega")
Opacity = _make("opacity")
__all__.append("Opacity")
Option = _make("option")
__all__.append("Option")
Orbit = _make("orbit")
__all__.append("Orbit")
Origami = _make("origami")
__all__.append("Origami")
Outdent = _make("outdent")
__all__.append("Outdent")
Package = _make("package")
__all__.append("Package")
Package2 = _make("package-2")
__all__.append("Package2")
PackageArrowBendUpLeft = _make("package-arrow-bend-up-left")
__all__.append("PackageArrowBendUpLeft")
PackageCheck = _make("package-check")
__all__.append("PackageCheck")
PackageMinus = _make("package-minus")
__all__.append("PackageMinus")
PackageOpen = _make("package-open")
__all__.append("PackageOpen")
PackagePen = _make("package-pen")
__all__.append("PackagePen")
PackagePlus = _make("package-plus")
__all__.append("PackagePlus")
PackageQuestionMark = _make("package-question-mark")
__all__.append("PackageQuestionMark")
PackageSearch = _make("package-search")
__all__.append("PackageSearch")
PackageX = _make("package-x")
__all__.append("PackageX")
PaintBrush = _make("paint-brush")
__all__.append("PaintBrush")
PaintBucket = _make("paint-bucket")
__all__.append("PaintBucket")
PaintGun = _make("paint-gun")
__all__.append("PaintGun")
PaintRoller = _make("paint-roller")
__all__.append("PaintRoller")
Paintbrush = _make("paintbrush")
__all__.append("Paintbrush")
Paintbrush2 = _make("paintbrush-2")
__all__.append("Paintbrush2")
PaintbrushVertical = _make("paintbrush-vertical")
__all__.append("PaintbrushVertical")
Palette = _make("palette")
__all__.append("Palette")
Palmtree = _make("palmtree")
__all__.append("Palmtree")
Panda = _make("panda")
__all__.append("Panda")
PanelBottom = _make("panel-bottom")
__all__.append("PanelBottom")
PanelBottomClose = _make("panel-bottom-close")
__all__.append("PanelBottomClose")
PanelBottomDashed = _make("panel-bottom-dashed")
__all__.append("PanelBottomDashed")
PanelBottomInactive = _make("panel-bottom-inactive")
__all__.append("PanelBottomInactive")
PanelBottomOpen = _make("panel-bottom-open")
__all__.append("PanelBottomOpen")
PanelLeft = _make("panel-left")
__all__.append("PanelLeft")
PanelLeftClose = _make("panel-left-close")
__all__.append("PanelLeftClose")
PanelLeftDashed = _make("panel-left-dashed")
__all__.append("PanelLeftDashed")
PanelLeftInactive = _make("panel-left-inactive")
__all__.append("PanelLeftInactive")
PanelLeftOpen = _make("panel-left-open")
__all__.append("PanelLeftOpen")
PanelLeftRightDashed = _make("panel-left-right-dashed")
__all__.append("PanelLeftRightDashed")
PanelRight = _make("panel-right")
__all__.append("PanelRight")
PanelRightClose = _make("panel-right-close")
__all__.append("PanelRightClose")
PanelRightDashed = _make("panel-right-dashed")
__all__.append("PanelRightDashed")
PanelRightInactive = _make("panel-right-inactive")
__all__.append("PanelRightInactive")
PanelRightOpen = _make("panel-right-open")
__all__.append("PanelRightOpen")
PanelTop = _make("panel-top")
__all__.append("PanelTop")
PanelTopBottomDashed = _make("panel-top-bottom-dashed")
__all__.append("PanelTopBottomDashed")
PanelTopClose = _make("panel-top-close")
__all__.append("PanelTopClose")
PanelTopDashed = _make("panel-top-dashed")
__all__.append("PanelTopDashed")
PanelTopInactive = _make("panel-top-inactive")
__all__.append("PanelTopInactive")
PanelTopOpen = _make("panel-top-open")
__all__.append("PanelTopOpen")
PanelsLeftBottom = _make("panels-left-bottom")
__all__.append("PanelsLeftBottom")
PanelsLeftRight = _make("panels-left-right")
__all__.append("PanelsLeftRight")
PanelsRightBottom = _make("panels-right-bottom")
__all__.append("PanelsRightBottom")
PanelsTopBottom = _make("panels-top-bottom")
__all__.append("PanelsTopBottom")
PanelsTopLeft = _make("panels-top-left")
__all__.append("PanelsTopLeft")
PaperAirplane = _make("paper-airplane")
__all__.append("PaperAirplane")
PaperBag = _make("paper-bag")
__all__.append("PaperBag")
PaperClip = _make("paper-clip")
__all__.append("PaperClip")
Paperclip = _make("paperclip")
__all__.append("Paperclip")
Parasol = _make("parasol")
__all__.append("Parasol")
Parentheses = _make("parentheses")
__all__.append("Parentheses")
Park = _make("park")
__all__.append("Park")
ParkingCircle = _make("parking-circle")
__all__.append("ParkingCircle")
ParkingCircleOff = _make("parking-circle-off")
__all__.append("ParkingCircleOff")
ParkingMeter = _make("parking-meter")
__all__.append("ParkingMeter")
ParkingSquare = _make("parking-square")
__all__.append("ParkingSquare")
ParkingSquareOff = _make("parking-square-off")
__all__.append("ParkingSquareOff")
PartyPopper = _make("party-popper")
__all__.append("PartyPopper")
Pause = _make("pause")
__all__.append("Pause")
PauseCircle = _make("pause-circle")
__all__.append("PauseCircle")
PauseOctagon = _make("pause-octagon")
__all__.append("PauseOctagon")
PawPrint = _make("paw-print")
__all__.append("PawPrint")
PcCase = _make("pc-case")
__all__.append("PcCase")
Pen = _make("pen")
__all__.append("Pen")
PenBox = _make("pen-box")
__all__.append("PenBox")
PenLine = _make("pen-line")
__all__.append("PenLine")
PenOff = _make("pen-off")
__all__.append("PenOff")
PenSquare = _make("pen-square")
__all__.append("PenSquare")
PenTool = _make("pen-tool")
__all__.append("PenTool")
Pencil = _make("pencil")
__all__.append("Pencil")
PencilLine = _make("pencil-line")
__all__.append("PencilLine")
PencilOff = _make("pencil-off")
__all__.append("PencilOff")
PencilRuler = _make("pencil-ruler")
__all__.append("PencilRuler")
PencilSparkles = _make("pencil-sparkles")
__all__.append("PencilSparkles")
PencilSquare = _make("pencil-square")
__all__.append("PencilSquare")
Pentagon = _make("pentagon")
__all__.append("Pentagon")
Percent = _make("percent")
__all__.append("Percent")
PercentBadge = _make("percent-badge")
__all__.append("PercentBadge")
PercentCircle = _make("percent-circle")
__all__.append("PercentCircle")
PercentDiamond = _make("percent-diamond")
__all__.append("PercentDiamond")
PercentSquare = _make("percent-square")
__all__.append("PercentSquare")
PerfumeBottle = _make("perfume-bottle")
__all__.append("PerfumeBottle")
Person = _make("person")
__all__.append("Person")
PersonArmsSpread = _make("person-arms-spread")
__all__.append("PersonArmsSpread")
PersonCycling = _make("person-cycling")
__all__.append("PersonCycling")
PersonEllipse = _make("person-ellipse")
__all__.append("PersonEllipse")
PersonHeight = _make("person-height")
__all__.append("PersonHeight")
PersonRunning = _make("person-running")
__all__.append("PersonRunning")
PersonSitting = _make("person-sitting")
__all__.append("PersonSitting")
PersonStanding = _make("person-standing")
__all__.append("PersonStanding")
PersonSwimming = _make("person-swimming")
__all__.append("PersonSwimming")
PersonWalking = _make("person-walking")
__all__.append("PersonWalking")
PersonWalkingCane = _make("person-walking-cane")
__all__.append("PersonWalkingCane")
PersonWalkingStick = _make("person-walking-stick")
__all__.append("PersonWalkingStick")
PersonWheelchair = _make("person-wheelchair")
__all__.append("PersonWheelchair")
PersonWheelchairMobility = _make("person-wheelchair-mobility")
__all__.append("PersonWheelchairMobility")
PersonsHoldingHands = _make("persons-holding-hands")
__all__.append("PersonsHoldingHands")
Phi = _make("phi")
__all__.append("Phi")
PhilippinePeso = _make("philippine-peso")
__all__.append("PhilippinePeso")
Phone = _make("phone")
__all__.append("Phone")
PhoneArrowDownLeft = _make("phone-arrow-down-left")
__all__.append("PhoneArrowDownLeft")
PhoneArrowUpRight = _make("phone-arrow-up-right")
__all__.append("PhoneArrowUpRight")
PhoneCall = _make("phone-call")
__all__.append("PhoneCall")
PhoneForwarded = _make("phone-forwarded")
__all__.append("PhoneForwarded")
PhoneIncoming = _make("phone-incoming")
__all__.append("PhoneIncoming")
PhoneLog = _make("phone-log")
__all__.append("PhoneLog")
PhoneMissed = _make("phone-missed")
__all__.append("PhoneMissed")
PhoneOff = _make("phone-off")
__all__.append("PhoneOff")
PhoneOutgoing = _make("phone-outgoing")
__all__.append("PhoneOutgoing")
PhoneXMark = _make("phone-x-mark")
__all__.append("PhoneXMark")
Photo = _make("photo")
__all__.append("Photo")
Pi = _make("pi")
__all__.append("Pi")
PiSquare = _make("pi-square")
__all__.append("PiSquare")
Piano = _make("piano")
__all__.append("Piano")
Pickaxe = _make("pickaxe")
__all__.append("Pickaxe")
PictureInPicture = _make("picture-in-picture")
__all__.append("PictureInPicture")
PictureInPicture2 = _make("picture-in-picture-2")
__all__.append("PictureInPicture2")
PieChart = _make("pie-chart")
__all__.append("PieChart")
PiggyBank = _make("piggy-bank")
__all__.append("PiggyBank")
Pilcrow = _make("pilcrow")
__all__.append("Pilcrow")
PilcrowLeft = _make("pilcrow-left")
__all__.append("PilcrowLeft")
PilcrowRight = _make("pilcrow-right")
__all__.append("PilcrowRight")
PilcrowSquare = _make("pilcrow-square")
__all__.append("PilcrowSquare")
Pill = _make("pill")
__all__.append("Pill")
PillBottle = _make("pill-bottle")
__all__.append("PillBottle")
Pin = _make("pin")
__all__.append("Pin")
PinOff = _make("pin-off")
__all__.append("PinOff")
Pipette = _make("pipette")
__all__.append("Pipette")
Pizza = _make("pizza")
__all__.append("Pizza")
Plane = _make("plane")
__all__.append("Plane")
PlaneLanding = _make("plane-landing")
__all__.append("PlaneLanding")
PlaneOff = _make("plane-off")
__all__.append("PlaneOff")
PlaneTakeoff = _make("plane-takeoff")
__all__.append("PlaneTakeoff")
PlantPot = _make("plant-pot")
__all__.append("PlantPot")
Play = _make("play")
__all__.append("Play")
PlayCircle = _make("play-circle")
__all__.append("PlayCircle")
PlayOff = _make("play-off")
__all__.append("PlayOff")
PlayPause = _make("play-pause")
__all__.append("PlayPause")
PlaySquare = _make("play-square")
__all__.append("PlaySquare")
PlayingCard = _make("playing-card")
__all__.append("PlayingCard")
PlayingCards = _make("playing-cards")
__all__.append("PlayingCards")
PlayingCardsFan = _make("playing-cards-fan")
__all__.append("PlayingCardsFan")
Plug = _make("plug")
__all__.append("Plug")
Plug2 = _make("plug-2")
__all__.append("Plug2")
PlugZap = _make("plug-zap")
__all__.append("PlugZap")
PlugZap2 = _make("plug-zap-2")
__all__.append("PlugZap2")
Plus = _make("plus")
__all__.append("Plus")
PlusCircle = _make("plus-circle")
__all__.append("PlusCircle")
PlusSmall = _make("plus-small")
__all__.append("PlusSmall")
PlusSquare = _make("plus-square")
__all__.append("PlusSquare")
PocketKnife = _make("pocket-knife")
__all__.append("PocketKnife")
Podcast = _make("podcast")
__all__.append("Podcast")
Podium = _make("podium")
__all__.append("Podium")
Pointer = _make("pointer")
__all__.append("Pointer")
PointerOff = _make("pointer-off")
__all__.append("PointerOff")
Popcorn = _make("popcorn")
__all__.append("Popcorn")
Popsicle = _make("popsicle")
__all__.append("Popsicle")
PoundSterling = _make("pound-sterling")
__all__.append("PoundSterling")
Power = _make("power")
__all__.append("Power")
PowerCircle = _make("power-circle")
__all__.append("PowerCircle")
PowerOff = _make("power-off")
__all__.append("PowerOff")
PowerSquare = _make("power-square")
__all__.append("PowerSquare")
Presentation = _make("presentation")
__all__.append("Presentation")
PresentationChartBar = _make("presentation-chart-bar")
__all__.append("PresentationChartBar")
PresentationChartLine = _make("presentation-chart-line")
__all__.append("PresentationChartLine")
Printer = _make("printer")
__all__.append("Printer")
Printer3D = _make("printer-3-d")
__all__.append("Printer3D")
Printer3d = _make("printer-3d")
__all__.append("Printer3d")
PrinterCheck = _make("printer-check")
__all__.append("PrinterCheck")
PrinterX = _make("printer-x")
__all__.append("PrinterX")
Projector = _make("projector")
__all__.append("Projector")
Proportions = _make("proportions")
__all__.append("Proportions")
Puzzle = _make("puzzle")
__all__.append("Puzzle")
PuzzlePiece = _make("puzzle-piece")
__all__.append("PuzzlePiece")
Pyramid = _make("pyramid")
__all__.append("Pyramid")
QrCode = _make("qr-code")
__all__.append("QrCode")
QuestionMark = _make("question-mark")
__all__.append("QuestionMark")
QuestionMarkCircle = _make("question-mark-circle")
__all__.append("QuestionMarkCircle")
QueueList = _make("queue-list")
__all__.append("QueueList")
Quote = _make("quote")
__all__.append("Quote")
Rabbit = _make("rabbit")
__all__.append("Rabbit")
Radar = _make("radar")
__all__.append("Radar")
Radiation = _make("radiation")
__all__.append("Radiation")
Radical = _make("radical")
__all__.append("Radical")
Radio = _make("radio")
__all__.append("Radio")
RadioOff = _make("radio-off")
__all__.append("RadioOff")
RadioReceiver = _make("radio-receiver")
__all__.append("RadioReceiver")
RadioTower = _make("radio-tower")
__all__.append("RadioTower")
Radius = _make("radius")
__all__.append("Radius")
Rainbow = _make("rainbow")
__all__.append("Rainbow")
Rat = _make("rat")
__all__.append("Rat")
Ratio = _make("ratio")
__all__.append("Ratio")
Receipt = _make("receipt")
__all__.append("Receipt")
ReceiptCent = _make("receipt-cent")
__all__.append("ReceiptCent")
ReceiptEuro = _make("receipt-euro")
__all__.append("ReceiptEuro")
ReceiptIndianRupee = _make("receipt-indian-rupee")
__all__.append("ReceiptIndianRupee")
ReceiptJapaneseYen = _make("receipt-japanese-yen")
__all__.append("ReceiptJapaneseYen")
ReceiptPercent = _make("receipt-percent")
__all__.append("ReceiptPercent")
ReceiptPoundSterling = _make("receipt-pound-sterling")
__all__.append("ReceiptPoundSterling")
ReceiptRefund = _make("receipt-refund")
__all__.append("ReceiptRefund")
ReceiptRussianRuble = _make("receipt-russian-ruble")
__all__.append("ReceiptRussianRuble")
ReceiptSwissFranc = _make("receipt-swiss-franc")
__all__.append("ReceiptSwissFranc")
ReceiptText = _make("receipt-text")
__all__.append("ReceiptText")
ReceiptTurkishLira = _make("receipt-turkish-lira")
__all__.append("ReceiptTurkishLira")
RectangleCircle = _make("rectangle-circle")
__all__.append("RectangleCircle")
RectangleEllipsis = _make("rectangle-ellipsis")
__all__.append("RectangleEllipsis")
RectangleGoggles = _make("rectangle-goggles")
__all__.append("RectangleGoggles")
RectangleGroup = _make("rectangle-group")
__all__.append("RectangleGroup")
RectangleHorizontal = _make("rectangle-horizontal")
__all__.append("RectangleHorizontal")
RectangleHorizontalPlay = _make("rectangle-horizontal-play")
__all__.append("RectangleHorizontalPlay")
RectangleHorizontalPlus = _make("rectangle-horizontal-plus")
__all__.append("RectangleHorizontalPlus")
RectangleLandscapePlay = _make("rectangle-landscape-play")
__all__.append("RectangleLandscapePlay")
RectangleStack = _make("rectangle-stack")
__all__.append("RectangleStack")
RectangleVertical = _make("rectangle-vertical")
__all__.append("RectangleVertical")
RectangleVerticalArrowDown = _make("rectangle-vertical-arrow-down")
__all__.append("RectangleVerticalArrowDown")
Recycle = _make("recycle")
__all__.append("Recycle")
Redo = _make("redo")
__all__.append("Redo")
Redo2 = _make("redo-2")
__all__.append("Redo2")
RedoDot = _make("redo-dot")
__all__.append("RedoDot")
RefreshCcw = _make("refresh-ccw")
__all__.append("RefreshCcw")
RefreshCcwDot = _make("refresh-ccw-dot")
__all__.append("RefreshCcwDot")
RefreshCw = _make("refresh-cw")
__all__.append("RefreshCw")
RefreshCwOff = _make("refresh-cw-off")
__all__.append("RefreshCwOff")
Refrigerator = _make("refrigerator")
__all__.append("Refrigerator")
Regex = _make("regex")
__all__.append("Regex")
RemoveFormatting = _make("remove-formatting")
__all__.append("RemoveFormatting")
Repeat = _make("repeat")
__all__.append("Repeat")
Repeat1 = _make("repeat-1")
__all__.append("Repeat1")
Repeat2 = _make("repeat-2")
__all__.append("Repeat2")
RepeatOff = _make("repeat-off")
__all__.append("RepeatOff")
Replace = _make("replace")
__all__.append("Replace")
ReplaceAll = _make("replace-all")
__all__.append("ReplaceAll")
Reply = _make("reply")
__all__.append("Reply")
ReplyAll = _make("reply-all")
__all__.append("ReplyAll")
Rewind = _make("rewind")
__all__.append("Rewind")
Ribbon = _make("ribbon")
__all__.append("Ribbon")
Road = _make("road")
__all__.append("Road")
RobotArm = _make("robot-arm")
__all__.append("RobotArm")
RobotVacuum = _make("robot-vacuum")
__all__.append("RobotVacuum")
Rocket = _make("rocket")
__all__.append("Rocket")
RocketLaunch = _make("rocket-launch")
__all__.append("RocketLaunch")
RockingChair = _make("rocking-chair")
__all__.append("RockingChair")
RollerCoaster = _make("roller-coaster")
__all__.append("RollerCoaster")
Rose = _make("rose")
__all__.append("Rose")
Rotate3D = _make("rotate-3-d")
__all__.append("Rotate3D")
Rotate3d = _make("rotate-3d")
__all__.append("Rotate3d")
RotateCcw = _make("rotate-ccw")
__all__.append("RotateCcw")
RotateCcwClock = _make("rotate-ccw-clock")
__all__.append("RotateCcwClock")
RotateCcwKey = _make("rotate-ccw-key")
__all__.append("RotateCcwKey")
RotateCcwSquare = _make("rotate-ccw-square")
__all__.append("RotateCcwSquare")
RotateCw = _make("rotate-cw")
__all__.append("RotateCw")
RotateCwClock = _make("rotate-cw-clock")
__all__.append("RotateCwClock")
RotateCwFadingClock = _make("rotate-cw-fading-clock")
__all__.append("RotateCwFadingClock")
RotateCwSquare = _make("rotate-cw-square")
__all__.append("RotateCwSquare")
Route = _make("route")
__all__.append("Route")
RouteArrowRight = _make("route-arrow-right")
__all__.append("RouteArrowRight")
RouteOff = _make("route-off")
__all__.append("RouteOff")
Router = _make("router")
__all__.append("Router")
Rows = _make("rows")
__all__.append("Rows")
Rows2 = _make("rows-2")
__all__.append("Rows2")
Rows2PlusBottom = _make("rows-2-plus-bottom")
__all__.append("Rows2PlusBottom")
Rows2PlusTop = _make("rows-2-plus-top")
__all__.append("Rows2PlusTop")
Rows3 = _make("rows-3")
__all__.append("Rows3")
Rows4 = _make("rows-4")
__all__.append("Rows4")
Rss = _make("rss")
__all__.append("Rss")
RugbyBall = _make("rugby-ball")
__all__.append("RugbyBall")
Ruler = _make("ruler")
__all__.append("Ruler")
RulerDimensionLine = _make("ruler-dimension-line")
__all__.append("RulerDimensionLine")
RussianRuble = _make("russian-ruble")
__all__.append("RussianRuble")
Sailboat = _make("sailboat")
__all__.append("Sailboat")
Salad = _make("salad")
__all__.append("Salad")
Sandwich = _make("sandwich")
__all__.append("Sandwich")
Satellite = _make("satellite")
__all__.append("Satellite")
SatelliteDish = _make("satellite-dish")
__all__.append("SatelliteDish")
SaudiRiyal = _make("saudi-riyal")
__all__.append("SaudiRiyal")
Save = _make("save")
__all__.append("Save")
SaveAll = _make("save-all")
__all__.append("SaveAll")
SaveCheck = _make("save-check")
__all__.append("SaveCheck")
SaveOff = _make("save-off")
__all__.append("SaveOff")
SavePen = _make("save-pen")
__all__.append("SavePen")
SavePlus = _make("save-plus")
__all__.append("SavePlus")
Scale = _make("scale")
__all__.append("Scale")
Scale3D = _make("scale-3-d")
__all__.append("Scale3D")
Scale3d = _make("scale-3d")
__all__.append("Scale3d")
Scaling = _make("scaling")
__all__.append("Scaling")
Scan = _make("scan")
__all__.append("Scan")
ScanBarcode = _make("scan-barcode")
__all__.append("ScanBarcode")
ScanBox = _make("scan-box")
__all__.append("ScanBox")
ScanEye = _make("scan-eye")
__all__.append("ScanEye")
ScanFace = _make("scan-face")
__all__.append("ScanFace")
ScanHeart = _make("scan-heart")
__all__.append("ScanHeart")
ScanLine = _make("scan-line")
__all__.append("ScanLine")
ScanQrCode = _make("scan-qr-code")
__all__.append("ScanQrCode")
ScanSearch = _make("scan-search")
__all__.append("ScanSearch")
ScanSquare = _make("scan-square")
__all__.append("ScanSquare")
ScanText = _make("scan-text")
__all__.append("ScanText")
ScatterChart = _make("scatter-chart")
__all__.append("ScatterChart")
School = _make("school")
__all__.append("School")
School2 = _make("school-2")
__all__.append("School2")
Scissors = _make("scissors")
__all__.append("Scissors")
ScissorsLineDashed = _make("scissors-line-dashed")
__all__.append("ScissorsLineDashed")
ScissorsSquare = _make("scissors-square")
__all__.append("ScissorsSquare")
ScissorsSquareDashedBottom = _make("scissors-square-dashed-bottom")
__all__.append("ScissorsSquareDashedBottom")
Scooter = _make("scooter")
__all__.append("Scooter")
ScratchBlocks = _make("scratch-blocks")
__all__.append("ScratchBlocks")
ScreenShare = _make("screen-share")
__all__.append("ScreenShare")
ScreenShareOff = _make("screen-share-off")
__all__.append("ScreenShareOff")
Screw = _make("screw")
__all__.append("Screw")
Screwdriver = _make("screwdriver")
__all__.append("Screwdriver")
Scroll = _make("scroll")
__all__.append("Scroll")
ScrollText = _make("scroll-text")
__all__.append("ScrollText")
Search = _make("search")
__all__.append("Search")
SearchAlert = _make("search-alert")
__all__.append("SearchAlert")
SearchCheck = _make("search-check")
__all__.append("SearchCheck")
SearchCode = _make("search-code")
__all__.append("SearchCode")
SearchExclamationPoint = _make("search-exclamation-point")
__all__.append("SearchExclamationPoint")
SearchSlash = _make("search-slash")
__all__.append("SearchSlash")
SearchSparkles = _make("search-sparkles")
__all__.append("SearchSparkles")
SearchX = _make("search-x")
__all__.append("SearchX")
Section = _make("section")
__all__.append("Section")
Send = _make("send")
__all__.append("Send")
SendHorizonal = _make("send-horizonal")
__all__.append("SendHorizonal")
SendHorizontal = _make("send-horizontal")
__all__.append("SendHorizontal")
SendToBack = _make("send-to-back")
__all__.append("SendToBack")
SeparatorHorizontal = _make("separator-horizontal")
__all__.append("SeparatorHorizontal")
SeparatorVertical = _make("separator-vertical")
__all__.append("SeparatorVertical")
Server = _make("server")
__all__.append("Server")
ServerCog = _make("server-cog")
__all__.append("ServerCog")
ServerCrash = _make("server-crash")
__all__.append("ServerCrash")
ServerNas = _make("server-nas")
__all__.append("ServerNas")
ServerOff = _make("server-off")
__all__.append("ServerOff")
ServerPlus = _make("server-plus")
__all__.append("ServerPlus")
ServerStack = _make("server-stack")
__all__.append("ServerStack")
Settings = _make("settings")
__all__.append("Settings")
Settings2 = _make("settings-2")
__all__.append("Settings2")
Shapes = _make("shapes")
__all__.append("Shapes")
Share = _make("share")
__all__.append("Share")
Share2 = _make("share-2")
__all__.append("Share2")
Sheet = _make("sheet")
__all__.append("Sheet")
Shell = _make("shell")
__all__.append("Shell")
ShelvingUnit = _make("shelving-unit")
__all__.append("ShelvingUnit")
Shield = _make("shield")
__all__.append("Shield")
ShieldAlert = _make("shield-alert")
__all__.append("ShieldAlert")
ShieldBan = _make("shield-ban")
__all__.append("ShieldBan")
ShieldCheck = _make("shield-check")
__all__.append("ShieldCheck")
ShieldClose = _make("shield-close")
__all__.append("ShieldClose")
ShieldCog = _make("shield-cog")
__all__.append("ShieldCog")
ShieldCogCorner = _make("shield-cog-corner")
__all__.append("ShieldCogCorner")
ShieldEllipsis = _make("shield-ellipsis")
__all__.append("ShieldEllipsis")
ShieldExclamation = _make("shield-exclamation")
__all__.append("ShieldExclamation")
ShieldExclamationPoint = _make("shield-exclamation-point")
__all__.append("ShieldExclamationPoint")
ShieldHalf = _make("shield-half")
__all__.append("ShieldHalf")
ShieldHouse = _make("shield-house")
__all__.append("ShieldHouse")
ShieldKeyhole = _make("shield-keyhole")
__all__.append("ShieldKeyhole")
ShieldLock = _make("shield-lock")
__all__.append("ShieldLock")
ShieldMinus = _make("shield-minus")
__all__.append("ShieldMinus")
ShieldOff = _make("shield-off")
__all__.append("ShieldOff")
ShieldPlus = _make("shield-plus")
__all__.append("ShieldPlus")
ShieldQuestion = _make("shield-question")
__all__.append("ShieldQuestion")
ShieldQuestionMark = _make("shield-question-mark")
__all__.append("ShieldQuestionMark")
ShieldUser = _make("shield-user")
__all__.append("ShieldUser")
ShieldX = _make("shield-x")
__all__.append("ShieldX")
Ship = _make("ship")
__all__.append("Ship")
ShipCargo = _make("ship-cargo")
__all__.append("ShipCargo")
ShipWheel = _make("ship-wheel")
__all__.append("ShipWheel")
Shirt = _make("shirt")
__all__.append("Shirt")
ShoppingBag = _make("shopping-bag")
__all__.append("ShoppingBag")
ShoppingBasket = _make("shopping-basket")
__all__.append("ShoppingBasket")
ShoppingCart = _make("shopping-cart")
__all__.append("ShoppingCart")
ShoppingCartMinus = _make("shopping-cart-minus")
__all__.append("ShoppingCartMinus")
ShoppingCartPlus = _make("shopping-cart-plus")
__all__.append("ShoppingCartPlus")
Shovel = _make("shovel")
__all__.append("Shovel")
ShowerHead = _make("shower-head")
__all__.append("ShowerHead")
Shredder = _make("shredder")
__all__.append("Shredder")
Shrimp = _make("shrimp")
__all__.append("Shrimp")
ShrimpOff = _make("shrimp-off")
__all__.append("ShrimpOff")
Shrink = _make("shrink")
__all__.append("Shrink")
Shrub = _make("shrub")
__all__.append("Shrub")
Shuffle = _make("shuffle")
__all__.append("Shuffle")
Shuttlecock = _make("shuttlecock")
__all__.append("Shuttlecock")
Sidebar = _make("sidebar")
__all__.append("Sidebar")
SidebarClose = _make("sidebar-close")
__all__.append("SidebarClose")
SidebarOpen = _make("sidebar-open")
__all__.append("SidebarOpen")
Sigma = _make("sigma")
__all__.append("Sigma")
SigmaSquare = _make("sigma-square")
__all__.append("SigmaSquare")
Signal = _make("signal")
__all__.append("Signal")
SignalHigh = _make("signal-high")
__all__.append("SignalHigh")
SignalLow = _make("signal-low")
__all__.append("SignalLow")
SignalMedium = _make("signal-medium")
__all__.append("SignalMedium")
SignalSlash = _make("signal-slash")
__all__.append("SignalSlash")
SignalZero = _make("signal-zero")
__all__.append("SignalZero")
Signature = _make("signature")
__all__.append("Signature")
Signpost = _make("signpost")
__all__.append("Signpost")
SignpostBig = _make("signpost-big")
__all__.append("SignpostBig")
Siren = _make("siren")
__all__.append("Siren")
SirenOff = _make("siren-off")
__all__.append("SirenOff")
SixteenthNotes = _make("sixteenth-notes")
__all__.append("SixteenthNotes")
SkipBack = _make("skip-back")
__all__.append("SkipBack")
SkipForward = _make("skip-forward")
__all__.append("SkipForward")
Skull = _make("skull")
__all__.append("Skull")
Slash = _make("slash")
__all__.append("Slash")
SlashSquare = _make("slash-square")
__all__.append("SlashSquare")
Slice = _make("slice")
__all__.append("Slice")
Sliders = _make("sliders")
__all__.append("Sliders")
SlidersHorizontal = _make("sliders-horizontal")
__all__.append("SlidersHorizontal")
SlidersVertical = _make("sliders-vertical")
__all__.append("SlidersVertical")
Smartphone = _make("smartphone")
__all__.append("Smartphone")
SmartphoneCharging = _make("smartphone-charging")
__all__.append("SmartphoneCharging")
SmartphoneNfc = _make("smartphone-nfc")
__all__.append("SmartphoneNfc")
SmartphoneUserRound = _make("smartphone-user-round")
__all__.append("SmartphoneUserRound")
Smile = _make("smile")
__all__.append("Smile")
SmilePlus = _make("smile-plus")
__all__.append("SmilePlus")
Snail = _make("snail")
__all__.append("Snail")
Snowflake = _make("snowflake")
__all__.append("Snowflake")
SoapDispenserDroplet = _make("soap-dispenser-droplet")
__all__.append("SoapDispenserDroplet")
Sofa = _make("sofa")
__all__.append("Sofa")
SolarPanel = _make("solar-panel")
__all__.append("SolarPanel")
SortAsc = _make("sort-asc")
__all__.append("SortAsc")
SortDesc = _make("sort-desc")
__all__.append("SortDesc")
Soup = _make("soup")
__all__.append("Soup")
Space = _make("space")
__all__.append("Space")
Spade = _make("spade")
__all__.append("Spade")
Sparkle = _make("sparkle")
__all__.append("Sparkle")
Sparkles = _make("sparkles")
__all__.append("Sparkles")
Speaker = _make("speaker")
__all__.append("Speaker")
SpeakerWave = _make("speaker-wave")
__all__.append("SpeakerWave")
SpeakerXMark = _make("speaker-x-mark")
__all__.append("SpeakerXMark")
Speech = _make("speech")
__all__.append("Speech")
SpellCheck = _make("spell-check")
__all__.append("SpellCheck")
SpellCheck2 = _make("spell-check-2")
__all__.append("SpellCheck2")
Spline = _make("spline")
__all__.append("Spline")
SplinePointer = _make("spline-pointer")
__all__.append("SplinePointer")
Split = _make("split")
__all__.append("Split")
SplitSquareHorizontal = _make("split-square-horizontal")
__all__.append("SplitSquareHorizontal")
SplitSquareVertical = _make("split-square-vertical")
__all__.append("SplitSquareVertical")
Spool = _make("spool")
__all__.append("Spool")
SportShoe = _make("sport-shoe")
__all__.append("SportShoe")
Spotlight = _make("spotlight")
__all__.append("Spotlight")
SprayCan = _make("spray-can")
__all__.append("SprayCan")
Sprout = _make("sprout")
__all__.append("Sprout")
Square = _make("square")
__all__.append("Square")
Square2Stack = _make("square-2-stack")
__all__.append("Square2Stack")
Square3Stack3d = _make("square-3-stack-3d")
__all__.append("Square3Stack3d")
SquareActivity = _make("square-activity")
__all__.append("SquareActivity")
SquareArrowDown = _make("square-arrow-down")
__all__.append("SquareArrowDown")
SquareArrowDownEnter = _make("square-arrow-down-enter")
__all__.append("SquareArrowDownEnter")
SquareArrowDownExit = _make("square-arrow-down-exit")
__all__.append("SquareArrowDownExit")
SquareArrowDownLeft = _make("square-arrow-down-left")
__all__.append("SquareArrowDownLeft")
SquareArrowDownLeftEnter = _make("square-arrow-down-left-enter")
__all__.append("SquareArrowDownLeftEnter")
SquareArrowDownLeftExit = _make("square-arrow-down-left-exit")
__all__.append("SquareArrowDownLeftExit")
SquareArrowDownRight = _make("square-arrow-down-right")
__all__.append("SquareArrowDownRight")
SquareArrowDownRightEnter = _make("square-arrow-down-right-enter")
__all__.append("SquareArrowDownRightEnter")
SquareArrowDownRightExit = _make("square-arrow-down-right-exit")
__all__.append("SquareArrowDownRightExit")
SquareArrowLeft = _make("square-arrow-left")
__all__.append("SquareArrowLeft")
SquareArrowLeftEnter = _make("square-arrow-left-enter")
__all__.append("SquareArrowLeftEnter")
SquareArrowLeftExit = _make("square-arrow-left-exit")
__all__.append("SquareArrowLeftExit")
SquareArrowOutDownLeft = _make("square-arrow-out-down-left")
__all__.append("SquareArrowOutDownLeft")
SquareArrowOutDownRight = _make("square-arrow-out-down-right")
__all__.append("SquareArrowOutDownRight")
SquareArrowOutUpLeft = _make("square-arrow-out-up-left")
__all__.append("SquareArrowOutUpLeft")
SquareArrowOutUpRight = _make("square-arrow-out-up-right")
__all__.append("SquareArrowOutUpRight")
SquareArrowRight = _make("square-arrow-right")
__all__.append("SquareArrowRight")
SquareArrowRightEnter = _make("square-arrow-right-enter")
__all__.append("SquareArrowRightEnter")
SquareArrowRightExit = _make("square-arrow-right-exit")
__all__.append("SquareArrowRightExit")
SquareArrowUp = _make("square-arrow-up")
__all__.append("SquareArrowUp")
SquareArrowUpEnter = _make("square-arrow-up-enter")
__all__.append("SquareArrowUpEnter")
SquareArrowUpExit = _make("square-arrow-up-exit")
__all__.append("SquareArrowUpExit")
SquareArrowUpLeft = _make("square-arrow-up-left")
__all__.append("SquareArrowUpLeft")
SquareArrowUpLeftEnter = _make("square-arrow-up-left-enter")
__all__.append("SquareArrowUpLeftEnter")
SquareArrowUpLeftExit = _make("square-arrow-up-left-exit")
__all__.append("SquareArrowUpLeftExit")
SquareArrowUpRight = _make("square-arrow-up-right")
__all__.append("SquareArrowUpRight")
SquareArrowUpRightEnter = _make("square-arrow-up-right-enter")
__all__.append("SquareArrowUpRightEnter")
SquareArrowUpRightExit = _make("square-arrow-up-right-exit")
__all__.append("SquareArrowUpRightExit")
SquareAsterisk = _make("square-asterisk")
__all__.append("SquareAsterisk")
SquareAxisDashedHorizontal = _make("square-axis-dashed-horizontal")
__all__.append("SquareAxisDashedHorizontal")
SquareAxisDashedVertical = _make("square-axis-dashed-vertical")
__all__.append("SquareAxisDashedVertical")
SquareAxisHorizontal = _make("square-axis-horizontal")
__all__.append("SquareAxisHorizontal")
SquareAxisVertical = _make("square-axis-vertical")
__all__.append("SquareAxisVertical")
SquareBookmark = _make("square-bookmark")
__all__.append("SquareBookmark")
SquareBottomDashedScissors = _make("square-bottom-dashed-scissors")
__all__.append("SquareBottomDashedScissors")
SquareCenterlineDashedHorizontal = _make("square-centerline-dashed-horizontal")
__all__.append("SquareCenterlineDashedHorizontal")
SquareCenterlineDashedVertical = _make("square-centerline-dashed-vertical")
__all__.append("SquareCenterlineDashedVertical")
SquareChartGantt = _make("square-chart-gantt")
__all__.append("SquareChartGantt")
SquareCheck = _make("square-check")
__all__.append("SquareCheck")
SquareCheckBig = _make("square-check-big")
__all__.append("SquareCheckBig")
SquareChevronDown = _make("square-chevron-down")
__all__.append("SquareChevronDown")
SquareChevronLeft = _make("square-chevron-left")
__all__.append("SquareChevronLeft")
SquareChevronRight = _make("square-chevron-right")
__all__.append("SquareChevronRight")
SquareChevronUp = _make("square-chevron-up")
__all__.append("SquareChevronUp")
SquareChevronsDown = _make("square-chevrons-down")
__all__.append("SquareChevronsDown")
SquareChevronsLeft = _make("square-chevrons-left")
__all__.append("SquareChevronsLeft")
SquareChevronsRight = _make("square-chevrons-right")
__all__.append("SquareChevronsRight")
SquareChevronsUp = _make("square-chevrons-up")
__all__.append("SquareChevronsUp")
SquareCode = _make("square-code")
__all__.append("SquareCode")
SquareDashed = _make("square-dashed")
__all__.append("SquareDashed")
SquareDashedBottom = _make("square-dashed-bottom")
__all__.append("SquareDashedBottom")
SquareDashedBottomCode = _make("square-dashed-bottom-code")
__all__.append("SquareDashedBottomCode")
SquareDashedKanban = _make("square-dashed-kanban")
__all__.append("SquareDashedKanban")
SquareDashedMousePointer = _make("square-dashed-mouse-pointer")
__all__.append("SquareDashedMousePointer")
SquareDashedPlus = _make("square-dashed-plus")
__all__.append("SquareDashedPlus")
SquareDashedSearch = _make("square-dashed-search")
__all__.append("SquareDashedSearch")
SquareDashedText = _make("square-dashed-text")
__all__.append("SquareDashedText")
SquareDashedTopSolid = _make("square-dashed-top-solid")
__all__.append("SquareDashedTopSolid")
SquareDashedX = _make("square-dashed-x")
__all__.append("SquareDashedX")
SquareDashedXCorner = _make("square-dashed-x-corner")
__all__.append("SquareDashedXCorner")
SquareDimensions = _make("square-dimensions")
__all__.append("SquareDimensions")
SquareDivide = _make("square-divide")
__all__.append("SquareDivide")
SquareDot = _make("square-dot")
__all__.append("SquareDot")
SquareEqual = _make("square-equal")
__all__.append("SquareEqual")
SquareExclamationPoint = _make("square-exclamation-point")
__all__.append("SquareExclamationPoint")
SquareFunction = _make("square-function")
__all__.append("SquareFunction")
SquareGanttChart = _make("square-gantt-chart")
__all__.append("SquareGanttChart")
SquareKanban = _make("square-kanban")
__all__.append("SquareKanban")
SquareKanbanPlus = _make("square-kanban-plus")
__all__.append("SquareKanbanPlus")
SquareLetterA = _make("square-letter-a")
__all__.append("SquareLetterA")
SquareLetterB = _make("square-letter-b")
__all__.append("SquareLetterB")
SquareLetterC = _make("square-letter-c")
__all__.append("SquareLetterC")
SquareLetterD = _make("square-letter-d")
__all__.append("SquareLetterD")
SquareLetterE = _make("square-letter-e")
__all__.append("SquareLetterE")
SquareLetterF = _make("square-letter-f")
__all__.append("SquareLetterF")
SquareLetterG = _make("square-letter-g")
__all__.append("SquareLetterG")
SquareLetterH = _make("square-letter-h")
__all__.append("SquareLetterH")
SquareLetterI = _make("square-letter-i")
__all__.append("SquareLetterI")
SquareLetterJ = _make("square-letter-j")
__all__.append("SquareLetterJ")
SquareLetterK = _make("square-letter-k")
__all__.append("SquareLetterK")
SquareLetterL = _make("square-letter-l")
__all__.append("SquareLetterL")
SquareLetterM = _make("square-letter-m")
__all__.append("SquareLetterM")
SquareLetterN = _make("square-letter-n")
__all__.append("SquareLetterN")
SquareLetterO = _make("square-letter-o")
__all__.append("SquareLetterO")
SquareLetterP = _make("square-letter-p")
__all__.append("SquareLetterP")
SquareLetterPOff = _make("square-letter-p-off")
__all__.append("SquareLetterPOff")
SquareLetterQ = _make("square-letter-q")
__all__.append("SquareLetterQ")
SquareLetterR = _make("square-letter-r")
__all__.append("SquareLetterR")
SquareLetterS = _make("square-letter-s")
__all__.append("SquareLetterS")
SquareLetterT = _make("square-letter-t")
__all__.append("SquareLetterT")
SquareLetterU = _make("square-letter-u")
__all__.append("SquareLetterU")
SquareLetterV = _make("square-letter-v")
__all__.append("SquareLetterV")
SquareLetterW = _make("square-letter-w")
__all__.append("SquareLetterW")
SquareLetterX = _make("square-letter-x")
__all__.append("SquareLetterX")
SquareLetterY = _make("square-letter-y")
__all__.append("SquareLetterY")
SquareLetterZ = _make("square-letter-z")
__all__.append("SquareLetterZ")
SquareLibrary = _make("square-library")
__all__.append("SquareLibrary")
SquareList = _make("square-list")
__all__.append("SquareList")
SquareM = _make("square-m")
__all__.append("SquareM")
SquareMenu = _make("square-menu")
__all__.append("SquareMenu")
SquareMinus = _make("square-minus")
__all__.append("SquareMinus")
SquareMousePointer = _make("square-mouse-pointer")
__all__.append("SquareMousePointer")
SquareOff = _make("square-off")
__all__.append("SquareOff")
SquarePadding = _make("square-padding")
__all__.append("SquarePadding")
SquarePaddingBottom = _make("square-padding-bottom")
__all__.append("SquarePaddingBottom")
SquarePaddingHorizontal = _make("square-padding-horizontal")
__all__.append("SquarePaddingHorizontal")
SquarePaddingLeft = _make("square-padding-left")
__all__.append("SquarePaddingLeft")
SquarePaddingRight = _make("square-padding-right")
__all__.append("SquarePaddingRight")
SquarePaddingTop = _make("square-padding-top")
__all__.append("SquarePaddingTop")
SquarePaddingVertical = _make("square-padding-vertical")
__all__.append("SquarePaddingVertical")
SquareParking = _make("square-parking")
__all__.append("SquareParking")
SquareParkingOff = _make("square-parking-off")
__all__.append("SquareParkingOff")
SquarePause = _make("square-pause")
__all__.append("SquarePause")
SquarePen = _make("square-pen")
__all__.append("SquarePen")
SquarePercent = _make("square-percent")
__all__.append("SquarePercent")
SquarePi = _make("square-pi")
__all__.append("SquarePi")
SquarePilcrow = _make("square-pilcrow")
__all__.append("SquarePilcrow")
SquarePlay = _make("square-play")
__all__.append("SquarePlay")
SquarePlus = _make("square-plus")
__all__.append("SquarePlus")
SquarePlusCorner = _make("square-plus-corner")
__all__.append("SquarePlusCorner")
SquarePower = _make("square-power")
__all__.append("SquarePower")
SquareRadical = _make("square-radical")
__all__.append("SquareRadical")
SquareRoundCorner = _make("square-round-corner")
__all__.append("SquareRoundCorner")
SquareScissors = _make("square-scissors")
__all__.append("SquareScissors")
SquareSigma = _make("square-sigma")
__all__.append("SquareSigma")
SquareSlash = _make("square-slash")
__all__.append("SquareSlash")
SquareSparkles = _make("square-sparkles")
__all__.append("SquareSparkles")
SquareSplitHorizontal = _make("square-split-horizontal")
__all__.append("SquareSplitHorizontal")
SquareSplitVertical = _make("square-split-vertical")
__all__.append("SquareSplitVertical")
SquareSquare = _make("square-square")
__all__.append("SquareSquare")
SquareStack = _make("square-stack")
__all__.append("SquareStack")
SquareStar = _make("square-star")
__all__.append("SquareStar")
SquareStop = _make("square-stop")
__all__.append("SquareStop")
SquareTerminal = _make("square-terminal")
__all__.append("SquareTerminal")
SquareText = _make("square-text")
__all__.append("SquareText")
SquareTextAlignBottomCenter = _make("square-text-align-bottom-center")
__all__.append("SquareTextAlignBottomCenter")
SquareTextAlignBottomLeft = _make("square-text-align-bottom-left")
__all__.append("SquareTextAlignBottomLeft")
SquareTextAlignBottomRight = _make("square-text-align-bottom-right")
__all__.append("SquareTextAlignBottomRight")
SquareTextAlignMiddleCenter = _make("square-text-align-middle-center")
__all__.append("SquareTextAlignMiddleCenter")
SquareTextAlignMiddleLeft = _make("square-text-align-middle-left")
__all__.append("SquareTextAlignMiddleLeft")
SquareTextAlignMiddleRight = _make("square-text-align-middle-right")
__all__.append("SquareTextAlignMiddleRight")
SquareTextAlignTopCenter = _make("square-text-align-top-center")
__all__.append("SquareTextAlignTopCenter")
SquareTextAlignTopLeft = _make("square-text-align-top-left")
__all__.append("SquareTextAlignTopLeft")
SquareTextAlignTopRight = _make("square-text-align-top-right")
__all__.append("SquareTextAlignTopRight")
SquareUser = _make("square-user")
__all__.append("SquareUser")
SquareUserRound = _make("square-user-round")
__all__.append("SquareUserRound")
SquareX = _make("square-x")
__all__.append("SquareX")
Squares2x2 = _make("squares-2x2")
__all__.append("Squares2x2")
SquaresExclude = _make("squares-exclude")
__all__.append("SquaresExclude")
SquaresIntersect = _make("squares-intersect")
__all__.append("SquaresIntersect")
SquaresPlus = _make("squares-plus")
__all__.append("SquaresPlus")
SquaresSubtract = _make("squares-subtract")
__all__.append("SquaresSubtract")
SquaresUnite = _make("squares-unite")
__all__.append("SquaresUnite")
Squircle = _make("squircle")
__all__.append("Squircle")
SquircleDashed = _make("squircle-dashed")
__all__.append("SquircleDashed")
Squirrel = _make("squirrel")
__all__.append("Squirrel")
StairsArrowDownLeft = _make("stairs-arrow-down-left")
__all__.append("StairsArrowDownLeft")
StairsArrowUpRight = _make("stairs-arrow-up-right")
__all__.append("StairsArrowUpRight")
Stamp = _make("stamp")
__all__.append("Stamp")
Star = _make("star")
__all__.append("Star")
StarCheck = _make("star-check")
__all__.append("StarCheck")
StarHalf = _make("star-half")
__all__.append("StarHalf")
StarMinus = _make("star-minus")
__all__.append("StarMinus")
StarOff = _make("star-off")
__all__.append("StarOff")
StarPlus = _make("star-plus")
__all__.append("StarPlus")
StarX = _make("star-x")
__all__.append("StarX")
Stars = _make("stars")
__all__.append("Stars")
SteeringWheel = _make("steering-wheel")
__all__.append("SteeringWheel")
StepBack = _make("step-back")
__all__.append("StepBack")
StepForward = _make("step-forward")
__all__.append("StepForward")
Stethoscope = _make("stethoscope")
__all__.append("Stethoscope")
Sticker = _make("sticker")
__all__.append("Sticker")
StickyNote = _make("sticky-note")
__all__.append("StickyNote")
StickyNoteCheck = _make("sticky-note-check")
__all__.append("StickyNoteCheck")
StickyNoteMinus = _make("sticky-note-minus")
__all__.append("StickyNoteMinus")
StickyNoteOff = _make("sticky-note-off")
__all__.append("StickyNoteOff")
StickyNotePlus = _make("sticky-note-plus")
__all__.append("StickyNotePlus")
StickyNoteX = _make("sticky-note-x")
__all__.append("StickyNoteX")
StickyNotes = _make("sticky-notes")
__all__.append("StickyNotes")
Stone = _make("stone")
__all__.append("Stone")
Stop = _make("stop")
__all__.append("Stop")
StopCircle = _make("stop-circle")
__all__.append("StopCircle")
Store = _make("store")
__all__.append("Store")
StretchHorizontal = _make("stretch-horizontal")
__all__.append("StretchHorizontal")
StretchVertical = _make("stretch-vertical")
__all__.append("StretchVertical")
Strikethrough = _make("strikethrough")
__all__.append("Strikethrough")
StrokeLineCapButt = _make("stroke-line-cap-butt")
__all__.append("StrokeLineCapButt")
StrokeLineCapRound = _make("stroke-line-cap-round")
__all__.append("StrokeLineCapRound")
StrokeLineCapSquare = _make("stroke-line-cap-square")
__all__.append("StrokeLineCapSquare")
StrokeLineJoinBevel = _make("stroke-line-join-bevel")
__all__.append("StrokeLineJoinBevel")
StrokeLineJoinMiter = _make("stroke-line-join-miter")
__all__.append("StrokeLineJoinMiter")
StrokeLineJoinRound = _make("stroke-line-join-round")
__all__.append("StrokeLineJoinRound")
StrokeWidth = _make("stroke-width")
__all__.append("StrokeWidth")
Subscript = _make("subscript")
__all__.append("Subscript")
Subtitles = _make("subtitles")
__all__.append("Subtitles")
Summary = _make("summary")
__all__.append("Summary")
Sun = _make("sun")
__all__.append("Sun")
SunDim = _make("sun-dim")
__all__.append("SunDim")
SunMedium = _make("sun-medium")
__all__.append("SunMedium")
SunMoon = _make("sun-moon")
__all__.append("SunMoon")
SunSnow = _make("sun-snow")
__all__.append("SunSnow")
Sunrise = _make("sunrise")
__all__.append("Sunrise")
Sunset = _make("sunset")
__all__.append("Sunset")
Superscript = _make("superscript")
__all__.append("Superscript")
Swatch = _make("swatch")
__all__.append("Swatch")
SwatchBook = _make("swatch-book")
__all__.append("SwatchBook")
SwissFranc = _make("swiss-franc")
__all__.append("SwissFranc")
SwitchCamera = _make("switch-camera")
__all__.append("SwitchCamera")
Sword = _make("sword")
__all__.append("Sword")
Swords = _make("swords")
__all__.append("Swords")
Syringe = _make("syringe")
__all__.append("Syringe")
Table = _make("table")
__all__.append("Table")
Table2 = _make("table-2")
__all__.append("Table2")
TableCells = _make("table-cells")
__all__.append("TableCells")
TableCellsMerge = _make("table-cells-merge")
__all__.append("TableCellsMerge")
TableCellsSplit = _make("table-cells-split")
__all__.append("TableCellsSplit")
TableColumnsSplit = _make("table-columns-split")
__all__.append("TableColumnsSplit")
TableConfig = _make("table-config")
__all__.append("TableConfig")
TableOfContents = _make("table-of-contents")
__all__.append("TableOfContents")
TableProperties = _make("table-properties")
__all__.append("TableProperties")
TableRowsSplit = _make("table-rows-split")
__all__.append("TableRowsSplit")
TableTennis = _make("table-tennis")
__all__.append("TableTennis")
Tablet = _make("tablet")
__all__.append("Tablet")
TabletSmartphone = _make("tablet-smartphone")
__all__.append("TabletSmartphone")
Tablets = _make("tablets")
__all__.append("Tablets")
Tag = _make("tag")
__all__.append("Tag")
TagPlus = _make("tag-plus")
__all__.append("TagPlus")
TagX = _make("tag-x")
__all__.append("TagX")
Tags = _make("tags")
__all__.append("Tags")
Tally1 = _make("tally-1")
__all__.append("Tally1")
Tally2 = _make("tally-2")
__all__.append("Tally2")
Tally3 = _make("tally-3")
__all__.append("Tally3")
Tally4 = _make("tally-4")
__all__.append("Tally4")
Tally5 = _make("tally-5")
__all__.append("Tally5")
Tangent = _make("tangent")
__all__.append("Tangent")
Target = _make("target")
__all__.append("Target")
Telescope = _make("telescope")
__all__.append("Telescope")
TennisBall = _make("tennis-ball")
__all__.append("TennisBall")
Tent = _make("tent")
__all__.append("Tent")
TentTree = _make("tent-tree")
__all__.append("TentTree")
Terminal = _make("terminal")
__all__.append("Terminal")
TerminalSquare = _make("terminal-square")
__all__.append("TerminalSquare")
TestTube = _make("test-tube")
__all__.append("TestTube")
TestTube2 = _make("test-tube-2")
__all__.append("TestTube2")
TestTubeDiagonal = _make("test-tube-diagonal")
__all__.append("TestTubeDiagonal")
TestTubes = _make("test-tubes")
__all__.append("TestTubes")
Text = _make("text")
__all__.append("Text")
TextAlignCenter = _make("text-align-center")
__all__.append("TextAlignCenter")
TextAlignEnd = _make("text-align-end")
__all__.append("TextAlignEnd")
TextAlignJustify = _make("text-align-justify")
__all__.append("TextAlignJustify")
TextAlignJustifyCenter = _make("text-align-justify-center")
__all__.append("TextAlignJustifyCenter")
TextAlignJustifyEnd = _make("text-align-justify-end")
__all__.append("TextAlignJustifyEnd")
TextAlignJustifyStart = _make("text-align-justify-start")
__all__.append("TextAlignJustifyStart")
TextAlignStart = _make("text-align-start")
__all__.append("TextAlignStart")
TextCursor = _make("text-cursor")
__all__.append("TextCursor")
TextCursorInput = _make("text-cursor-input")
__all__.append("TextCursorInput")
TextInitial = _make("text-initial")
__all__.append("TextInitial")
TextPen = _make("text-pen")
__all__.append("TextPen")
TextQuote = _make("text-quote")
__all__.append("TextQuote")
TextSearch = _make("text-search")
__all__.append("TextSearch")
TextSelect = _make("text-select")
__all__.append("TextSelect")
TextSelection = _make("text-selection")
__all__.append("TextSelection")
TextWrap = _make("text-wrap")
__all__.append("TextWrap")
Theater = _make("theater")
__all__.append("Theater")
Thermometer = _make("thermometer")
__all__.append("Thermometer")
ThermometerSnowflake = _make("thermometer-snowflake")
__all__.append("ThermometerSnowflake")
ThermometerSun = _make("thermometer-sun")
__all__.append("ThermometerSun")
ThumbsDown = _make("thumbs-down")
__all__.append("ThumbsDown")
ThumbsUp = _make("thumbs-up")
__all__.append("ThumbsUp")
TicTacToe = _make("tic-tac-toe")
__all__.append("TicTacToe")
Ticket = _make("ticket")
__all__.append("Ticket")
TicketCheck = _make("ticket-check")
__all__.append("TicketCheck")
TicketMinus = _make("ticket-minus")
__all__.append("TicketMinus")
TicketPercent = _make("ticket-percent")
__all__.append("TicketPercent")
TicketPlus = _make("ticket-plus")
__all__.append("TicketPlus")
TicketSlash = _make("ticket-slash")
__all__.append("TicketSlash")
TicketX = _make("ticket-x")
__all__.append("TicketX")
Tickets = _make("tickets")
__all__.append("Tickets")
TicketsPlane = _make("tickets-plane")
__all__.append("TicketsPlane")
Timeline = _make("timeline")
__all__.append("Timeline")
Timer = _make("timer")
__all__.append("Timer")
TimerOff = _make("timer-off")
__all__.append("TimerOff")
TimerReset = _make("timer-reset")
__all__.append("TimerReset")
ToggleLeft = _make("toggle-left")
__all__.append("ToggleLeft")
ToggleRight = _make("toggle-right")
__all__.append("ToggleRight")
Toilet = _make("toilet")
__all__.append("Toilet")
Tombstone = _make("tombstone")
__all__.append("Tombstone")
ToolCase = _make("tool-case")
__all__.append("ToolCase")
Toolbox = _make("toolbox")
__all__.append("Toolbox")
Toothbrush = _make("toothbrush")
__all__.append("Toothbrush")
ToothbrushSparkles = _make("toothbrush-sparkles")
__all__.append("ToothbrushSparkles")
Tornado = _make("tornado")
__all__.append("Tornado")
Torus = _make("torus")
__all__.append("Torus")
Touchpad = _make("touchpad")
__all__.append("Touchpad")
TouchpadOff = _make("touchpad-off")
__all__.append("TouchpadOff")
TowelRack = _make("towel-rack")
__all__.append("TowelRack")
TowerControl = _make("tower-control")
__all__.append("TowerControl")
ToyBrick = _make("toy-brick")
__all__.append("ToyBrick")
Tractor = _make("tractor")
__all__.append("Tractor")
TrafficCone = _make("traffic-cone")
__all__.append("TrafficCone")
Trailer = _make("trailer")
__all__.append("Trailer")
Train = _make("train")
__all__.append("Train")
TrainFront = _make("train-front")
__all__.append("TrainFront")
TrainFrontTunnel = _make("train-front-tunnel")
__all__.append("TrainFrontTunnel")
TrainHighSpeed = _make("train-high-speed")
__all__.append("TrainHighSpeed")
TrainTrack = _make("train-track")
__all__.append("TrainTrack")
TramFront = _make("tram-front")
__all__.append("TramFront")
Transgender = _make("transgender")
__all__.append("Transgender")
Trash = _make("trash")
__all__.append("Trash")
Trash2 = _make("trash-2")
__all__.append("Trash2")
TrashLeaf = _make("trash-leaf")
__all__.append("TrashLeaf")
TrashOff = _make("trash-off")
__all__.append("TrashOff")
TreeDeciduous = _make("tree-deciduous")
__all__.append("TreeDeciduous")
TreePalm = _make("tree-palm")
__all__.append("TreePalm")
TreePine = _make("tree-pine")
__all__.append("TreePine")
Trees = _make("trees")
__all__.append("Trees")
TrendingDown = _make("trending-down")
__all__.append("TrendingDown")
TrendingUp = _make("trending-up")
__all__.append("TrendingUp")
TrendingUpDown = _make("trending-up-down")
__all__.append("TrendingUpDown")
Triangle = _make("triangle")
__all__.append("Triangle")
TriangleAlert = _make("triangle-alert")
__all__.append("TriangleAlert")
TriangleDashed = _make("triangle-dashed")
__all__.append("TriangleDashed")
TriangleExclamationPoint = _make("triangle-exclamation-point")
__all__.append("TriangleExclamationPoint")
TriangleRight = _make("triangle-right")
__all__.append("TriangleRight")
TrianglesCenterlineDashedHorizontal = _make("triangles-centerline-dashed-horizontal")
__all__.append("TrianglesCenterlineDashedHorizontal")
TrianglesCenterlineDashedVertical = _make("triangles-centerline-dashed-vertical")
__all__.append("TrianglesCenterlineDashedVertical")
Trophy = _make("trophy")
__all__.append("Trophy")
Truck = _make("truck")
__all__.append("Truck")
TruckElectric = _make("truck-electric")
__all__.append("TruckElectric")
TubeLotion = _make("tube-lotion")
__all__.append("TubeLotion")
TurkishLira = _make("turkish-lira")
__all__.append("TurkishLira")
Turntable = _make("turntable")
__all__.append("Turntable")
Turtle = _make("turtle")
__all__.append("Turtle")
Tv = _make("tv")
__all__.append("Tv")
Tv2 = _make("tv-2")
__all__.append("Tv2")
TvMinimal = _make("tv-minimal")
__all__.append("TvMinimal")
TvMinimalPlay = _make("tv-minimal-play")
__all__.append("TvMinimalPlay")
Type = _make("type")
__all__.append("Type")
TypeOutline = _make("type-outline")
__all__.append("TypeOutline")
Umbrella = _make("umbrella")
__all__.append("Umbrella")
UmbrellaOff = _make("umbrella-off")
__all__.append("UmbrellaOff")
Underline = _make("underline")
__all__.append("Underline")
Undo = _make("undo")
__all__.append("Undo")
Undo2 = _make("undo-2")
__all__.append("Undo2")
UndoDot = _make("undo-dot")
__all__.append("UndoDot")
UnfoldHorizontal = _make("unfold-horizontal")
__all__.append("UnfoldHorizontal")
UnfoldVertical = _make("unfold-vertical")
__all__.append("UnfoldVertical")
Ungroup = _make("ungroup")
__all__.append("Ungroup")
University = _make("university")
__all__.append("University")
Unlink = _make("unlink")
__all__.append("Unlink")
Unlink2 = _make("unlink-2")
__all__.append("Unlink2")
Unlock = _make("unlock")
__all__.append("Unlock")
UnlockKeyhole = _make("unlock-keyhole")
__all__.append("UnlockKeyhole")
Unplug = _make("unplug")
__all__.append("Unplug")
Upload = _make("upload")
__all__.append("Upload")
UploadCloud = _make("upload-cloud")
__all__.append("UploadCloud")
Usb = _make("usb")
__all__.append("Usb")
UsbCPort = _make("usb-c-port")
__all__.append("UsbCPort")
User = _make("user")
__all__.append("User")
User2 = _make("user-2")
__all__.append("User2")
UserCheck = _make("user-check")
__all__.append("UserCheck")
UserCheck2 = _make("user-check-2")
__all__.append("UserCheck2")
UserCircle = _make("user-circle")
__all__.append("UserCircle")
UserCircle2 = _make("user-circle-2")
__all__.append("UserCircle2")
UserCog = _make("user-cog")
__all__.append("UserCog")
UserCog2 = _make("user-cog-2")
__all__.append("UserCog2")
UserExclamationPoint = _make("user-exclamation-point")
__all__.append("UserExclamationPoint")
UserGroup = _make("user-group")
__all__.append("UserGroup")
UserKey = _make("user-key")
__all__.append("UserKey")
UserLock = _make("user-lock")
__all__.append("UserLock")
UserMinus = _make("user-minus")
__all__.append("UserMinus")
UserMinus2 = _make("user-minus-2")
__all__.append("UserMinus2")
UserPen = _make("user-pen")
__all__.append("UserPen")
UserPlus = _make("user-plus")
__all__.append("UserPlus")
UserPlus2 = _make("user-plus-2")
__all__.append("UserPlus2")
UserRound = _make("user-round")
__all__.append("UserRound")
UserRoundArrowLeft = _make("user-round-arrow-left")
__all__.append("UserRoundArrowLeft")
UserRoundCheck = _make("user-round-check")
__all__.append("UserRoundCheck")
UserRoundClock = _make("user-round-clock")
__all__.append("UserRoundClock")
UserRoundCog = _make("user-round-cog")
__all__.append("UserRoundCog")
UserRoundExclamationPoint = _make("user-round-exclamation-point")
__all__.append("UserRoundExclamationPoint")
UserRoundGroup = _make("user-round-group")
__all__.append("UserRoundGroup")
UserRoundKey = _make("user-round-key")
__all__.append("UserRoundKey")
UserRoundMinus = _make("user-round-minus")
__all__.append("UserRoundMinus")
UserRoundPen = _make("user-round-pen")
__all__.append("UserRoundPen")
UserRoundPlus = _make("user-round-plus")
__all__.append("UserRoundPlus")
UserRoundSearch = _make("user-round-search")
__all__.append("UserRoundSearch")
UserRoundShield = _make("user-round-shield")
__all__.append("UserRoundShield")
UserRoundStar = _make("user-round-star")
__all__.append("UserRoundStar")
UserRoundStethoscope = _make("user-round-stethoscope")
__all__.append("UserRoundStethoscope")
UserRoundX = _make("user-round-x")
__all__.append("UserRoundX")
UserSearch = _make("user-search")
__all__.append("UserSearch")
UserShield = _make("user-shield")
__all__.append("UserShield")
UserSquare = _make("user-square")
__all__.append("UserSquare")
UserSquare2 = _make("user-square-2")
__all__.append("UserSquare2")
UserStar = _make("user-star")
__all__.append("UserStar")
UserX = _make("user-x")
__all__.append("UserX")
UserX2 = _make("user-x-2")
__all__.append("UserX2")
Users = _make("users")
__all__.append("Users")
Users2 = _make("users-2")
__all__.append("Users2")
UsersCollaboration = _make("users-collaboration")
__all__.append("UsersCollaboration")
UsersRound = _make("users-round")
__all__.append("UsersRound")
UsersRoundCollaboration = _make("users-round-collaboration")
__all__.append("UsersRoundCollaboration")
Utensils = _make("utensils")
__all__.append("Utensils")
UtensilsCrossed = _make("utensils-crossed")
__all__.append("UtensilsCrossed")
UtilityPole = _make("utility-pole")
__all__.append("UtilityPole")
Van = _make("van")
__all__.append("Van")
Variable = _make("variable")
__all__.append("Variable")
Vault = _make("vault")
__all__.append("Vault")
VectorPolygon = _make("vector-polygon")
__all__.append("VectorPolygon")
VectorSquare = _make("vector-square")
__all__.append("VectorSquare")
Vegan = _make("vegan")
__all__.append("Vegan")
VenetianMask = _make("venetian-mask")
__all__.append("VenetianMask")
Venus = _make("venus")
__all__.append("Venus")
VenusAndMars = _make("venus-and-mars")
__all__.append("VenusAndMars")
Verified = _make("verified")
__all__.append("Verified")
Vibrate = _make("vibrate")
__all__.append("Vibrate")
VibrateOff = _make("vibrate-off")
__all__.append("VibrateOff")
Video = _make("video")
__all__.append("Video")
VideoCamera = _make("video-camera")
__all__.append("VideoCamera")
VideoCameraSlash = _make("video-camera-slash")
__all__.append("VideoCameraSlash")
VideoOff = _make("video-off")
__all__.append("VideoOff")
Videotape = _make("videotape")
__all__.append("Videotape")
View = _make("view")
__all__.append("View")
ViewColumns = _make("view-columns")
__all__.append("ViewColumns")
ViewfinderCircle = _make("viewfinder-circle")
__all__.append("ViewfinderCircle")
Virus = _make("virus")
__all__.append("Virus")
VirusOff = _make("virus-off")
__all__.append("VirusOff")
Voicemail = _make("voicemail")
__all__.append("Voicemail")
Volcano = _make("volcano")
__all__.append("Volcano")
Volleyball = _make("volleyball")
__all__.append("Volleyball")
Volume = _make("volume")
__all__.append("Volume")
Volume1 = _make("volume-1")
__all__.append("Volume1")
Volume2 = _make("volume-2")
__all__.append("Volume2")
VolumeOff = _make("volume-off")
__all__.append("VolumeOff")
VolumeX = _make("volume-x")
__all__.append("VolumeX")
Vote = _make("vote")
__all__.append("Vote")
Wallet = _make("wallet")
__all__.append("Wallet")
Wallet2 = _make("wallet-2")
__all__.append("Wallet2")
WalletCards = _make("wallet-cards")
__all__.append("WalletCards")
WalletMinimal = _make("wallet-minimal")
__all__.append("WalletMinimal")
Wallpaper = _make("wallpaper")
__all__.append("Wallpaper")
Wand = _make("wand")
__all__.append("Wand")
Wand2 = _make("wand-2")
__all__.append("Wand2")
WandSparkles = _make("wand-sparkles")
__all__.append("WandSparkles")
Warehouse = _make("warehouse")
__all__.append("Warehouse")
WarehouseWaves = _make("warehouse-waves")
__all__.append("WarehouseWaves")
WashingMachine = _make("washing-machine")
__all__.append("WashingMachine")
Watch = _make("watch")
__all__.append("Watch")
Waves = _make("waves")
__all__.append("Waves")
WavesArrowDown = _make("waves-arrow-down")
__all__.append("WavesArrowDown")
WavesArrowUp = _make("waves-arrow-up")
__all__.append("WavesArrowUp")
WavesHorizontal = _make("waves-horizontal")
__all__.append("WavesHorizontal")
WavesLadder = _make("waves-ladder")
__all__.append("WavesLadder")
WavesVertical = _make("waves-vertical")
__all__.append("WavesVertical")
Waypoints = _make("waypoints")
__all__.append("Waypoints")
Webcam = _make("webcam")
__all__.append("Webcam")
WebcamOff = _make("webcam-off")
__all__.append("WebcamOff")
Webhook = _make("webhook")
__all__.append("Webhook")
WebhookOff = _make("webhook-off")
__all__.append("WebhookOff")
Weight = _make("weight")
__all__.append("Weight")
WeightTilde = _make("weight-tilde")
__all__.append("WeightTilde")
Wheat = _make("wheat")
__all__.append("Wheat")
WheatOff = _make("wheat-off")
__all__.append("WheatOff")
Whistle = _make("whistle")
__all__.append("Whistle")
WholeWord = _make("whole-word")
__all__.append("WholeWord")
Wifi = _make("wifi")
__all__.append("Wifi")
WifiCog = _make("wifi-cog")
__all__.append("WifiCog")
WifiHigh = _make("wifi-high")
__all__.append("WifiHigh")
WifiLock = _make("wifi-lock")
__all__.append("WifiLock")
WifiLow = _make("wifi-low")
__all__.append("WifiLow")
WifiOff = _make("wifi-off")
__all__.append("WifiOff")
WifiPen = _make("wifi-pen")
__all__.append("WifiPen")
WifiSync = _make("wifi-sync")
__all__.append("WifiSync")
WifiZero = _make("wifi-zero")
__all__.append("WifiZero")
Wind = _make("wind")
__all__.append("Wind")
WindArrowDown = _make("wind-arrow-down")
__all__.append("WindArrowDown")
WindArrowUp = _make("wind-arrow-up")
__all__.append("WindArrowUp")
Window = _make("window")
__all__.append("Window")
Wine = _make("wine")
__all__.append("Wine")
WineOff = _make("wine-off")
__all__.append("WineOff")
Workflow = _make("workflow")
__all__.append("Workflow")
Worm = _make("worm")
__all__.append("Worm")
WrapText = _make("wrap-text")
__all__.append("WrapText")
Wrench = _make("wrench")
__all__.append("Wrench")
WrenchOff = _make("wrench-off")
__all__.append("WrenchOff")
WrenchScrewdriver = _make("wrench-screwdriver")
__all__.append("WrenchScrewdriver")
X = _make("x")
__all__.append("X")
XCircle = _make("x-circle")
__all__.append("XCircle")
XLineTop = _make("x-line-top")
__all__.append("XLineTop")
XMark = _make("x-mark")
__all__.append("XMark")
XOctagon = _make("x-octagon")
__all__.append("XOctagon")
XSquare = _make("x-square")
__all__.append("XSquare")
Zap = _make("zap")
__all__.append("Zap")
ZapOff = _make("zap-off")
__all__.append("ZapOff")
ZodiacAquarius = _make("zodiac-aquarius")
__all__.append("ZodiacAquarius")
ZodiacAries = _make("zodiac-aries")
__all__.append("ZodiacAries")
ZodiacCancer = _make("zodiac-cancer")
__all__.append("ZodiacCancer")
ZodiacCapricorn = _make("zodiac-capricorn")
__all__.append("ZodiacCapricorn")
ZodiacGemini = _make("zodiac-gemini")
__all__.append("ZodiacGemini")
ZodiacLeo = _make("zodiac-leo")
__all__.append("ZodiacLeo")
ZodiacLibra = _make("zodiac-libra")
__all__.append("ZodiacLibra")
ZodiacOphiuchus = _make("zodiac-ophiuchus")
__all__.append("ZodiacOphiuchus")
ZodiacPisces = _make("zodiac-pisces")
__all__.append("ZodiacPisces")
ZodiacSagittarius = _make("zodiac-sagittarius")
__all__.append("ZodiacSagittarius")
ZodiacScorpio = _make("zodiac-scorpio")
__all__.append("ZodiacScorpio")
ZodiacTaurus = _make("zodiac-taurus")
__all__.append("ZodiacTaurus")
ZodiacVirgo = _make("zodiac-virgo")
__all__.append("ZodiacVirgo")
ZoomIn = _make("zoom-in")
__all__.append("ZoomIn")
ZoomOut = _make("zoom-out")
__all__.append("ZoomOut")
