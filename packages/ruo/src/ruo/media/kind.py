"""Classify a media source by its file suffix."""

_VIDEO = {"mp4", "webm", "mkv", "mov", "avi", "m4v", "ogv"}
_AUDIO = {"mp3", "wav", "ogg", "flac", "m4a", "aac", "opus"}
_IMAGE = {"png", "jpg", "jpeg", "gif", "webp", "svg", "bmp"}


def _suffix(src: str) -> str:
    clean = src.split("?", 1)[0].split("#", 1)[0].lower()
    return clean.rsplit(".", 1)[-1] if "." in clean else ""


def mediaKind(src: str) -> str:
    """The host kind for *src*: Video, Audio, Image or Embed."""
    text = src.split("?", 1)[0].split("#", 1)[0].lower()
    suffix = text.rsplit(".", 1)[-1] if "." in text else ""
    if suffix in _VIDEO:
        return "Video"
    if suffix in _AUDIO:
        return "Audio"
    if suffix in _IMAGE:
        return "Image"
    return "Embed"
