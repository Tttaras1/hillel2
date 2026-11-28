"""File context manager for safe text-file access."""

import os
import time
from pathlib import Path
from typing import TextIO

FilePath = str | os.PathLike[str]


class FileContextManager:
    def __init__(self, filename, mode):
        file_path = Path(__file__).resolve().parent / filename
        self.filename = file_path
        self.mode = mode
        self.file = None

    def __enter__(self):
        print("Opening file...")
        self.file = open(self.filename, self.mode, encoding="utf-8")

        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing file...")
        if self.file:
            self.file.close()
        if exc_type:
            print(f"Exception: {exc_value}")
        return False


class ExecutionTimer:
    """Measure and print the time spent inside a with block."""

    def __init__(self, label: str = "Execution time") -> None:
        self.label = label
        self.start_time: float | None = None

    def __enter__(self) -> "ExecutionTimer":
        """Start the timer and return this timer object."""
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """Print the elapsed time and allow exceptions to propagate."""
        if self.start_time is not None:
            elapsed = time.perf_counter() - self.start_time
            print(f"{self.label}: {elapsed:.6f} seconds")
        return False


class DirectoryContextManager:
    """Temporarily change the working directory and restore it on exit."""

    def __init__(self, path: FilePath) -> None:
        self.path = Path(path).resolve()
        self.previous_directory: Path | None = None

    def __enter__(self) -> Path:
        """Change to the target directory and return its absolute path."""
        if not self.path.is_dir():
            raise NotADirectoryError(f"Not a directory: {self.path}")

        self.previous_directory = Path.cwd()
        os.chdir(self.path)
        return self.path

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """Restore the previous working directory and propagate exceptions."""
        if self.previous_directory is not None:
            os.chdir(self.previous_directory)
            self.previous_directory = None
        return False
