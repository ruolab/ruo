"""Developer tools: CLI, scaffolding, dev server and component registry.

This package is a facade during the refactor: implementations still live in
``ruo.cli``, ``ruo.create``, ``ruo.start`` and ``ruo.registry``.
"""

from ruo.cli import main
from ruo.create import createApp
from ruo.registry import (
    REGISTRY,
    RegistryFile,
    RegistryItem,
    addComponent,
    removeComponent,
    renderComponentDocs,
)
from ruo.start import start

__all__ = [
    "REGISTRY",
    "RegistryFile",
    "RegistryItem",
    "addComponent",
    "createApp",
    "main",
    "removeComponent",
    "renderComponentDocs",
    "start",
]
