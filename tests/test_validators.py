"""Tests for input validation (T8 and related invalid-input cases)."""

import pytest

from src.validators import (
    MIN_PASSWORD_LENGTH,
    ValidationError,
    require_existing_file,
    require_extension,
    require_output_dir,
    require_password,
)


# ---------- require_existing_file ----------

@pytest.mark.parametrize("value", ["", "   ", None])
def test_file_is_required(value):
    with pytest.raises(ValidationError, match="Signature is required"):
        require_existing_file(value, "Signature")


def test_missing_file(tmp_path):
    with pytest.raises(ValidationError, match="was not found"):
        require_existing_file(str(tmp_path / "nope.txt"), "File")


def test_folder_is_not_a_file(tmp_path):
    with pytest.raises(ValidationError, match="must be a file"):
        require_existing_file(str(tmp_path), "File")


def test_existing_file_passes(sample_file):
    assert require_existing_file(str(sample_file), "File") == sample_file


# ---------- require_password ----------

def test_password_required():
    with pytest.raises(ValidationError, match="Password is required"):
        require_password("")


def test_password_too_short():
    with pytest.raises(ValidationError, match="at least"):
        require_password("a" * (MIN_PASSWORD_LENGTH - 1))


def test_passwords_must_match():
    with pytest.raises(ValidationError, match="do not match"):
        require_password("correct-horse", "correct-house")


def test_valid_password_passes():
    require_password("correct-horse")
    require_password("correct-horse", "correct-horse")


def test_password_never_in_message():
    secret = "my-secret-pw"
    with pytest.raises(ValidationError) as info:
        require_password(secret, "different-pw")
    assert secret not in str(info.value)


# ---------- require_output_dir ----------

def test_output_dir_required():
    with pytest.raises(ValidationError, match="Output folder is required"):
        require_output_dir("")


def test_output_dir_missing(tmp_path):
    with pytest.raises(ValidationError, match="was not found"):
        require_output_dir(str(tmp_path / "missing"))


def test_output_dir_is_file(sample_file):
    with pytest.raises(ValidationError, match="must be a folder"):
        require_output_dir(str(sample_file))


def test_output_dir_passes(tmp_path):
    assert require_output_dir(str(tmp_path)) == tmp_path


# ---------- require_extension ----------

def test_wrong_extension():
    with pytest.raises(ValidationError, match=r"\.pem"):
        require_extension("key.txt", [".pem"])


def test_extension_ignores_case():
    require_extension("KEY.PEM", [".pem"])
    require_extension("doc.txt.SIG", [".sig"])
