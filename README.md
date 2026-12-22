# Digital Signature Verification System

SENG421 - Information and Software Security, Project 22.

An educational desktop and command-line application that signs local files and verifies their signatures using RSA-3072, RSA-PSS and SHA-256. It checks integrity (the file has not changed) and authentication (the signature was made with the matching private key). It does not encrypt files.

## Features
- RSA-3072 key generation with a password-encrypted private key (PKCS#8 PEM).
- File signing with RSA-PSS over a SHA-256 digest; large files are read in 64 KB chunks.
- Signature verification with a VALID or INVALID result.
- SHA-256 public key fingerprint.
- Tkinter GUI with three tabs: Generate Keys, Sign and Verify.
- Command-line interface and demonstration data generator.
- Input validation with short error messages.

## Installation
Requires Python 3.10 or newer with Tkinter.

```bash
git clone https://github.com/seymakrkrt3334/digital-signature-verification-system.git
cd digital-signature-verification-system
python -m pip install cryptography pytest
```

## Usage
Run all commands from the project root.

### Graphical interface
```bash
python -m src.gui
```

### Command line
```bash
python -m src.cli keygen my_keys
python -m src.cli sign document.txt my_keys/private_key.pem
python -m src.cli verify document.txt document.txt.sig my_keys/public_key.pem
python -m src.cli hash document.txt
```
Passwords are asked interactively and must have at least 8 characters when keys are created. Exit code 0 means success; 1 means an error or an invalid signature.

### Demonstration data
```bash
python -m scripts.make_demo_data
```
This creates `sample_data/` with keys for Ali, Ayse and Mallory, a signed contract and a modified copy.

## Tests
```bash
python -m pytest -v
```
The suite has 60 tests covering signing and verification, input validation, key management, the CLI, GUI helper functions and one end-to-end workflow.

## Project structure

| Path | Content |
|---|---|
| `src/key_manager.py` | Key generation, loading and fingerprints |
| `src/signer.py`, `src/verifier.py` | Signing and verification |
| `src/validators.py` | Input validation |
| `src/crypto_config.py` | Shared cryptographic settings |
| `src/gui.py`, `src/cli.py` | User interfaces |
| `scripts/` | Demonstration data generator |
| `tests/` | Automated tests |
| `docs/` | Problem statement, design, security concept, user guide, contribution log |

## Security and limitations
- Never commit passwords or private keys.
- Obtain the signer's public key from a trusted source and compare its fingerprint.
- There is no PKI, certificate, trusted timestamp or key revocation.
- The maximum PSS salt length follows RFC 8017 but is not approved under FIPS 186-5.
- This is an educational prototype. It has not been security audited and is not production-ready.

## Team

| Member | Responsibility |
|---|---|
| Mustafa Ablak | Key management, CLI, demo data |
| İlke Çerçi | Signing, verification, input validation |
| Şeymanur Karakurt | Graphical interface, integration test, user documentation |
