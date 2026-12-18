from module_02.encrypt import encrypt, decrypt
import pytest


@pytest.mark.parametrize(
    "text, shift, expected",
    [
        ("hello", 3, "khoor"),
        ("hello", 0, "hello"),
        ("abc123", 3, "def123"),
        ("123", 3, "123"),
        ("hello world!", 3, "khoor zruog!"),
    ],
)
def test_encrypt(text, shift, expected):
    assert encrypt(text, shift) == expected


@pytest.mark.parametrize(
    "text, shift, expected",
    [
        ("khoor", 3, "hello"),
        ("hello", 0, "hello"),
        ("def123", 3, "abc123"),
        ("123", 3, "123"),
        ("khoor zruog!", 3, "hello world!"),
    ],
)
def test_decrypt(text, shift, expected):
    assert decrypt(text, shift) == expected
