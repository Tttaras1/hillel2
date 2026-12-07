
import re


def validate_password(password: str) -> bool:
    """Validates password."""

    pattern = re.compile(
        r"^(?=.*[A-Z])"
        r"(?=.*[a-z])"
        r"(?=.*\d)"
        r"(?=.*[!@#$%^&*])"
        r"[A-Za-z\d!@#$%^&*]{8,64}$"
    )

    return bool(pattern.fullmatch(password))


passwords = [
    "Password1!",
    "password1!",
    "PASSWORD1!",
    "Password!",
    "Password123",
    "Pass1!",
    "MySecure123@",
    "Abcdef12#",
    "12345678!",
    "Abcdefgh!",
    "Abc12345%",
    "VeryLongPassword12345678901234567890123456789012345678901234567890!",
]

for password in passwords:
    print(f"{password}: {validate_password(password)}")
