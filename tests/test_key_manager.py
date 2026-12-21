"""Tests for src/key_manager.py (covers T6 and T7)."""

import secrets

import pytest

from src.key_manager import (
    KeyLoadError,
    fingerprint,
    generate_keypair,
    load_private_key,
    load_public_key,
)


@pytest.fixture(scope="module")
def keys(tmp_path_factory):
    """One key pair shared by the tests, with a random password."""
    password = secrets.token_urlsafe(16)
    folder = tmp_path_factory.mktemp("keys")
    private_path, public_path = generate_keypair(password, str(folder))
    return private_path, public_path, password


def test_load_keys_with_correct_password(keys):
    private_path, public_path, password = keys
    private_key = load_private_key(private_path, password)
    public_key = load_public_key(public_path)
    assert private_key.key_size == 3072
    assert fingerprint(private_key.public_key()) == fingerprint(public_key)


@pytest.mark.parametrize("bad_password", ["wrong-password", "", None])
def test_wrong_or_missing_password(keys, bad_password):
    private_path, _, _ = keys
    with pytest.raises(KeyLoadError):
        load_private_key(private_path, bad_password)


@pytest.mark.parametrize("loader", ["private", "public"])
def test_corrupted_pem(tmp_path, loader):
    bad_file = tmp_path / "bad.pem"
    bad_file.write_text("not a key")
    with pytest.raises(KeyLoadError):
        if loader == "private":
            load_private_key(str(bad_file), "some-password")
        else:
            load_public_key(str(bad_file))


def test_private_key_loaded_as_public(keys):
    private_path, _, _ = keys
    with pytest.raises(KeyLoadError):
        load_public_key(private_path)


def test_missing_file(tmp_path):
    with pytest.raises(KeyLoadError, match="not found"):
        load_public_key(str(tmp_path / "missing.pem"))


def test_fingerprint_is_stable(keys):
    _, public_path, _ = keys
    first = fingerprint(load_public_key(public_path))
    second = fingerprint(load_public_key(public_path))
    assert first == second
    assert len(first.split(":")) == 32


def test_empty_password_is_rejected(tmp_path):
    with pytest.raises(ValueError):
        generate_keypair("", str(tmp_path))


def test_existing_keys_are_not_overwritten(keys):
    private_path, _, password = keys
    folder = private_path.rsplit("private_key.pem", 1)[0]
    with pytest.raises(FileExistsError):
        generate_keypair(password, folder)