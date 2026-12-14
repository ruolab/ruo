"""The Tailwind color palette, in hex and oklch.

Hex is the default (and the fallback); ``TailwindEnvironment(colorFormat="oklch")``
uses the oklch declaration when one exists, like Tailwind v4.
"""

from __future__ import annotations

__all__ = ["COLORS", "OKLCH_COLORS"]

_HEX: dict[str, dict[str, str]] = {
    "slate": {
        "50": "#F8FAFC",
        "100": "#F1F5F9",
        "200": "#E2E8F0",
        "300": "#CBD5E1",
        "400": "#94A3B8",
        "500": "#64748B",
        "600": "#475569",
        "700": "#334155",
        "800": "#1E293B",
        "900": "#0F172A",
        "950": "#020617",
    },
    "gray": {
        "50": "#F9FAFB",
        "100": "#F3F4F6",
        "200": "#E5E7EB",
        "300": "#D1D5DB",
        "400": "#9CA3AF",
        "500": "#6B7280",
        "600": "#4B5563",
        "700": "#374151",
        "800": "#1F2937",
        "900": "#111827",
        "950": "#030712",
    },
    "red": {
        "50": "#FEF2F2",
        "100": "#FEE2E2",
        "200": "#FECACA",
        "300": "#FCA5A5",
        "400": "#F87171",
        "500": "#EF4444",
        "600": "#DC2626",
        "700": "#B91C1C",
        "800": "#991B1B",
        "900": "#7F1D1D",
        "950": "#450A0A",
    },
    "orange": {
        "500": "#F97316",
    },
    "amber": {
        "500": "#F59E0B",
    },
    "yellow": {
        "500": "#EAB308",
    },
    "lime": {
        "500": "#84CC16",
    },
    "green": {
        "50": "#F0FDF4",
        "100": "#DCFCE7",
        "200": "#BBF7D0",
        "300": "#86EFAC",
        "400": "#4ADE80",
        "500": "#22C55E",
        "600": "#16A34A",
        "700": "#15803D",
        "800": "#166534",
        "900": "#14532D",
        "950": "#052E16",
    },
    "emerald": {
        "500": "#10B981",
    },
    "teal": {
        "500": "#14B8A6",
    },
    "cyan": {
        "500": "#06B6D4",
    },
    "sky": {
        "500": "#0EA5E9",
    },
    "blue": {
        "50": "#EFF6FF",
        "100": "#DBEAFE",
        "200": "#BFDBFE",
        "300": "#93C5FD",
        "400": "#60A5FA",
        "500": "#3B82F6",
        "600": "#2563EB",
        "700": "#1D4ED8",
        "800": "#1E40AF",
        "900": "#1E3A8A",
        "950": "#172554",
    },
    "indigo": {
        "500": "#6366F1",
    },
    "violet": {
        "500": "#8B5CF6",
    },
    "purple": {
        "500": "#A855F7",
    },
    "fuchsia": {
        "500": "#D946EF",
    },
    "pink": {
        "500": "#EC4899",
    },
    "rose": {
        "500": "#F43F5E",
    },
}

COLORS: dict[str, str] = {
    f"{family}-{shade}": value for family, shades in _HEX.items() for shade, value in shades.items()
}
COLORS.update(
    {
        "white": "#FFFFFF",
        "black": "#000000",
        "transparent": "transparent",
        "current": "currentColor",
    }
)

# Only the oklch values Tailwind v4 declares (the rest fall back to hex).
OKLCH_COLORS: dict[str, str] = {
    "red-500": "oklch(63.7% 0.237 25.331)",
    "blue-500": "oklch(62.3% 0.214 259.815)",
    "slate-900": "oklch(20.8% 0.042 265.755)",
    "white": "#fff",
    "black": "#000",
}
