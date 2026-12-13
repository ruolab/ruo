from ruo import View

# Importing CSS applies it, like Vite: no config needed.
import "../global.css"

from components.AppShell import AppShell


def Layout(children=()):
    return <AppShell>{children}</AppShell>
