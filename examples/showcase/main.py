"""Run the Ruo showcase dashboard in a Toga window."""

from pathlib import Path

from ruo_lang.import_hook import install
from ruo_toga import run

ROOT = Path(__file__).parent
install([ROOT])


def app():
    from dashboard import Dashboard

    return Dashboard()


if __name__ == "__main__":
    run(app, title="Dashboard", size=(1080, 720), watch=ROOT)
