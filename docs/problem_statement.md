
# Digital Signature Verification System

## 1. Problem Statement

Digital files may be modified during storage or transmission without the recipient noticing the changes. Traditional file hashing can help detect modifications, but it cannot independently verify the identity of the sender.

This project addresses these security concerns by developing a desktop application that combines RSA digital signatures with SHA-256 hashing. The system allows users to sign files using a private key and verify their signatures using the corresponding public key.

## 2. Target Users

The application is intended for:

- Students exchanging academic documents.
- Lecturers verifying submitted files.
- Small teams sharing important documents.

## 3. Project Objectives

- Generate RSA key pairs with a key size of 3072 bits.
- Store private keys in password-protected PEM files.
- Generate digital signatures using RSA-PSS and SHA-256.
- Verify file integrity and signature authenticity.
- Detect modified files, incorrect public keys, and corrupted signatures.
- Validate user inputs and display meaningful error messages.
- Protect passwords and private key contents from unnecessary exposure.
- Complete the nine planned test scenarios.

## 4. User Interface Design

The desktop application uses Python Tkinter and contains three main tabs.

### Generate Keys

Allows users to select an output directory, enter and confirm a password, generate RSA key pairs, and view the public key fingerprint.

### Sign

Allows users to select a file and private key, enter the password, generate a digital signature, and view the file's SHA-256 hash.

### Verify

Allows users to select a file, signature, and public key. The application displays the verification result as VALID or INVALID using green and red indicators.

## 5. Project Scope

The application is designed as a local educational prototype focusing on integrity and authentication. File encryption, network communication, database integration, and public key infrastructure are outside the project scope.
