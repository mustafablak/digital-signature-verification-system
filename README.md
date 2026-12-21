# Digital Signature Verification System

SENG421 - Information and Software Security, Project 22.

An educational local desktop application for digital signature generation and verification. The design combines RSA-3072, RSA-PSS and SHA-256.

## Development status

The GUI currently uses temporary API stubs. Real key generation, signing, verification and input validation require the team modules. Simulation results are not cryptographic evidence.

## Installation

Requires Python 3.10 or newer, with Tkinter available.

```bash
python -m pip install cryptography pytest
```

## Run

From the project root:

```bash
python -m tkinter
python -m src.gui
```

The application has three tabs: Generate Keys, Sign and Verify. The CLI will be provided by Member 1.

## Tests

```bash
python -m pytest -v
```

GUI logic can be tested without opening a window. The integration test is skipped until the required cryptography modules are available.

## Project structure

- `src/`: GUI and team application modules
- `tests/`: GUI logic, integration and other team tests
- `docs/`: report sections and user guide
- `screenshots/`: application screenshots
- `scripts/`: planned demonstration data generation

## Security and limitations

Never commit passwords or private keys. Private keys are intended to be encrypted at rest after integration. Verification checks a signature against a given public key; the recipient must obtain that key from a trusted source. This prototype does not offer file encryption, PKI, online communication or database integration.
