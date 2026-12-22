"""About screen: what rs-code is and how it is built."""

from __future__ import annotations

from ruo import Text, View
from ruo_router import screen


@screen
def About(params):
    """A short page about the example."""
    facts = (
        ("rs-code", "A VS Code-style editor, written in Python with Ruo."),
        ("Primitives", "View, Text and Input - nothing else."),
        ("State", "One Store (EditorState) with pure transitions."),
        ("Layout", "Flexbox rows and columns, plus absolute overlays."),
    )
    return (
        <View
            style={
                {
                    "flex": 1,
                    "alignItems": "center",
                    "justifyContent": "center",
                    "backgroundColor": "#1E1E1E",
                    "gap": 10,
                }
            }
        >
            <Text style={{"fontSize": 34, "fontWeight": "bold", "color": "#3794FF"}}>
                rs-code
            </Text>
            {for title, description in facts:
                <View style={{"flexDirection": "row", "gap": 10}}>
                    <Text
                        style={
                            {
                                "fontSize": 12,
                                "color": "#3794FF",
                                "width": 100,
                                "textAlign": "right",
                            }
                        }
                    >
                        {title}
                    </Text>
                    <Text style={{"fontSize": 12, "color": "#CCCCCC"}}>{description}</Text>
                </View>}
        </View>
    )
