"""Input validation shared by the GUI and the CLI.

Each function raises ValidationError with a short, user-friendly message.
Messages never contain passwords or key contents.
"""

from pathlib import Path

# The password protects the private key file on disk. 8 characters is a
# minimum for this prototype, not a strong password policy.
MIN_PASSWORD_LENGTH = 8


class ValidationError(Exception):
    """Raised when user input is missing or invalid."""


def require_existing_file(path, label="File") -> Path:
    """Check that path is given and points to an existing file."""
    if path is None or not str(path).strip():
        raise ValidationError(f"{label} is required.")

    # Checking here gives a clear message ("Public key was not found.")
    # instead of a raw OSError later in the signing code.
    file_path = Path(path)
    if not file_path.exists():
        raise ValidationError(f"{label} was not found.")
    if not file_path.is_file():
        raise ValidationError(f"{label} must be a file, not a folder.")
    return file_path


def require_password(pw, confirm=None) -> None:
    """Check password rules. If confirm is given, both entries must match."""
    if not pw:
        raise ValidationError("Password is required.")
    if len(pw) < MIN_PASSWORD_LENGTH:
        raise ValidationError(
            f"Password must be at least {MIN_PASSWORD_LENGTH} characters."
        )
    # confirm is only passed when creating keys (two password boxes).
    # When signing, the user types the password once, so confirm is None.
    if confirm is not None and pw != confirm:
        raise ValidationError("Passwords do not match.")
    # Note: none of the messages above include the password itself,
    # because error dialogs and logs must never show secrets.


def require_output_dir(path) -> Path:
    """Check that path is given and points to an existing folder."""
    if path is None or not str(path).strip():
        raise ValidationError("Output folder is required.")

    folder = Path(path)
    if not folder.exists():
        raise ValidationError("Output folder was not found.")
    if not folder.is_dir():
        raise ValidationError("Output folder must be a folder, not a file.")
    return folder


def require_extension(path, allowed) -> None:
    """Check that the file name ends with one of the allowed extensions.

    The comparison ignores letter case, so ".PEM" is accepted for ".pem".
    """
    allowed_lower = [ext.lower() for ext in allowed]
    if Path(str(path)).suffix.lower() not in allowed_lower:
        raise ValidationError(
            "File must have one of these extensions: "
            + ", ".join(allowed_lower)
        )
