import pytest
from password import validate_password, is_valid_password


@pytest.mark.parametrize("password, expected", [
    ("",       ["too short", "no digit", "no uppercase letter", "no special character"]),
    ("abc",    ["too short", "no digit", "no uppercase letter", "no special character"]),
    ("1234567", ["too short", "no uppercase letter", "no special character"]),
    ("12345678", ["no uppercase letter", "no special character"]),
])
def test_length_rules(password, expected):
    assert validate_password(password) == expected


#Cyfra

@pytest.mark.parametrize("password, should_fail", [
    ("Abcdefg!", True),
    ("A1cdefg!", False),
])
def test_digit_rule(password, should_fail):
    result = "no digit" in validate_password(password)
    assert result == should_fail


#Wielka litera

@pytest.mark.parametrize("password, should_fail", [
    ("a1bcdefg!", True),
    ("A1bcdefg!", False),
])
def test_uppercase_rule(password, should_fail):
    result = "no uppercase letter" in validate_password(password)
    assert result == should_fail


#Znak specjalny

@pytest.mark.parametrize("password, should_fail", [
    ("A1bcdefgh", True),
    ("A1bcdefg!", False),
])
def test_special_char_rule(password, should_fail):
    result = "no special character" in validate_password(password)
    assert result == should_fail


#Hasło dobre

@pytest.mark.parametrize("password", [
    "Aa1!bcdef",
    "Pass1234!",
    "X9#xyzabc",
])
def test_valid_passwords(password):
    assert validate_password(password) == []
    assert is_valid_password(password) is True


@pytest.mark.parametrize("password, expected", [
    ("Aa1!bcdef", True),
    ("abc",       False),
    ("",          False),
])
def test_is_valid_password(password, expected):
    assert is_valid_password(password) == expected