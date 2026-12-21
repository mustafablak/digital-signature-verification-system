"""RSA key management: generation, loading and fingerprints."""

from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

KEY_SIZE = 3072
PUBLIC_EXPONENT = 65537

PRIVATE_KEY_NAME = "private_key.pem"
PUBLIC_KEY_NAME = "public_key.pem"


class KeyLoadError(Exception):
    """Raised when a key file cannot be loaded."""


def generate_keypair(password: str, out_dir: str) -> tuple[str, str]:
    """Create an RSA key pair and return (private_path, public_path).

    The private key is encrypted with the password. Existing key files
    are never overwritten.
    """
    if not password:
        raise ValueError("Password must not be empty.")

    directory = Path(out_dir)
    directory.mkdir(parents=True, exist_ok=True)
    private_path = directory / PRIVATE_KEY_NAME
    public_path = directory / PUBLIC_KEY_NAME

    if private_path.exists() or public_path.exists():
        raise FileExistsError("Key files already exist in this folder.")

    private_key = rsa.generate_private_key(
        public_exponent=PUBLIC_EXPONENT,
        key_size=KEY_SIZE,
    )

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.BestAvailableEncryption(
            password.encode("utf-8")
        ),
    )
    public_pem = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )

    with open(private_path, "xb") as file:
        file.write(private_pem)
    with open(public_path, "xb") as file:
        file.write(public_pem)

    return str(private_path), str(public_path)