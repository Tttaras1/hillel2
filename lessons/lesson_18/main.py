import re

phones = [
    '+380501234567',
    ' 380501234567',
    '0501234567',
    '123456789',
    '+38050123456',
]

def validate_phone(phone_number: str) -> bool:
    """Validates phone number
    Args:
        phone_number: Phone number obviously
    Returns:
        bool
    """
    pattern = re.compile("(\+*(380)\d{9})|(0\d{9})")
    return bool(pattern.fullmatch(phone_number))

for phone in phones:
    print(phone, validate_phone(phone))
    
# def validate_date (date: str) bool:
dates = [
    "02.12.2026",
    "31.01.2025",
    "32.01.2025",
    "01.01.2026",
]

def validate_date(date: str):
    patternt = re.compile("(0[1-9]|[12][0-9]|3[01])(\.|-|/|\s)(0[1-9]|[12][0-9]|3[01])(\.|-|/|\s)\d{4}")
    
    return bool(patternt.fullmatch(date))


for date in dates:
    print(date, validate_date(date))