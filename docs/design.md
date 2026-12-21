# Design

## Modules

```mermaid
flowchart TD
    GUI[gui.py] --> KM[key_manager.py]
    GUI --> S[signer.py]
    GUI --> V[verifier.py]
    GUI --> VAL[validators.py]
    CLI[cli.py] --> KM
    CLI --> S
    CLI --> V
    CLI --> VAL
    V --> S
    S --> CFG[crypto_config.py]
    V --> CFG
    S --> VAL
```

## Signing flow

```mermaid
flowchart TD
    A[Select file and private key] --> B[Enter password]
    B --> C{Key loads?}
    C -- No --> E[Show error]
    C -- Yes --> H[SHA-256 in 64 KB chunks]
    H --> P[Sign digest with RSA-PSS]
    P --> O[Write .sig file]
```

## Verification flow

```mermaid
flowchart TD
    A[Select file, .sig and public key] --> B{Inputs readable?}
    B -- No --> E[Show error]
    B -- Yes --> H[SHA-256 in 64 KB chunks]
    H --> C{RSA-PSS signature matches?}
    C -- Yes --> OK[VALID]
    C -- No --> NO[INVALID]
```

## Design decisions
- Cryptographic settings are kept in one module, `crypto_config.py`.
- The user interfaces call the core modules and contain no cryptography of their own.
- An invalid signature is a normal result (`False`); a missing file is an error.
- Existing key files are never overwritten.