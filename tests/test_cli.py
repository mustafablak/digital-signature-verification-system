"""Tests for src/cli.py: exit codes and messages of each command."""

import secrets

import pytest

from src import cli


@pytest.fixture
def password(monkeypatch):
    """Answer every password prompt with the same random password."""
    value = secrets.token_urlsafe(16)
    monkeypatch.setattr(cli, "getpass", lambda prompt: value)
    return value


@pytest.fixture
def signed(tmp_path, password):
    """Create keys and a signed file using only CLI commands."""
    document = tmp_path / "doc.txt"
    document.write_text("original")
    assert cli.main(["keygen", str(tmp_path)]) == 0
    private_key = str(tmp_path / "private_key.pem")
    assert cli.main(["sign", str(document), private_key]) == 0
    return document, f"{document}.sig", str(tmp_path / "public_key.pem")


def test_verify_valid_signature(signed, capsys):
    document, signature, public_key = signed
    assert cli.main(["verify", str(document), signature, public_key]) == 0
    assert "VALID" in capsys.readouterr().out


def test_verify_modified_file(signed, capsys):
    document, signature, public_key = signed
    document.write_text("changed")
    assert cli.main(["verify", str(document), signature, public_key]) == 1
    assert "INVALID" in capsys.readouterr().out


def test_sign_with_wrong_password(signed, tmp_path, monkeypatch, capsys):
    document, _, _ = signed
    monkeypatch.setattr(cli, "getpass", lambda prompt: "wrong-password")
    private_key = str(tmp_path / "private_key.pem")
    assert cli.main(["sign", str(document), private_key]) == 1
    assert "Wrong password" in capsys.readouterr().err


def test_keygen_rejects_short_password(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "getpass", lambda prompt: "short")
    assert cli.main(["keygen", str(tmp_path)]) == 1
    assert not (tmp_path / "private_key.pem").exists()


def test_hash_command(tmp_path, capsys):
    document = tmp_path / "doc.txt"
    document.write_bytes(b"abc")
    assert cli.main(["hash", str(document)]) == 0
    assert capsys.readouterr().out.startswith("ba7816bf")


def test_missing_file(tmp_path, capsys):
    assert cli.main(["hash", str(tmp_path / "missing.txt")]) == 1
    assert "not found" in capsys.readouterr().err