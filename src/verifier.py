"""RSA-PSS signature verification.

verify_file answers one question: does this signature match this file
and this public key? An invalid signature is a normal result (False),
not an error. Missing or unreadable files are errors (OSError), so they
are never confused with a failed verification.
"""

from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import rsa, utils

from src.crypto_config import HASH_ALGORITHM, PSS_PADDING
from src.signer import digest_file


def verify_file(file_path: str, sig_path: str, public_key) -> bool:
    """Return True if the signature is valid for the file, otherwise False.

    Raises FileNotFoundError / OSError if a file cannot be read and
    TypeError if public_key is not an RSA public key.
    """
    # Anyone can verify, but only with the signer's PUBLIC key.
    if not isinstance(public_key, rsa.RSAPublicKey):
        raise TypeError("An RSA public key is required for verification.")

    # These two reads are deliberately outside the try block:
    # a missing file should raise FileNotFoundError, not return False.
    signature = Path(sig_path).read_bytes()
    digest = digest_file(file_path)  # same hashing as signer.py

    try:
        # Settings must match signing exactly (same padding, same hash),
        # which is why both modules import them from crypto_config.
        public_key.verify(
            signature,
            digest,
            PSS_PADDING,
            utils.Prehashed(HASH_ALGORITHM()),
        )
    except InvalidSignature:
        # One exception covers every failure case: the file was modified,
        # the .sig file was modified or truncated, or it was signed with
        # a different private key. We cannot (and need not) tell which.
        return False
    return True
