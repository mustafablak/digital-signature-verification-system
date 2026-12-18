import tkinter as tk
from tkinter import ttk, messagebox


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