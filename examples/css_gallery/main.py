"""Gallery of the CSS features Ruo supports today.

Run it with:

    uv run python examples/css_gallery/main.py
"""

from __future__ import annotations

from ruo import Element, Text, TextInput, View, useState
from ruo.element import el
from ruo.style import Style
from ruo_skia import run

PAGE = Style(
    padding=24,
    gap=20,
    backgroundColor="#09090B",
    color="#FAFAFA",
)
SECTION = Style(gap=10)
TITLE = Style(fontSize=18, fontWeight="bold")
CAPTION = Style(fontSize=12, color="#A1A1AA")
CARD = Style(
    padding=14,
    gap=10,
    backgroundColor="#111113",
    borderWidth=1,
    borderColor="#27272A",
    borderRadius=10,
)
ROW = Style(flexDirection="row", gap=8, alignItems="center")
SWATCH = Style(width=44, height=44, borderRadius=8, backgroundColor="#3F3F46")


def Chip(label: str) -> Element:
    hovered, setHovered = useState(False)
    return View(
        onHover=setHovered,
        style=Style(
            paddingHorizontal=12,
            paddingVertical=6,
            borderRadius=999,
            backgroundColor="#FAFAFA" if hovered else "#27272A",
            color="#09090B" if hovered else "#FAFAFA",
            transitionDuration=150,
        ),
        children=[Text(children=[label])],
    )


def AnimatedButton(label: str) -> Element:
    hovered, setHovered = useState(False)
    pressed, setPressed = useState(False)
    return View(
        onHover=setHovered,
        onPress=lambda: setPressed(not pressed),
        style=Style(
            paddingHorizontal=16,
            paddingVertical=8,
            borderRadius=8,
            backgroundColor="#FAFAFA" if hovered else ("#E4E4E7" if pressed else "#18181B"),
            color="#09090B" if hovered else "#FAFAFA",
            borderWidth=1,
            borderColor="#3F3F46",
            transitionDuration=120,
            transitionProperty="background-color, color, border-color",
        ),
        children=[Text(children=[label])],
    )


def TextInputDemo() -> Element:
    value, setValue = useState("")
    return View(
        style=Style(gap=6),
        children=[
            TextInput(
                placeholder="type here (caret, accents, arrows...)",
                value=value,
                onChange=setValue,
                style=Style(
                    padding=10,
                    borderRadius=8,
                    backgroundColor="#18181B",
                    color="#FAFAFA",
                    borderWidth=1,
                    borderColor="#3F3F46",
                ),
            ),
            Text(children=[f"value: {value!r}"], style=Style(color="#A1A1AA", fontSize=12)),
        ],
    )


