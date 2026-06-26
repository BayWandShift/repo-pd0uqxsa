"""Path manipulation utilities."""

from pathlib import Path


def ensure_directory(dirpath: str) -> Path:
    """Create a directory (and parents) if it doesn't exist.

    Returns:
        The Path object for the directory.
    """
    path = Path(dirpath)
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_extension(filepath: str) -> str:
    """Get the file extension (without the dot).

    Returns an empty string if no extension.
    """
    ext = Path(filepath).suffix
    return ext[1:] if ext else ""


def change_extension(filepath: str, new_ext: str) -> str:
    """Change the file extension.

    Args:
        filepath: Original file path.
        new_ext: New extension (without dot).

    Returns:
        The path string with the new extension.

    Raises:
        ValueError: If new_ext is empty or contains a dot.
    """
    if not new_ext:
        raise ValueError("new_ext must not be empty")
    if "." in new_ext:
        raise ValueError("new_ext must not contain a dot; pass the extension without a dot")
    path = Path(filepath)
    return str(path.with_suffix(f".{new_ext}"))
