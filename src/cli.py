"""Command-line interface for the digital signature system."""

import argparse
import sys
from getpass import getpass

from src.key_manager import (
    KeyLoadError,
    fingerprint,
    generate_keypair,
    load_private_key,
    load_public_key,
)
from src.signer import sha256_file, sign_file
from src.validators import (
    ValidationError,
    require_existing_file,
    require_extension,
    require_password,
)
from src.verifier import verify_file


def run_keygen(args) -> int:
    """Ask for a password twice and create a new key pair."""
    password = getpass("New password: ")
    require_password(password, getpass("Confirm password: "))

    private_path, public_path = generate_keypair(password, args.out_dir)
    print(f"Private key: {private_path}")
    print(f"Public key:  {public_path}")
    print(f"Fingerprint: {fingerprint(load_public_key(public_path))}")
    return 0


def run_sign(args) -> int:
    """Sign a file with a password-protected private key."""
    require_existing_file(args.file, "File")
    require_existing_file(args.private_key, "Private key")
    out_sig = args.out or args.file + ".sig"
    # Prevents overwriting a key or document by mistake.
    require_extension(out_sig, [".sig"])

    private_key = load_private_key(args.private_key, getpass("Password: "))
    print(f"Signature: {sign_file(args.file, private_key, out_sig)}")
    print(f"SHA-256:   {sha256_file(args.file)}")
    return 0


def run_verify(args) -> int:
    """Check a signature. Exit code 0 means valid, 1 means invalid."""
    require_existing_file(args.file, "File")
    require_existing_file(args.signature, "Signature")
    require_existing_file(args.public_key, "Public key")

    public_key = load_public_key(args.public_key)
    print(f"Fingerprint: {fingerprint(public_key)}")
    if verify_file(args.file, args.signature, public_key):
        print("VALID")
        return 0
    print("INVALID - file modified or wrong key")
    return 1


def run_hash(args) -> int:
    """Print the SHA-256 digest of a file."""
    require_existing_file(args.file, "File")
    print(sha256_file(args.file))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Digital signature tool")
    commands = parser.add_subparsers(dest="command", required=True)

    keygen = commands.add_parser("keygen", help="create a new key pair")
    keygen.add_argument("out_dir", help="folder for the key files")
    keygen.set_defaults(handler=run_keygen)

    sign = commands.add_parser("sign", help="sign a file")
    sign.add_argument("file")
    sign.add_argument("private_key")
    sign.add_argument("--out", help="signature path (default: FILE.sig)")
    sign.set_defaults(handler=run_sign)

    verify = commands.add_parser("verify", help="verify a signature")
    verify.add_argument("file")
    verify.add_argument("signature")
    verify.add_argument("public_key")
    verify.set_defaults(handler=run_verify)

    hash_cmd = commands.add_parser("hash", help="show the SHA-256 of a file")
    hash_cmd.add_argument("file")
    hash_cmd.set_defaults(handler=run_hash)

    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.handler(args)
    except (ValidationError, KeyLoadError, ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())