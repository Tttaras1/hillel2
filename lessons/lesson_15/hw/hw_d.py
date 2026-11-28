"""Safely update a text file."""

import os
import shutil
import tempfile
from pathlib import Path


def safe_update_file(file_path: str, data: str) -> None:
    """Verify new text in a temporary file, back up the old file, then replace it."""
    path = Path(file_path)
    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            temporary_file.write(data)

        with open(temporary_path, "r", encoding="utf-8") as temporary_file:
            if temporary_file.read() != data:
                raise ValueError("Temporary file data does not match.")

        if path.exists():
            backup_path = path.with_name(path.name + ".bak")
            shutil.copy2(path, backup_path)

        os.replace(temporary_path, path)
    finally:
        if temporary_path is not None and temporary_path.exists():
            temporary_path.unlink()
