"""Bounded readers for web, local and in-memory sources."""

from __future__ import annotations

import base64
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import BinaryIO

from ruo.source.blob import blobPayload
from ruo.source.limits import MAX_SOURCE_BYTES, SOURCE_TIMEOUT_SECONDS
from ruo.source.schemes import sourceScheme


def readSourceBytes(source: str, *, maxBytes: int = MAX_SOURCE_BYTES) -> bytes | None:
    """Read a web/local source into bounded memory, returning `None` if unsupported.

    No scheme whitelist is applied to components or links. This helper covers
    sources that can reasonably be converted to bytes. Rendering another scheme
    remains renderer-specific; callers must never treat `None` as rejection at
    the component API layer.
    """
    if not source or source.lstrip().startswith("<svg"):
        return None
    if maxBytes < 0:
        raise ValueError("maxBytes must not be negative")

    scheme = sourceScheme(source)
    try:
        if scheme == "data":
            return _readDataUrl(source, maxBytes=maxBytes)
        if scheme == "blob":
            payload = blobPayload(source)
            if payload is None:
                return _readBounded(
                    urllib.request.urlopen(source, timeout=SOURCE_TIMEOUT_SECONDS),
                    maxBytes=maxBytes,
                )
            if len(payload) > maxBytes:
                raise ValueError("source exceeds maxBytes")
            return payload
        if scheme == "file":
            parsed = urllib.parse.urlsplit(source)
            path = urllib.parse.unquote(parsed.path)
            if parsed.netloc and parsed.netloc.lower() != "localhost":
                path = f"//{parsed.netloc}{path}"
            elif len(path) > 2 and path[0] == "/" and path[2] == ":" and path[1].isalpha():
                # file:///C:/x names the Windows drive path C:/x.
                path = path[1:]
            return _readFile(Path(path), maxBytes=maxBytes)
        if scheme in {"http", "https", "ftp", "ftps", "ws", "wss"}:
            request = urllib.request.Request(source, headers={"User-Agent": "Ruo/0.1"})
            return _readBounded(
                urllib.request.urlopen(request, timeout=SOURCE_TIMEOUT_SECONDS),
                maxBytes=maxBytes,
            )
        if scheme:
            return None
        return _readFile(Path(source), maxBytes=maxBytes)
    except (OSError, ValueError, urllib.error.URLError):
        return None


def _readDataUrl(source: str, *, maxBytes: int) -> bytes | None:
    header, separator, data = source[5:].partition(",")
    if not separator:
        return None
    parts = header.split(";")
    isBase64 = any(part.strip().lower() == "base64" for part in parts[1:])
    if isBase64:
        payload = base64.b64decode(data, validate=False)
    else:
        payload = urllib.parse.unquote_to_bytes(data)
    if len(payload) > maxBytes:
        raise ValueError("source exceeds maxBytes")
    return payload


def _readFile(path: Path, *, maxBytes: int) -> bytes | None:
    if not path.is_file():
        return None
    with path.open("rb") as stream:
        payload = stream.read(maxBytes + 1)
    if len(payload) > maxBytes:
        raise ValueError("source exceeds maxBytes")
    return payload


def _readBounded(stream: BinaryIO, *, maxBytes: int) -> bytes:
    try:
        payload = stream.read(maxBytes + 1)
    finally:
        stream.close()
    if len(payload) > maxBytes:
        raise ValueError("source exceeds maxBytes")
    return payload
