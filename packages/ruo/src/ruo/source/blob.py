"""Session-local in-memory `blob:` URLs."""

from __future__ import annotations

import uuid

from ruo.source.limits import MAX_SOURCE_BYTES

_BLOBS: dict[str, bytes] = {}


def blobPayload(url: str) -> bytes | None:
    """Bytes registered for a session-local `blob:` URL."""
    return _BLOBS.get(url)


def createBlobUrl(payload: bytes | str, *, mimeType: str = "") -> str:
    """Create a session-local `blob:` URL for bounded in-memory content."""
    data = payload.encode("utf-8") if isinstance(payload, str) else bytes(payload)
    if len(data) > MAX_SOURCE_BYTES:
        raise ValueError("blob payload exceeds MAX_SOURCE_BYTES")
    token = uuid.uuid4().hex
    url = f"blob:ruo/{token}"
    _BLOBS[url] = data
    # `mimeType` stays in the API for renderer selection; bytes are enough to
    # retrieve the content. Do not invent a browser `Blob` object.
    _ = mimeType
    return url


def releaseBlobUrl(url: str) -> bool:
    """Release a `blob:` URL created by `createBlobUrl`."""
    return _BLOBS.pop(url, None) is not None
