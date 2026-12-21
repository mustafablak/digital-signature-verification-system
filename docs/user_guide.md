# User Guide

## Development status

The current GUI displays simulation results. The following workflow describes the intended application after real module integration. Simulated outputs do not create or verify cryptographic files.

## Generate Keys

1. Open the Generate Keys tab.
2. Select an output folder with Browse.
3. Enter and confirm a password of at least eight characters.
4. Click Generate Keys.
5. Review the private/public key file paths and public key fingerprint.

Keep the private key and its password secure. Share the public key only through a trusted channel.

## Sign a File

1. Open the Sign tab.
2. Select a file and its corresponding private key.
3. Enter the private key password.
4. Click Sign File and select the destination for the signature file.
5. Review the resulting signature path and SHA-256 hash.

## Verify a Signature

1. Open the Verify tab.
2. Select the file, signature file (.sig), and trusted public key (.pem).
3. Click Verify Signature.
4. After integration, VALID indicates that the signature matches the selected file and public key. INVALID indicates that the signature does not match; the file, signature or public key may be incorrect.

A missing file or malformed key is an input error rather than an authenticity result.

## Screenshot evidence

Capture the three tabs after integration, including a successful verification and a tampered-file result. Do not capture passwords or private key contents.
