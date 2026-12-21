"""RSA key management: generation, loading and fingerprints."""

from pathlib import Path
from cryptography.exceptions import UnsupportedAlgorithm
from cryptography.hazmat.primitives import hashes, serialization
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


def _read_key_file(path: str) -> bytes:
    """Read a key file, turning file system errors into KeyLoadError."""
    try:
        return Path(path).read_bytes()
    except FileNotFoundError:
        raise KeyLoadError("Key file not found.") from None
    except OSError:
        raise KeyLoadError("Key file could not be read.") from None


def load_private_key(path: str, password: str):
    """Load a password-protected RSA private key."""
    data = _read_key_file(path)
    try:
        key = serialization.load_pem_private_key(
            data,
            password=password.encode("utf-8") if password else None,
        )
    except TypeError:
        raise KeyLoadError(
            "A password is required, or the key is not encrypted."
        ) from None
    except (ValueError, UnsupportedAlgorithm):
        raise KeyLoadError(
            "Wrong password or invalid private key file."
        ) from None

    if not isinstance(key, rsa.RSAPrivateKey):
        raise KeyLoadError("The file is not an RSA private key.")
    return key


def load_public_key(path: str):
    """Load an RSA public key."""
    data = _read_key_file(path)
    try:
        key = serialization.load_pem_public_key(data)
    except (ValueError, UnsupportedAlgorithm):
        raise KeyLoadError("Invalid public key file.") from None

    if not isinstance(key, rsa.RSAPublicKey):
        raise KeyLoadError("The file is not an RSA public key.")
    return key


def fingerprint(public_key) -> str:
    """Return the SHA-256 fingerprint of a public key as "ab:cd:..."."""
    der = public_key.public_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    digest = hashes.Hash(hashes.SHA256())
    digest.update(der)
    return digest.finalize().hex(":")