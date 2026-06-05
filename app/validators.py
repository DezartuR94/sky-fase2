import re

RFC_PATTERN = re.compile(r"^[A-ZÑ&]{4}\d{6}[A-Z0-9]{3}$")
EMAIL_PATTERN = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")
PHONE_PATTERN = re.compile(r"^\d{10}$")


def validate_rfc(rfc: str) -> bool:
    if not isinstance(rfc, str):
        return False
    return bool(RFC_PATTERN.match(rfc.strip().upper()))


def validate_email(email: str) -> bool:
    if not isinstance(email, str):
        return False
    return bool(EMAIL_PATTERN.match(email.strip()))


def validate_phone(phone: str) -> bool:
    if not isinstance(phone, str):
        return False
    return bool(PHONE_PATTERN.match(phone.strip()))
