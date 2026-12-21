"""Shared cryptographic settings for signing and verification.

Every module that signs or verifies must use these values, so that a
signature created by one part of the application can be verified by
another part.
"""

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding

# RSA key size in bits. 3072 bits gives roughly 128-bit security.
KEY_SIZE = 3072

# Hash algorithm used for file digests and inside the signature scheme.
HASH_ALGORITHM = hashes.SHA256

# RSA-PSS padding. PSS adds a random salt to every signature, which makes
# it the recommended RSA signature scheme compared to PKCS#1 v1.5.
# MGF1 is the mask generation function PSS requires; it uses SHA-256 too.
PSS_PADDING = padding.PSS(
    mgf=padding.MGF1(HASH_ALGORITHM()),
    salt_length=padding.PSS.MAX_LENGTH,
)

# Files are hashed in 64 KB pieces so large files never have to fit in memory.
CHUNK_SIZE = 64 * 1024

SIGNATURE_EXTENSION = ".sig"
