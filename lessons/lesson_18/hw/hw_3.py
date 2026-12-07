
import re
import json
from collections import Counter


def find_ip(text: str) -> str | None:
    """Finds IPv4 address."""
    single_octet = r"(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
    pattern = re.compile(
        rf"{single_octet}\.{single_octet}\.{single_octet}\.{single_octet}"
    )

    match = pattern.search(text)
    return match.group() if match else None


def find_date(text: str) -> str | None:
    """Finds date."""
    pattern = re.compile(r"\d{4}-\d{2}-\d{2}")

    match = pattern.search(text)
    return match.group() if match else None


def find_time(text: str) -> str | None:
    """Finds time."""
    pattern = re.compile(r"\d{2}:\d{2}:\d{2}")

    match = pattern.search(text)
    return match.group() if match else None


def find_level(text: str) -> str | None:
    """Finds log level immediately after time."""
    pattern = re.compile(r"\d{2}:\d{2}:\d{2}\s+(\w+)")

    match = pattern.search(text)
    return match.group(1) if match else None


def find_message(text: str) -> str | None:
    """Finds message after log level."""
    pattern = re.compile(
        r"\d{2}:\d{2}:\d{2}\s+\w+\s+(.*)"
    )

    match = pattern.search(text)
    return match.group(1) if match else None


def analyzer(target_date: str):
    with open("application.log", "r") as file:
        logs = file.readlines()

    # Extract information
    ips = [ip for log in logs if (ip := find_ip(log))]
    dates = [date for log in logs if (date := find_date(log))]
    times = [time for log in logs if (time := find_time(log))]
    levels = [level for log in logs if (level := find_level(log))]
    messages = [message for log in logs if (message := find_message(log))]

    # Count log levels
    level_counts = dict(Counter(levels))

    # Find ERROR and CRITICAL logs
    errors = [
        log for log in logs
        if find_level(log) in ("ERROR", "CRITICAL")
    ]

    filtered_logs = [
        log for log in logs
        if find_date(log) == target_date
    ]

    # Build report
    report = {
        "ips": ips,
        "dates": dates,
        "times": times,
        "levels": levels,
        "messages": messages,
        "level_counts": level_counts,
        "errors": errors,
        "filtered_logs": filtered_logs
    }

    # Save JSON
    with open("logs_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print(json.dumps(report, indent=4))

analyzer('2026-12-03')