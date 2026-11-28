# 2. Directory Operations

# Реалізувати:

# створення директорій;
# видалення порожніх директорій;
# отримання списку файлів;
# рекурсивний пошук файлів;
# визначення розміру файлу;
# визначення розширення файлу.

import os
from pathlib import Path
from typing import TextIO

FilePath = str | os.PathLike[str]


def create_dir(path: FilePath) -> None:
    """Create one directory at path."""
    try:
        os.mkdir(path)
    except FileExistsError:
        print(f"Directory or file already exists: {path}")


def delete_empty_dir(path: FilePath) -> None:
    """Delete the empty directory at path."""
    try:
        os.rmdir(path)
    except FileNotFoundError:
        print(f"Directory not found: {path}")
    except NotADirectoryError:
        print(f"Path is not a directory: {path}")
    except OSError as error:
        # os.rmdir raises OSError when the directory is not empty.
        print(f"Could not delete directory {path}: {error}")


def get_file_list(path: FilePath) -> list[str]:
    """Return the names of files directly inside path."""
    with os.scandir(path) as entries:
        return [entry.name for entry in entries if entry.is_file()]


def recursive_file_search(file_name: str, path: FilePath = ".") -> TextIO | None:
    """Find and open the first matching text file under path."""
    directory = Path(path)

    try:
        entries = list(directory.iterdir())
    except OSError as error:
        print(f"Cannot read directory {directory}: {error}")
        return None

    for entry in entries:
        if entry.is_file() and entry.name == file_name:
            try:
                return entry.open("r", encoding="utf-8")
            except OSError as error:
                print(f"Cannot open file {entry}: {error}")
                return None

    for entry in entries:
        if entry.is_dir():
            result = recursive_file_search(file_name, entry)
            if result is not None:
                return result

    return None


def get_file_size(file: TextIO) -> int:
    """Return the size in bytes of an open file."""
    return os.fstat(file.fileno()).st_size


def get_file_extension(file: TextIO) -> str:
    """Return the extension of an open file, including the dot."""
    return Path(file.name).suffix
