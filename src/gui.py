import tkinter as tk
from tkinter import ttk, messagebox, filedialog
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


def build_generate_tab(parent):
    output_dir = tk.StringVar()
    password = tk.StringVar()
    confirm_password = tk.StringVar()
    result = tk.StringVar()

    def browse_folder():
        folder = filedialog.askdirectory()

        if folder:
            output_dir.set(folder)

    def on_generate():
        result.set("")

        try:
            require_output_dir(output_dir.get())

            require_password(
                password.get(),
                confirm_password.get()
            )

            private_path, public_path = generate_keypair(
                password.get(),
                output_dir.get()
            )

            public_key = load_public_key(public_path)
            key_fingerprint = fingerprint(public_key)

            result.set(
                "Simulation only - no keys created.\n\n"
                f"Private key path: {private_path}\n"
                f"Public key path: {public_path}\n\n"
                f"Sample fingerprint:\n{key_fingerprint}"
            )

        except (ValidationError, KeyLoadError) as error:
            messagebox.showerror("Error", str(error))

        finally:
            password.set("")
            confirm_password.set("")

    ttk.Label(
        parent,
        text="Generate RSA Key Pair",
        font=("Arial", 16, "bold")
    ).grid(row=0, column=0, columnspan=3, pady=20)

    ttk.Label(
        parent, text="Output Folder:"
    ).grid(row=1, column=0, padx=10, pady=10, sticky="w")

    ttk.Entry(
        parent, textvariable=output_dir, width=45
    ).grid(row=1, column=1, padx=10)

    ttk.Button(
        parent, text="Browse", command=browse_folder
    ).grid(row=1, column=2, padx=10)

    ttk.Label(
        parent, text="Password:"
    ).grid(row=2, column=0, padx=10, pady=10, sticky="w")

    ttk.Entry(
        parent, textvariable=password, show="*", width=45
    ).grid(row=2, column=1, padx=10)

    ttk.Label(
        parent, text="Confirm Password:"
    ).grid(row=3, column=0, padx=10, pady=10, sticky="w")

    ttk.Entry(
        parent, textvariable=confirm_password, show="*", width=45
    ).grid(row=3, column=1, padx=10)

    ttk.Button(
        parent, text="Generate Keys", command=on_generate
    ).grid(row=4, column=0, columnspan=3, pady=20)

    ttk.Label(
        parent,
        textvariable=result,
        wraplength=680,
        justify="left"
    ).grid(row=5, column=0, columnspan=3, padx=15, pady=10)


def build_sign_tab(parent):
    file_path = tk.StringVar()
    private_key_path = tk.StringVar()
    password = tk.StringVar()
    result = tk.StringVar()

    def browse_file():
        path = filedialog.askopenfilename()
        if path:
            file_path.set(path)

    def browse_private_key():
        path = filedialog.askopenfilename(
            filetypes=[("PEM files", "*.pem")]
        )
        if path:
            private_key_path.set(path)

    def on_sign():
        result.set("")

        try:
            require_existing_file(file_path.get(), "File")

            require_existing_file(
                private_key_path.get(), "Private key"
            )

            require_extension(private_key_path.get(), [".pem"])
            require_password(password.get())

            private_key = load_private_key(
                private_key_path.get(),
                password.get()
            )

            signature_path = filedialog.asksaveasfilename(
                defaultextension=".sig",
                initialfile=Path(file_path.get()).name + ".sig",
                filetypes=[("Signature files", "*.sig")]
            )

            if not signature_path:
                return

            saved_path = sign_file(
                file_path.get(),
                private_key,
                signature_path
            )

            file_hash = sha256_file(file_path.get())

            result.set(
                "Simulation only - no signature created.\n\n"
                f"Signature path: {saved_path}\n\n"
                f"Sample SHA-256:\n{file_hash}"
            )

        except (ValidationError, KeyLoadError) as error:
            messagebox.showerror("Error", str(error))

        except OSError:
            messagebox.showerror(
                "Error", "Unable to access the selected file."
            )

        finally:
            password.set("")

    ttk.Label(
        parent,
        text="Sign a File",
        font=("Arial", 16, "bold")
    ).grid(row=0, column=0, columnspan=3, pady=20)

    ttk.Label(
        parent, text="File:"
    ).grid(row=1, column=0, padx=10, pady=10, sticky="w")

    ttk.Entry(
        parent, textvariable=file_path, width=45
    ).grid(row=1, column=1, padx=10)

    ttk.Button(
        parent, text="Browse", command=browse_file
    ).grid(row=1, column=2, padx=10)

    ttk.Label(
        parent, text="Private Key:"
    ).grid(row=2, column=0, padx=10, pady=10, sticky="w")

    ttk.Entry(
        parent, textvariable=private_key_path, width=45
    ).grid(row=2, column=1, padx=10)

    ttk.Button(
        parent, text="Browse", command=browse_private_key
    ).grid(row=2, column=2, padx=10)

    ttk.Label(
        parent, text="Password:"
    ).grid(row=3, column=0, padx=10, pady=10, sticky="w")

    ttk.Entry(
        parent, textvariable=password, show="*", width=45
    ).grid(row=3, column=1, padx=10)

    ttk.Button(
        parent, text="Sign File", command=on_sign
    ).grid(row=4, column=0, columnspan=3, pady=20)

    ttk.Label(
        parent,
        textvariable=result,
        wraplength=680,
        justify="left"
    ).grid(row=5, column=0, columnspan=3, padx=15)


