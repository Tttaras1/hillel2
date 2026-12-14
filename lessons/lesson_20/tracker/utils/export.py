import csv
from os import listdir
from os.path import isfile, join
import re
from typing import Sequence
from lessons.lesson_20.tracker.utils.root_dir import ROOT_DIR

CSV_TRANSACTION_FILE_NAME_PREFIX = "transactions_"


def export_to_csv(data: Sequence[object]) -> None:
    if not data:
        return

    artifact_path = ROOT_DIR / "artifacts"
    files = [f for f in listdir(artifact_path) if isfile(join(artifact_path, f))]

    transaction_file_names = [
        file_name
        for file_name in files
        if CSV_TRANSACTION_FILE_NAME_PREFIX in file_name
    ]

    file_id = (
        max(
            [
                int(name)
                for name in map(
                    lambda name: re.sub(rf"^{CSV_TRANSACTION_FILE_NAME_PREFIX}|\.csv$", "", name),
                    transaction_file_names,
                )
                if name.isdigit()
            ],
            default=1,
        )
        + 1
    )
    # Considering we provide list with same object types
    rows = list(vars(data[0]).keys())

    with open(f"{artifact_path}/{CSV_TRANSACTION_FILE_NAME_PREFIX}{file_id}.csv", 'w') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(rows)
        for entity in data:
            writer.writerow(vars(entity).values())
