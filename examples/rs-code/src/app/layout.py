from ruo import View
from ruo_router import layout

# Importing CSS applies it, like Vite: no config needed.
import "../global.css"


@layout
def Layout(children=()):
    return <View className="app">{children}</View>
