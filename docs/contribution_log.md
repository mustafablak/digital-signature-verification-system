# Project Contribution Log

**Project:** Digital Signature Verification System (Project 22)  
**Course:** SENG421 - Information and Software Security

## Member 3 - Şeymanur Karakurt (221504002)

**Role:** Desktop GUI, integration testing, and user documentation  
**Branch:** `feat/gui`

### Development contributions

- Prepared the shared repository structure and initial Tkinter interface.
- Implemented the Generate Keys, Sign, and Verify tabs using temporary API stubs aligned with the shared function contract.
- Added file and folder selection dialogs, password masking and clearing, result presentation, and a busy indicator.
- Improved the desktop interface layout and added GUI-independent result and error-message helpers.
- Prepared the T9 integration test and six GUI logic tests.
- Prepared the problem statement, README, user guide draft, and AI usage disclosure.

### Git evidence

The following commits were visible in the branch history when this log was prepared.

| Commit | Description |
|---|---|
| `1f5a29f` | Initialize project structure and Git configuration |
| `1eb55f4` | Create initial Tkinter GUI with three tabs |
| `c858201` | Add GUI skeleton with stubs |
| `56a56f1` | Add Generate Keys tab |
| `80b50ff` | Add Sign tab |
| `7dd8f56` | Add Verify tab with result view |
| `c05483d` | Write problem statement |
| `f04f359` | Add busy indicator and field clearing |
| `da514ef` | Add integration test |
| `ba82bd0` | Write README |
| `740087c` | Write user guide draft |
| `d7e8782` | Add AI usage disclosure |
| `df8c320` | Add GUI logic tests |

### Testing evidence

The local pytest run collected seven tests: six GUI logic tests passed, and the T9 integration test was skipped because the required team modules were not available. The reported duration was 0.32 seconds. The GUI was also launched locally in simulation mode.

| Test | Status |
|---|---|
| VALID result text and color | Passed |
| INVALID result text and color | Passed |
| Validation error message | Passed |
| Key error message | Passed |
| File error reason mapping | Passed |
| Unexpected error reason mapping | Passed |
| T9 end-to-end cryptographic workflow | Pending integration (skipped) |

### Demonstration role and remaining work

The planned demonstration covers the problem definition, three GUI tabs, and explanation of the interface and integration test. Final integration with the other members' modules, end-to-end testing, screenshots, user guide updates, demonstration recording, and final report assembly are pending. Simulation results must not be presented as actual cryptographic verification.

## Member 1 - Key management and CLI

**Name:** Mustafa Ablak  
**Branch:** `feat/keys`

### Development contributions
- Key generation, loading and fingerprint (`key_manager.py`).
- CLI with keygen, sign, verify and hash commands (`cli.py`).
- Demo data generator (`scripts/make_demo_data.py`).
- Connected key management to the GUI.
- Security concept and design documents.

### Git evidence
| Commit | Description |
|---|---|
| `e5ede74` | Add RSA key pair generation with encrypted PEM |
| `e0ed446` | Add key loading with KeyLoadError |
| `0bdde6f` | Add public key fingerprint |
| `4396c7c` | Add tests for key manager |
| `0c685f0` | Add CLI keygen command |
| `f9f4957` | Add CLI sign/verify/hash commands |
| `18f7850` | Add CLI tests |
| `5c7a622` | Add demo data generator script |
| `1e6bb91` | Wire key generation into GUI |
| `4ae7faa` | Write security concept section |
| `316330b` | Add design diagrams |

### Testing evidence
Tests for the key manager (T6, T7) and the CLI are in `tests/`. The full local
run reported 60 passed.

### Demonstration role
Security concept, key generation, and the CLI as a backup demo.

## Member 2 - Signing, verification, and validation

Pending: Member 2 should document their implemented features, actual commits, tests, and demonstration role.
