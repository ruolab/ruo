"""Command line interface for Ruo."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from ruo.create import createApp

__all__ = ["main"]


def buildParser() -> argparse.ArgumentParser:
    """Build the argument parser of the `ruo` command."""
    parser = argparse.ArgumentParser(prog="ruo", description="Ruo developer tools")
    subcommands = parser.add_subparsers(dest="command", required=True)

    create = subcommands.add_parser("create", help="scaffold a new application")
    create.add_argument("name", help="application directory")
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    """Run the `ruo` command."""
    args = buildParser().parse_args(argv)
    if args.command == "create":
        directory = createApp(args.name)
        print(f"Created {args.name} in {directory}")
        print()
        print("Next steps:")
        print(f"  cd {args.name}")
        print("  uv run ruo start")
