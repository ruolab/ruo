"""Run the Ruo showcase dashboard in a Toga window."""

from pathlib import Path

from ruo_lang.import_hook import install
from ruo_toga import run

install([Path(__file__).parent])

from dashboard import Dashboard  # noqa: E402

if __name__ == "__main__":
    run(Dashboard(), title="Ruo Showcase", size=(1080, 720))
