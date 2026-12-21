"""Shared pytest fixtures.

Test keys are generated once per test session (RSA generation is slow)
and only kept in memory. Test files are written to pytest's temporary
folder, so nothing is left in the repository.
"""

import pytest
from cryptography.hazmat.primitives.asymmetric import rsa

from src.crypto_config import KEY_SIZE


def _new_private_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=KEY_SIZE)


@pytest.fixture(scope="session")
def private_key():
    """The signer's private key (e.g. Ali)."""
    return _new_private_key()


@pytest.fixture(scope="session")
def public_key(private_key):
    """The public key that matches private_key."""
    return private_key.public_key()


@pytest.fixture(scope="session")
def other_public_key():
    """A public key from a different key pair (e.g. Mallory)."""
    return _new_private_key().public_key()


@pytest.fixture
def sample_file(tmp_path):
    path = tmp_path / "contract.txt"
    path.write_bytes(b"Ali agrees to deliver the project report on Friday.\n")
    return path


@pytest.fixture
def empty_file(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_bytes(b"")
    return path


@pytest.fixture
def large_file(tmp_path):
    """A 3 MB file, larger than many hashing chunks."""
    path = tmp_path / "large.bin"
    path.write_bytes(bytes(range(256)) * (3 * 1024 * 4))
    return path
