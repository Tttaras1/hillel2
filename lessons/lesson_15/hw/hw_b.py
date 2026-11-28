"""Analyze log files and save JSON and CSV reports."""

import csv
import json
from collections import defaultdict


def read_data(file_path: str):
    """Yield lines from a log file one at a time."""
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            yield line


def log_analyzer(
    file_path: str,
    json_report_path: str = "log_report.json",
    csv_report_path: str = "log_report.csv",
) -> dict:
    """Count log levels and messages, then save the report in JSON and CSV."""
    stat_dict = defaultdict(int)
    logs_to_count = ("info", "warning", "error")
    messages = {}
    total_lines = 0

    for line in read_data(file_path):
        total_lines += 1
        lower_line = line.lower()

        message = line.rstrip("\r\n")
        if message:
            messages[message] = messages.get(message, 0) + 1

        stat_dict.update(
            {log: stat_dict[log] + 1 for log in logs_to_count if log in lower_line}
        )

    highest_count = max(messages.values(), default=0)
    most_frequent_messages = {
        message: count for message, count in messages.items() if count == highest_count
    }

    report = {
        "total_lines": total_lines,
        "counts": dict(stat_dict),
        "most_frequent_messages": most_frequent_messages,
    }

    with open(json_report_path, "w", encoding="utf-8") as json_file:
        json.dump(report, json_file, indent=2)

    with open(csv_report_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["type", "name", "count"])
        writer.writerow(["total", "lines", total_lines])

        for log, count in stat_dict.items():
            writer.writerow(["level", log, count])

        for message, count in most_frequent_messages.items():
            writer.writerow(["message", message, count])

    return report


if __name__ == "__main__":
    result = log_analyzer("test_folder/mock.log")
    print(json.dumps(result, indent=2))
