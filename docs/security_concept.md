# Security Concept

## Goal
A recipient checks that a file was signed with the sender's private key and
has not been changed since. The file is **not encrypted**, so this system does
not provide confidentiality.

## RSA key pair
We use RSA-3072 (about 128-bit security) with public exponent 65537.
The private key signs and stays with its owner. The public key verifies and
can be shared.

## Hash-then-sign
The file is hashed with SHA-256 in 64 KB chunks, and the 32-byte digest is
signed. RSA cannot sign a large file directly. Changing the file changes the
digest, so the old signature no longer matches.

## Why RSA-PSS
PSS adds a random salt, so signing the same file twice gives different
signatures. It has a stronger security proof than the older PKCS#1 v1.5
signature padding. We use SHA-256, MGF1-SHA256 and the maximum salt length.

## Security properties

| Property | Provided by | Condition |
|---|---|---|
| Integrity | SHA-256 digest inside the signature | - |
| Authentication | Verification with the sender's public key | The public key is really the sender's |
| Non-repudiation (limited) | Only the private key can create the signature | The private key was not shared or stolen |

## Private key protection
The private key is stored as a password-encrypted PKCS#8 PEM file. Passwords
are not stored, and are read without echo (CLI) or masked (GUI). A weak or
stolen password still puts the key at risk.

## Trusting the public key
The system does not prove who owns a public key. The recipient should compare
its SHA-256 fingerprint with the sender through a trusted channel.

## Limitations
- No PKI or certificates: identities are not verified.
- No trusted timestamp: the signing time cannot be proven.
- No key revocation: a stolen key cannot be cancelled.
- Non-repudiation here is technical only, not a legal guarantee.
- This is a local educational prototype and has not been security audited.