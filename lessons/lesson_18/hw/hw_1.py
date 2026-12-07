import ipaddress
import re
import time


def validate_email(email: str) -> bool:
    """Validates email"""
    pattern = r"[A-Za-z0-9]+@[\w]+\.[\w]+"
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """Validates phone number"""
    pattern = re.compile(r"(?:\+380\d{9}|0\d{9})")
    return bool(pattern.fullmatch(phone))


def validate_date(date: str) -> bool:
    """Validates Date"""
    pattern = re.compile(r"(0[1-9]|[12][0-9]|3[01])([.\-/])(0[1-9]|1[0-2])\2\d{4}")
    if not pattern.fullmatch(date):
        return False

    separator = re.search(r"[.\-/]", date).group()
    date_format = f"%d{separator}%m{separator}%Y"

    try:
        time.strptime(date, date_format)
        return True
    except ValueError:
        return False


def validate_username(username: str) -> bool:
    """Validates user name"""
    pattern = re.compile(r"[a-zA-Z][a-zA-Z0-9_]{4,19}")
    return bool(pattern.fullmatch(username))


def validate_ip(ip: str) -> bool:
    """Validates ipv4 address"""
    single_octet = r"(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
    pattern = re.compile(
        rf"{single_octet}\.{single_octet}\.{single_octet}\.{single_octet}"
    )

    if not pattern.fullmatch(ip):
        return False

    try:
        ipaddress.IPv4Address(ip)
        return True
    except ipaddress.AddressValueError:
        return False


test_cases = [
    "192.168.1.1",
    "255.255.255.255",
    "0.0.0.0",
    "256.1.1.1",
    "192.168.1.300",
    "192.168.1",
    "192.168.01.1",
]

for ip in test_cases:
    print(ip, validate_ip(ip))
