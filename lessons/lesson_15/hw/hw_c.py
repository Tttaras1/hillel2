"""A small library of context managers with usage examples."""

import logging
import tempfile
import time
from pathlib import Path


class TimerContext:
    """Measure the time spent inside a with block."""

    def __init__(self, name: str = "Block") -> None:
        self.name = name
        self.start_time = 0.0

    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        elapsed = time.perf_counter() - self.start_time
        print(f"{self.name} took {elapsed:.4f} seconds")
        return False


class FileContext:
    """Open a text file and close it when the with block ends."""

    def __init__(self, path: str, mode: str = "r") -> None:
        self.path = path
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.path, self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        if self.file is not None:
            self.file.close()
        if exc_type is not None:
            print(f"File block ended with an exception: {exc_value}")
        return False


class TemporaryDirectoryContext:
    """Create a temporary directory and remove it when the with block ends."""

    def __init__(self) -> None:
        self.directory = None

    def __enter__(self) -> Path:
        self.directory = tempfile.TemporaryDirectory()
        return Path(self.directory.name)

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        if self.directory is not None:
            self.directory.cleanup()
            self.directory = None
        if exc_type is not None:
            print(f"Temporary directory block ended with an exception: {exc_value}")
        return False


class LoggingContext:
    """Log when a with block starts, ends, or raises an exception."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.logger = logging.getLogger(__name__)

    def __enter__(self):
        self.logger.info("Starting: %s", self.name)
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        if exc_type is None:
            self.logger.info("Finished: %s", self.name)
        else:
            self.logger.error("Failed: %s (%s)", self.name, exc_value)
        return False


class ExceptionHandlingContext:
    """Report selected exceptions and optionally suppress them."""

    def __init__(
        self,
        exception_type: type[Exception] = Exception,
        suppress: bool = False,
    ) -> None:
        self.exception_type = exception_type
        self.suppress = suppress

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        if exc_type is not None and issubclass(exc_type, self.exception_type):
            print(f"Handled {exc_type.__name__}: {exc_value}")
            return self.suppress
        return False


def main() -> None:
    """Show each context manager with a small example."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    try:
        with TimerContext("Timer"):
            raise ValueError("Timer example")
    except ValueError:
        pass

    try:
        with FileContext(__file__) as file:
            file.readline()
            raise ValueError("File example")
    except ValueError:
        pass

    try:
        with TemporaryDirectoryContext() as directory:
            (directory / "example.txt").write_text("Temporary data")
            raise ValueError("Temporary directory example")
    except ValueError:
        pass

    try:
        with LoggingContext("Logging"):
            raise ValueError("Logging example")
    except ValueError:
        pass

    with ExceptionHandlingContext(ValueError, suppress=True):
        raise ValueError("This exception is suppressed")


if __name__ == "__main__":
    main()
