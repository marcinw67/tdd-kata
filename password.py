import string

MIN_LENGTH = 8


def validate_password(password):
    errors = []

    if len(password) < MIN_LENGTH:
        errors.append("too short")

    if not any(c.isdigit() for c in password):
        errors.append("no digit")

    if not any(c.isupper() for c in password):
        errors.append("no uppercase letter")

    if not any(c in string.punctuation for c in password):
        errors.append("no special character")

    return errors


def is_valid_password(password):
    return len(validate_password(password)) == 0
