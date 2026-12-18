import importlib.util
import secrets


def test_full_signature_workflow(tmp_path):
    """T9: generate, sign, verify, modify, and verify again."""
    required_modules = ("src.key_manager", "src.signer", "src.verifier")
    missing = [
        name for name in required_modules
        if importlib.util.find_spec(name) is None
    ]
    if missing:
        import pytest
        pytest.skip("Integration pending: required team modules are missing")

    from src.key_manager import generate_keypair, load_private_key, load_public_key
    from src.signer import sign_file
    from src.verifier import verify_file

    password = secrets.token_urlsafe(16)
    private_path, public_path = generate_keypair(password, str(tmp_path))
    private_key = load_private_key(private_path, password)
    public_key = load_public_key(public_path)

    file_path = tmp_path / "sample.txt"
    signature_path = tmp_path / "sample.txt.sig"
    file_path.write_bytes(b"Original document")

    sign_file(str(file_path), private_key, str(signature_path))
    assert signature_path.is_file()
    assert verify_file(str(file_path), str(signature_path), public_key) is True

    file_path.write_bytes(b"Modified document")
    assert verify_file(str(file_path), str(signature_path), public_key) is False
