import tkinter as tk
from tkinter import ttk, messagebox

from pathlib import Path


# Temporary API stubs for GUI development

class KeyLoadError(Exception):
    pass


class ValidationError(Exception):
    pass


def generate_keypair(password: str, out_dir: str) -> tuple[str, str]:
    return (
        str(Path(out_dir) / "private_key.pem"),
        str(Path(out_dir) / "public_key.pem")
    )


def load_private_key(path: str, password: str):
    return object()


def load_public_key(path: str):
    return object()


def fingerprint(public_key) -> str:
    return ":".join(["00"] * 32)


def sha256_file(path: str) -> str:
    return "0" * 64


def sign_file(file_path: str, private_key, out_sig: str) -> str:
    return out_sig


def verify_file(file_path: str, sig_path: str, public_key) -> bool:
    return False


def require_existing_file(path, label):
    pass


def require_password(pw, confirm=None):
    pass


def require_output_dir(path):
    pass


def require_extension(path, allowed):
    pass

def show_placeholder():
    messagebox.showinfo(
        "Information",
        "This feature is not implemented yet."
    )


def main():
    root = tk.Tk()
    root.title("Digital Signature Verification System")
    root.geometry("800x500")

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=15, pady=15)

    # Generate Keys tab
    generate_tab = ttk.Frame(notebook)
    notebook.add(generate_tab, text="Generate Keys")

    ttk.Label(
        generate_tab, text="Generate RSA Key Pair"
    ).pack(pady=20)

    ttk.Button(
        generate_tab,
        text="Generate Keys",
        command=show_placeholder
    ).pack(pady=10)

    # Sign tab
    sign_tab = ttk.Frame(notebook)
    notebook.add(sign_tab, text="Sign")

    ttk.Label(
        sign_tab, text="Sign a File"
    ).pack(pady=20)

    ttk.Button(
        sign_tab,
        text="Sign File",
        command=show_placeholder
    ).pack(pady=10)

    # Verify tab
    verify_tab = ttk.Frame(notebook)
    notebook.add(verify_tab, text="Verify")

    ttk.Label(
        verify_tab, text="Verify a Digital Signature"
    ).pack(pady=20)

    ttk.Button(
        verify_tab,
        text="Verify Signature",
        command=show_placeholder
    ).pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()