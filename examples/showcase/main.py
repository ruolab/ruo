"""Run the Ruo showcase dashboard with the Skia renderer."""

from pathlib import Path

from ruo_lang.import_hook import install
from ruo_skia.gsk import run

ROOT = Path(__file__).parent
install([ROOT])


def app():
    from dashboard import Dashboard

    return Dashboard()


if __name__ == "__main__":
    run(app, title="Dashboard", size=(1280, 800), watch=ROOT)
