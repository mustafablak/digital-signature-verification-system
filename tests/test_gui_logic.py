from src.gui import (
    KeyLoadError,
    ValidationError,
    error_message,
    verification_result,
)


def test_valid_result():
    assert verification_result(True) == ("VALID", "green")


def test_invalid_result():
    assert verification_result(False) == (
        "INVALID - file modified or wrong key", "red"
    )


def test_validation_error_message():
    assert error_message(ValidationError("Password is required.")) == (
        "Password is required."
    )


def test_key_error_message():
    assert error_message(KeyLoadError("Cannot load private key.")) == (
        "Cannot load private key."
    )


def test_file_error_is_generic():
    assert error_message(OSError("internal path")) == (
        "Unable to access the selected file or folder."
    )


def test_unexpected_error_is_generic():
    assert error_message(RuntimeError("internal detail")) == (
        "An unexpected error occurred."
    )
