"""
Helper Functions
"""

from pathlib import Path
from typing import List, Optional


def ensure_directory(path: Path) -> Path:
    """
    Ensure directory exists, create if it doesn't.

    Args:
        path: Directory path

    Returns:
        Path object
    """
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_files_in_directory(
    directory: Path, extensions: Optional[List[str]] = None
) -> List[Path]:
    """
    Get all files in directory with specified extensions.

    Args:
        directory: Directory path
        extensions: List of file extensions to filter

    Returns:
        List of file paths
    """
    if not directory.exists():
        return []

    files = []
    for file_path in directory.iterdir():
        if file_path.is_file():
            if extensions is None or file_path.suffix[1:] in extensions:
                files.append(file_path)

    return files

