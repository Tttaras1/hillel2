"""Simple file backup functions."""

import shutil
from pathlib import Path


def create_backup(source, backup):
    """Copy a folder and all its subfolders to the backup folder."""
    shutil.copytree(source, backup, dirs_exist_ok=True)
    create_report(backup)


def create_report(backup):
    """Write each backed-up file, its size, and its modification time to a report."""
    backup_folder = Path(backup)
    report_path = backup_folder / "backup_report.txt"

    with open(report_path, "w", encoding="utf-8") as report:
        for file in backup_folder.rglob("*"):
            if file.is_file() and file != report_path:
                info = file.stat()
                report.write(
                    f"{file.relative_to(backup_folder)} | "
                    f"{info.st_size} bytes | {info.st_mtime}\n"
                )


def file_exists(backup, file_name):
    """Return True if file_name exists in the backup folder."""
    return (Path(backup) / file_name).is_file()


def compare_files(original, backup_file):
    """Print whether the file size and modification time match the backup."""
    original = Path(original)
    backup_file = Path(backup_file)

    if not original.is_file() or not backup_file.is_file():
        print("File not found.")
        return

    original_info = original.stat()
    backup_info = backup_file.stat()

    print(f"Same size: {original_info.st_size == backup_info.st_size}")
    print(f"Same modified time: {original_info.st_mtime == backup_info.st_mtime}")


def restore_file(backup_file, destination):
    """Copy one backup file to its destination and keep its metadata."""
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(backup_file, destination)
