"""Command line interface for Ruo."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from ruo.build import buildApp
from ruo.create import createApp
from ruo.registry import addComponent, removeComponent, renderComponentDocs, updateComponent
from ruo.start import start

__all__ = ["main"]


def buildParser() -> argparse.ArgumentParser:
    """Build the argument parser of the `ruo` command."""
    parser = argparse.ArgumentParser(prog="ruo", description="Ruo developer tools")
    subcommands = parser.add_subparsers(dest="command", required=True)

    new = subcommands.add_parser("new", help="create an application in a new directory")
    new.add_argument("name", nargs="?", help="application directory (asked when missing)")

    init = subcommands.add_parser("init", help="initialize Ruo in the current directory")
    init.add_argument("--force", action="store_true", help="overwrite existing files")

    add = subcommands.add_parser("add", help="add shadcn-style components + dependencies")
    add.add_argument("components", nargs="+", help="component names, e.g. button card")
    add.add_argument("--cwd", default=".", help="project directory")
    add.add_argument("--force", "--overwrite", action="store_true", help="overwrite existing files")
    add.add_argument("--no-deps", action="store_true", help="do not add registry dependencies")
    add.add_argument("--dry-run", action="store_true", help="show what would be added")

    remove = subcommands.add_parser("remove", help="remove shadcn-style components")
    remove.add_argument("components", nargs="+", help="component names")
    remove.add_argument("--cwd", default=".", help="project directory")
    remove.add_argument("--force", action="store_true", help="remove customized files")
    remove.add_argument("--dry-run", action="store_true", help="show what would be removed")

    update = subcommands.add_parser(
        "update", help="update copied components to the latest registry"
    )
    update.add_argument("components", nargs="*", help="component names (default: all installed)")
    update.add_argument("--cwd", default=".", help="project directory")
    update.add_argument("--force", action="store_true", help="overwrite customized files")
    update.add_argument("--dry-run", action="store_true", help="show what would be updated")

    docs = subcommands.add_parser("docs", help="generate component documentation")
    docs.add_argument("--output", "-o", default="", help="markdown output path (stdout if empty)")

    startCommand = subcommands.add_parser("start", help="run the app and reload on changes")
    startCommand.add_argument("--once", action="store_true", help="render once and exit")
    startCommand.add_argument("--no-reload", action="store_true", help="disable watching")
    startCommand.add_argument(
        "--interval", type=float, default=0.5, help="watch interval in seconds"
    )
    startCommand.add_argument(
        "--backend",
        choices=["gsk", "web", "headless", "toga"],
        default=None,
        help="rendering backend (default: ruoconfig.py, else headless)",
    )
    startCommand.add_argument(
        "--no-go", action="store_true", help="do not start the Ruo Go pairing endpoint"
    )

    buildCommand = subcommands.add_parser("build", help="bundle the app for the desktop")
    buildCommand.add_argument("--out", default=None, help="output directory (default: dist/)")
    buildCommand.add_argument("--name", default=None, help="application name")
    buildCommand.add_argument("--icon", default=None, help="icon path (default: public/)")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the `ruo` command."""
    args = buildParser().parse_args(argv)
    if args.command in ("new", "init"):
        initializing = args.command == "init"
        if initializing:
            target = "."
        else:
            name = args.name
            if not name:
                # Like Vite's CLI: ask for the project name when it is missing.
                if not sys.stdin.isatty():
                    print("ruo new: missing project name", file=sys.stderr)
                    return 1
                name = input("Project name: ").strip()
                if not name:
                    print("ruo new: a project name is required", file=sys.stderr)
                    return 1
            target = name
        directory = createApp(target, skipExisting=initializing and not bool(args.force))
        print(f"Created Ruo app in {directory.resolve()}")
        print()
        print("Next steps:")
        if not initializing:
            print(f"  cd {target}")
        print("  uv run ruo start")
        return 0
    if args.command == "add":
        result = addComponent(
            list(args.components),
            cwd=Path(args.cwd),
            force=bool(args.force),
            noDeps=bool(args.no_deps),
            dryRun=bool(args.dry_run),
        )
        for path in result.added:
            print(f"Added {path}")
        for path in result.skipped:
            print(f"Skipped existing {path}")
        for name in result.registryDependencies:
            print(f"Registry dependency {name}")
        for name in result.dependencies:
            print(f"Dependency {name}")
        for name in result.devDependencies:
            print(f"Dev dependency {name}")
        return 0
    if args.command == "remove":
        removed = removeComponent(
            list(args.components),
            cwd=Path(args.cwd),
            force=bool(args.force),
            dryRun=bool(args.dry_run),
        )
        for path in removed:
            print(f"Removed {path}")
        return 0
    if args.command == "update":
        updateResult = updateComponent(
            list(args.components) or None,
            cwd=Path(args.cwd),
            force=bool(args.force),
            dryRun=bool(args.dry_run),
        )
        for path in updateResult.added:
            print(f"Added {path}")
        for path in updateResult.updated:
            print(f"Updated {path}")
        for path in updateResult.unchanged:
            print(f"Unchanged {path}")
        for path in updateResult.missing:
            print(f"Missing {path} (use --force to restore)")
        for path in updateResult.skipped:
            print(f"Skipped customized {path} (use --force to overwrite)")
        return 0
    if args.command == "docs":
        content = renderComponentDocs()
        if args.output:
            Path(args.output).write_text(content, encoding="utf-8")
        else:
            print(content, end="")
        return 0
    if args.command == "build":
        built = buildApp(Path.cwd(), out=args.out, name=args.name, icon=args.icon)
        print(f"Built {built.bundle}")
        print(f"Desktop entry {built.desktopEntry}")
        if built.icon is not None:
            print(f"Icon {built.icon}")
        return 0
    if args.command == "start":
        return start(
            Path.cwd(),
            once=bool(args.once),
            reload=not bool(args.no_reload),
            interval=args.interval,
            backend=args.backend,
            go=not bool(args.no_go),
        )
    return 1