def Gallery() -> Element:
    return View(
        style=PAGE,
        children=[
            Text(children=["Ruo CSS gallery"], style=Style(fontSize=26, fontWeight="bold")),
            Text(
                children=["What the engine applies today - hover the chips to see transitions."],
                style=CAPTION,
            ),
            # Box model + inheritance
            View(
                style=SECTION,
                children=[
                    Text(children=["Box model & inheritance"], style=TITLE),
                    View(
                        style=CARD,
                        children=[
                            View(
                                style=Style(
                                    padding=12,
                                    margin=6,
                                    borderWidth=2,
                                    borderColor="#FAFAFA",
                                    borderRadius=8,
                                    backgroundColor="#18181B",
                                    color="#FBBF24",
                                    fontSize=18,
                                ),
                                children=[
                                    Text(children=["parent color and size"]),
                                    View(
                                        children=[
                                            Text(children=["child inherits both"]),
                                            Text(
                                                children=["child overrides"],
                                                style=Style(color="#4ADE80", fontSize=12),
                                            ),
                                        ]
                                    ),
                                ],
                            )
                        ],
                    ),
                ],
            ),
            # Flex
            View(
                style=SECTION,
                children=[
                    Text(children=["Flexbox: row, wrap, alignment"], style=TITLE),
                    View(
                        style=CARD,
                        children=[
                            View(
                                style=Style(
                                    flexDirection="row",
                                    flexWrap="wrap",
                                    gap=8,
                                ),
                                children=[el(Chip, label=f"chip {index}") for index in range(6)],
                            ),
                            View(
                                style=Style(
                                    height=72,
                                    flexDirection="row",
                                    alignItems="center",
                                    justifyContent="space-between",
                                    padding=8,
                                    backgroundColor="#18181B",
                                    borderRadius=8,
                                ),
                                children=[
                                    Text(children=["space-between"]),
                                    Text(children=["center"]),
                                    Text(children=["end"]),
                                ],
                            ),
                        ],
                    ),
                ],
            ),
            # Grid
            View(
                style=SECTION,
                children=[
                    Text(children=["Grid: place-items / place-content"], style=TITLE),
                    View(
                        style=Style(
                            display="grid",
                            gridTemplateColumns="1fr 1fr 1fr",
                            height=140,
                            gap=8,
                            placeItems="center",
                            placeContent="center",
                            backgroundColor="#111113",
                            borderRadius=10,
                            padding=8,
                        ),
                        children=[
                            View(style=Style(width=30, height=30, backgroundColor="#F87171")),
                            View(style=Style(width=30, height=30, backgroundColor="#FBBF24")),
                            View(style=Style(width=30, height=30, backgroundColor="#4ADE80")),
                            View(style=Style(width=30, height=30, backgroundColor="#60A5FA")),
                            View(style=Style(width=30, height=30, backgroundColor="#A78BFA")),
                            View(style=Style(width=30, height=30, backgroundColor="#F472B6")),
                        ],
                    ),
                ],
            ),
            # Text
            View(
                style=SECTION,
                children=[
                    Text(children=["Text"], style=TITLE),
                    View(
                        style=CARD,
                        children=[
                            Text(
                                children=["centered, uppercase, underlined"],
                                style=Style(
                                    textAlign="center",
                                    textTransform="uppercase",
                                    textDecorationLine="underline",
                                ),
                            ),
                            Text(
                                children=["ellipsis: " + "a very long line that cannot fit " * 2],
                                style=Style(
                                    whiteSpace="nowrap",
                                    textOverflow="ellipsis",
                                    overflow="hidden",
                                ),
                            ),
                            Text(
                                children=["pre keeps   spaces\nand line breaks"],
                                style=Style(whiteSpace="pre", color="#A1A1AA"),
                            ),
                            Text(
                                children=["right aligned"],
                                style=Style(textAlign="right"),
                            ),
                        ],
                    ),
                ],
            ),
            # Overflow
            View(
                style=SECTION,
                children=[
                    Text(children=["Overflow: hidden, per axis"], style=TITLE),
                    View(
                        style=ROW,
                        children=[
                            View(
                                style=Style(
                                    width=90,
                                    height=45,
                                    overflow="hidden",
                                    backgroundColor="#18181B",
                                    borderRadius=6,
                                ),
                                children=[
                                    View(
                                        style=Style(
                                            width=160,
                                            height=80,
                                            backgroundColor="#F87171",
                                        )
                                    )
                                ],
                            ),
                            View(
                                style=Style(
                                    width=90,
                                    height=45,
                                    overflowX="hidden",
                                    backgroundColor="#18181B",
                                    borderRadius=6,
                                ),
                                children=[
                                    View(
                                        style=Style(
                                            width=160,
                                            height=30,
                                            backgroundColor="#4ADE80",
                                        )
                                    )
                                ],
                            ),
                        ],
                    ),
                ],
            ),
            # Stacking and relative offsets
            View(
                style=SECTION,
                children=[
                    Text(children=["Stacking, z-index, relative offsets"], style=TITLE),
                    View(
                        style=Style(height=70),
                        children=[
                            View(
                                style=Style(
                                    position="absolute",
                                    left=10,
                                    top=10,
                                    width=120,
                                    height=40,
                                    backgroundColor="#27272A",
                                    borderRadius=8,
                                ),
                                children=[Text(children=["behind"], style=Style(padding=8))],
                            ),
                            View(
                                style=Style(
                                    position="absolute",
                                    left=40,
                                    top=26,
                                    width=120,
                                    height=40,
                                    zIndex=2,
                                    backgroundColor="#FAFAFA",
                                    color="#09090B",
                                    borderRadius=8,
                                ),
                                children=[Text(children=["in front"], style=Style(padding=8))],
                            ),
                            View(
                                style=Style(
                                    top=8,
                                    left=200,
                                    width=90,
                                    padding=6,
                                    backgroundColor="#4ADE80",
                                    color="#052E16",
                                    borderRadius=8,
                                ),
                                children=[Text(children=["relative"])],
                            ),
                        ],
                    ),
                ],
            ),
            # Corner shapes
            View(
                style=SECTION,
                children=[
                    Text(
                        children=["Corner shapes: round, squircle, bevel, scoop, notch"],
                        style=TITLE,
                    ),
                    View(
                        style=Style(flexDirection="row", flexWrap="wrap", gap=10),
                        children=[
                            View(
                                style=Style(
                                    width=110,
                                    height=70,
                                    padding=8,
                                    backgroundColor="#F87171",
                                    color="#09090B",
                                    borderRadius=24,
                                    cornerShape=shape,
                                ),
                                children=[Text(children=[shape])],
                            )
                            for shape in (
                                "round",
                                "squircle",
                                "bevel",
                                "square",
                                "scoop",
                                "notch",
                            )
                        ],
                    ),
                    View(
                        style=Style(
                            width=180,
                            height=90,
                            backgroundColor="#60A5FA",
                            borderRadius=32,
                            cornerShape="scoop notch",
                        ),
                        children=[
                            Text(
                                children=["scoop notch"],
                                style=Style(padding=12, color="#09090B"),
                            )
                        ],
                    ),
                ],
            ),
            # Input and transitions
            View(
                style=SECTION,
                children=[
                    Text(children=["Input & transitions"], style=TITLE),
                    View(style=CARD, children=[el(TextInputDemo)]),
                    View(
                        style=ROW,
                        children=[el(Chip, label="hover me"), el(AnimatedButton, label="press me")],
                    ),
                ],
            ),
        ],
    )


if __name__ == "__main__":
    run(Gallery, title="Ruo CSS gallery", size=(1100, 800))
