"""Tests for hashing, signing and verification (T1-T5 and error cases)."""

import hashlib

import pytest

from src.signer import sha256_file, sign_file
from src.validators import ValidationError
from src.verifier import verify_file


def _sign(path, private_key):
    sig_path = str(path) + ".sig"
    sign_file(str(path), private_key, sig_path)
    return sig_path


# ---------- hashing ----------

def test_sha256_known_vector(tmp_path):
    path = tmp_path / "abc.txt"
    path.write_bytes(b"abc")
    assert sha256_file(str(path)) == (
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )


def test_sha256_large_file_matches_hashlib(large_file):
    expected = hashlib.sha256(large_file.read_bytes()).hexdigest()
    assert sha256_file(str(large_file)) == expected


# ---------- T1: normal operation ----------

def test_t1_sign_then_verify_is_valid(sample_file, private_key, public_key):
    sig_path = _sign(sample_file, private_key)
    assert verify_file(str(sample_file), sig_path, public_key) is True


def test_signature_has_key_length(sample_file, private_key):
    sig_path = _sign(sample_file, private_key)
    with open(sig_path, "rb") as file:
        assert len(file.read()) == private_key.key_size // 8  # 384 bytes


def test_pss_signatures_are_randomized(sample_file, private_key, public_key, tmp_path):
    """PSS uses a random salt: same file, different signatures, both valid."""
    sig_a = str(tmp_path / "a.sig")
    sig_b = str(tmp_path / "b.sig")
    sign_file(str(sample_file), private_key, sig_a)
    sign_file(str(sample_file), private_key, sig_b)
    with open(sig_a, "rb") as a, open(sig_b, "rb") as b:
        assert a.read() != b.read()
    assert verify_file(str(sample_file), sig_a, public_key) is True
    assert verify_file(str(sample_file), sig_b, public_key) is True


# ---------- T2: integrity ----------

def test_t2_modified_file_is_invalid(sample_file, private_key, public_key):
    sig_path = _sign(sample_file, private_key)
    data = bytearray(sample_file.read_bytes())
    data[0] ^= 0x01  # change a single bit of the first byte
    sample_file.write_bytes(bytes(data))
    assert verify_file(str(sample_file), sig_path, public_key) is False


def test_t2_appended_data_is_invalid(sample_file, private_key, public_key):
    sig_path = _sign(sample_file, private_key)
    with open(sample_file, "ab") as file:
        file.write(b" ")
    assert verify_file(str(sample_file), sig_path, public_key) is False


# ---------- T3: authentication ----------

def test_t3_wrong_public_key_is_invalid(sample_file, private_key, other_public_key):
    sig_path = _sign(sample_file, private_key)
    assert verify_file(str(sample_file), sig_path, other_public_key) is False


# ---------- T4: tampered signature ----------

def test_t4_modified_signature_is_invalid(sample_file, private_key, public_key):
    sig_path = _sign(sample_file, private_key)
    with open(sig_path, "rb") as file:
        signature = bytearray(file.read())
    signature[10] ^= 0xFF
    with open(sig_path, "wb") as file:
        file.write(bytes(signature))
    assert verify_file(str(sample_file), sig_path, public_key) is False


@pytest.mark.parametrize("content", [b"", b"short", b"x" * 1000])
def test_t4_malformed_signature_is_invalid(sample_file, public_key, tmp_path, content):
    sig_path = tmp_path / "bad.sig"
    sig_path.write_bytes(content)
    assert verify_file(str(sample_file), str(sig_path), public_key) is False


# ---------- T5: different inputs ----------

def test_t5_empty_file(empty_file, private_key, public_key):
    sig_path = _sign(empty_file, private_key)
    assert verify_file(str(empty_file), sig_path, public_key) is True


def test_t5_large_file(large_file, private_key, public_key):
    sig_path = _sign(large_file, private_key)
    assert verify_file(str(large_file), sig_path, public_key) is True


# ---------- error handling ----------

def test_missing_file_raises_not_found(tmp_path, private_key, public_key):
    missing = str(tmp_path / "missing.txt")
    with pytest.raises(FileNotFoundError):
        sign_file(missing, private_key, missing + ".sig")
    with pytest.raises(FileNotFoundError):
        sha256_file(missing)


def test_missing_signature_raises_not_found(sample_file, public_key, tmp_path):
    with pytest.raises(FileNotFoundError):
        verify_file(str(sample_file), str(tmp_path / "missing.sig"), public_key)


def test_sign_rejects_public_key(sample_file, public_key):
    with pytest.raises(TypeError):
        sign_file(str(sample_file), public_key, str(sample_file) + ".sig")


def test_verify_rejects_private_key(sample_file, private_key):
    sig_path = _sign(sample_file, private_key)
    with pytest.raises(TypeError):
        verify_file(str(sample_file), sig_path, private_key)


def test_sign_refuses_to_overwrite_document(sample_file, private_key):
    original = sample_file.read_bytes()
    with pytest.raises(ValidationError):
        sign_file(str(sample_file), private_key, str(sample_file))
    assert sample_file.read_bytes() == original