def verification_result(is_valid: bool):
    if is_valid:
        return "VALID", "green"

    return "INVALID - file modified or wrong key", "red"


def build_verify_tab(parent):
    file_path = tk.StringVar()
    signature_path = tk.StringVar()
    public_key_path = tk.StringVar()
    result = tk.StringVar()
    details = tk.StringVar()

    def browse_file(variable, filetypes):
        path = filedialog.askopenfilename(filetypes=filetypes)
        if path:
            variable.set(path)

    def on_verify():
        result.set("")
        details.set("")

        try:
            require_existing_file(file_path.get(), "File")
            require_existing_file(signature_path.get(), "Signature")
            require_existing_file(public_key_path.get(), "Public key")
            require_extension(signature_path.get(), [".sig"])
            require_extension(public_key_path.get(), [".pem"])

            public_key = load_public_key(public_key_path.get())
            is_valid = verify_file(
                file_path.get(),
                signature_path.get(),
                public_key
            )

            result.set("SIMULATION ONLY")
            result_label.configure(foreground="gray")
            details.set(
                "No actual verification performed.\n\n"
                f"Example result: {verification_result(is_valid)[0]}\n"
                f"Sample SHA-256: {sha256_file(file_path.get())}\n"
                f"Sample fingerprint: {fingerprint(public_key)}"
            )

        except (ValidationError, KeyLoadError) as error:
            messagebox.showerror("Error", str(error))

        except OSError:
            messagebox.showerror(
                "Error", "Unable to access the selected file."
            )

    ttk.Label(
        parent,
        text="Verify a Digital Signature",
        font=("Arial", 16, "bold")
    ).grid(row=0, column=0, columnspan=3, pady=20)

    fields = [
        ("File:", file_path, [("All files", "*.*")]),
        ("Signature:", signature_path, [("Signature files", "*.sig")]),
        ("Public Key:", public_key_path, [("PEM files", "*.pem")])
    ]

    for row, (label, variable, filetypes) in enumerate(fields, start=1):
        ttk.Label(
            parent, text=label
        ).grid(row=row, column=0, padx=10, pady=10, sticky="w")

        ttk.Entry(
            parent, textvariable=variable, width=45
        ).grid(row=row, column=1, padx=10)

        ttk.Button(
            parent,
            text="Browse",
            command=lambda v=variable, f=filetypes: browse_file(v, f)
        ).grid(row=row, column=2, padx=10)

    ttk.Button(
        parent, text="Verify Signature", command=on_verify
    ).grid(row=4, column=0, columnspan=3, pady=20)

    result_label = ttk.Label(
        parent, textvariable=result, font=("Arial", 18, "bold")
    )
    result_label.grid(row=5, column=0, columnspan=3, pady=10)

    ttk.Label(
        parent,
        textvariable=details,
        wraplength=680,
        justify="left"
    ).grid(row=6, column=0, columnspan=3, padx=15)


def main():
    root = tk.Tk()
    root.title("Digital Signature Verification System")
    root.geometry("800x500")

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=15, pady=15)

    # Generate Keys tab
    generate_tab = ttk.Frame(notebook)
    notebook.add(generate_tab, text="Generate Keys")
    build_generate_tab(generate_tab)

    # Sign tab
    sign_tab = ttk.Frame(notebook)
    notebook.add(sign_tab, text="Sign")
    build_sign_tab(sign_tab)

    # Verify tab
    verify_tab = ttk.Frame(notebook)
    notebook.add(verify_tab, text="Verify")

    build_verify_tab(verify_tab)

    root.mainloop()


if __name__ == "__main__":
    main()
