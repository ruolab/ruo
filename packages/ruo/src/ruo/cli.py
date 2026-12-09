"""Command line interface for Ruo."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

from ruo.create import createApp
from ruo.start import start

__all__ = ["main"]


def buildParser() -> argparse.ArgumentParser:
    """Build the argument parser of the `ruo` command."""
    parser = argparse.ArgumentParser(prog="ruo", description="Ruo developer tools")
    subcommands = parser.add_subparsers(dest="command", required=True)

    create = subcommands.add_parser("create", help="scaffold a new application")
    create.add_argument("name", help="application directory")

    startCommand = subcommands.add_parser("start", help="run the app and reload on changes")
    startCommand.add_argument("--once", action="store_true", help="render once and exit")
    startCommand.add_argument("--no-reload", action="store_true", help="disable watching")
    startCommand.add_argument(
        "--interval", type=float, default=0.5, help="watch interval in seconds"
    )
    startCommand.add_argument(
        "--backend",
        choices=["headless", "toga"],
        default="headless",
        help="rendering backend (toga opens a window)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the `ruo` command."""
    args = buildParser().parse_args(argv)
    if args.command == "create":
        directory = createApp(args.name)
        print(f"Created {args.name} in {directory}")
        print()
        print("Next steps:")
        print(f"  cd {args.name}")
        print("  uv run ruo start")
        return 0
    if args.command == "start":
        return start(
            Path.cwd(),
            once=bool(args.once),
            reload=not bool(args.no_reload),
            interval=float(args.interval),
            backend=str(args.backend),
        )
    return 1
