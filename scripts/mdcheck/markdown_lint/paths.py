"""Local file path resolution: whether the reference target exists."""

from pathlib import Path
from urllib.parse import unquote


def safe_exists(path: Path) -> bool:
    """Check existence at the filesystem level; OSError is always treated as nonexistent."""
    try:
        return path.exists()
    except (OSError, ValueError):
        return False


def resolve_reference(ref: str, base: Path) -> bool:
    """Resolve a reference to a local path and check its existence."""
    target = ref.split("#", 1)[0].split("?", 1)[0].strip()
    if not target:
        return True
    try:
        target = unquote(target)
        candidate = Path(target).expanduser()
    except (ValueError, OSError):
        return False
    if candidate.is_absolute():
        return False
    return safe_exists(base / candidate)
