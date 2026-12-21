"""Command-line interface for the digital signature system."""

import argparse
import sys
from getpass import getpass

from src.key_manager import (
    fingerprint,
    generate_keypair,
    load_public_key,
)


def run_keygen(args) -> int:
    """Ask for a password twice and create a new key pair."""
    password = getpass("New password: ")
    if password != getpass("Confirm password: "):
        print("Error: passwords do not match.", file=sys.stderr)
        return 1

    private_path, public_path = generate_keypair(password, args.out_dir)
    print(f"Private key: {private_path}")
    print(f"Public key:  {public_path}")
    print(f"Fingerprint: {fingerprint(load_public_key(public_path))}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Digital signature tool")
    commands = parser.add_subparsers(dest="command", required=True)

    keygen = commands.add_parser("keygen", help="create a new key pair")
    keygen.add_argument("out_dir", help="folder for the key files")
    keygen.set_defaults(handler=run_keygen)

    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.handler(args)
    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())