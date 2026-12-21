"""File hashing for signing and verification.

Files are hashed with SHA-256 in small chunks.
"""

from cryptography.hazmat.primitives import hashes

from src.crypto_config import CHUNK_SIZE, HASH_ALGORITHM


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
