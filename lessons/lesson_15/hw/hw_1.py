# 1. File Operations

import os
import shutil
from typing import Literal, TextIO


FilePath = str | os.PathLike[str]


def create_file(name: FilePath) -> TextIO | None:
    """Creates files with a given name
    Args:
        name: Name of the file ( string )
    """
    file = None
    try:
        file = open(name, "x", encoding="utf-8")
    except FileExistsError:
        print("File already exist!")

    return file


def read_file(name: FilePath) -> str | None:
    """Reads files with a given name
    Args:
        name: Name of the file ( string )
    """
    try:
        with open(name, "r", encoding="utf-8") as file:
            return file.read()
    except OSError as error:
        print(f"Couldn't read the file {name}: {error}")
        return None


def write_in_file(
    name: FilePath, data: object, mode: Literal["a", "w"] = "w"
) -> None:
    """Write data in the file with a given name
    Args:
        name: Name of the file ( string )
        data: Data to write
        mode: Mode wich
    """
    try:
        with open(name, mode, encoding="utf-8") as file:
            file.write(str(data))
    except FileNotFoundError:
        print("File not found")
    except PermissionError:
        print("Access denied")
    except OSError as error:
        print(f"File operation failed: {error}")


def add_in_file(name: str, data: object) -> None:
    write_in_file(name, data, mode="a")


def copy_file(file_path: FilePath, target_path: FilePath) -> None:
    shutil.copy2(file_path, target_path)


def move_file(file_path: FilePath, target_path: FilePath) -> None:
    try:
        shutil.move(file_path, target_path)
    except FileExistsError:
        print(f"Target already exists: {target_path}")


def delete_file(file_path: FilePath) -> None:
    os.remove(file_path)
