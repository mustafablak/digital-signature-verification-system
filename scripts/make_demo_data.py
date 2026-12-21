"""Create fictional sample data for the demonstration.

Run from the project root:  python -m scripts.make_demo_data
"""

import sys
from getpass import getpass
from pathlib import Path

from src.key_manager import generate_keypair, load_private_key
from src.signer import sign_file
from src.validators import ValidationError, require_password

DEMO_DIR = Path("sample_data")
USERS = ("ali", "ayse", "mallory")
ORIGINAL_TEXT = "Ali agrees to pay Ayse 100 TL.\n"
TAMPERED_TEXT = "Ali agrees to pay Ayse 900 TL.\n"


def make_demo_data(password: str, out_dir: Path = DEMO_DIR) -> None:
    """Create keys for three users, a signed document and a tampered copy."""
    if out_dir.exists():
        raise FileExistsError(f"Delete the '{out_dir}' folder first.")

    keys = {
        name: generate_keypair(password, str(out_dir / name))
        for name in USERS
    }

    original = out_dir / "contract.txt"
    tampered = out_dir / "contract_tampered.txt"
    original.write_text(ORIGINAL_TEXT, encoding="utf-8")
    tampered.write_text(TAMPERED_TEXT, encoding="utf-8")

    ali_private_key = load_private_key(keys["ali"][0], password)
    sign_file(str(original), ali_private_key, f"{original}.sig")


def main() -> int:
    try:
        password = getpass("Password for demo keys: ")
        require_password(password, getpass("Confirm password: "))
        make_demo_data(password)
    except (ValidationError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(f"Demo data created in '{DEMO_DIR}'.")
    return 0


if __name__ == "__main__":
    sys.exit(main())