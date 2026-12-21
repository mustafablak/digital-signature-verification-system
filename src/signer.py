"""File hashing and RSA-PSS signing.

The file is hashed with SHA-256 in small chunks, and the resulting digest
is signed ("hash-then-sign"). Because the digest is computed by us,
utils.Prehashed tells the library not to hash it a second time.
"""

from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, utils

from src.crypto_config import CHUNK_SIZE, HASH_ALGORITHM, PSS_PADDING
from src.validators import ValidationError


def digest_file(path: str) -> bytes:
    """Return the raw SHA-256 digest of a file, reading it in chunks."""
    hasher = hashes.Hash(HASH_ALGORITHM())

    # Read 64 KB at a time instead of file.read() for the whole file.
    # A big video or ISO would otherwise be loaded into RAM completely.
    # The result is the same digest either way, only memory use differs.
    with open(path, "rb") as file:
        while chunk := file.read(CHUNK_SIZE):
            hasher.update(chunk)

    # 32 raw bytes. Verification compares this exact value,
    # so changing even one bit of the file gives a different digest.
    return hasher.finalize()


def sha256_file(path: str) -> str:
    """Return the SHA-256 digest of a file as a hex string."""
    # Hex is only for showing the hash to the user (64 characters).
    # Signing uses the raw bytes from digest_file, not this string.
    return digest_file(path).hex()


def sign_file(file_path: str, private_key, out_sig: str) -> str:
    """Sign a file with an RSA private key and write the signature.

    The signature is stored as raw bytes in out_sig.
    Returns the path of the written signature file.
    """
    # Only the owner's private key can create a signature.
    # Passing a public key here is a programming mistake, so fail early.
    if not isinstance(private_key, rsa.RSAPrivateKey):
        raise TypeError("An RSA private key is required for signing.")

    # If the user picks the document itself as the output path,
    # the original file would be replaced by the signature and lost.
    if Path(out_sig).resolve() == Path(file_path).resolve():
        raise ValidationError(
            "Signature file must be different from the file being signed."
        )

    digest = digest_file(file_path)

    # RSA cannot sign a whole file directly (max ~384 bytes for 3072-bit),
    # so we sign the 32-byte digest. Prehashed means "this is already a
    # SHA-256 digest, do not hash it again".
    signature = private_key.sign(
        digest,
        PSS_PADDING,
        utils.Prehashed(HASH_ALGORITHM()),
    )

    # Raw bytes, no extra format. A 3072-bit key always gives 384 bytes.
    with open(out_sig, "wb") as file:
        file.write(signature)
    return str(out_sig)
