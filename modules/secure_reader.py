import zxingcpp
from PIL import Image
import tkinter as tk
from services.secure_storage import extract_secure_qr
from services.clipboard_service import SecureClipboard
from tkinter import filedialog, messagebox
from pathlib import Path


class SecureReaderPage:

    def __init__(self, parent, app=None, colors=None):

        self.parent = parent
        self.app = app

        self.colors = colors or {
            "bg": "#1E1E2E",
            "card": "#313244",
            "accent": "#00D4FF",
            "text": "#FFFFFF",
            "secondary": "#CDD6F4",
            "muted": "#A6ADC8",
            "border": "#45475A",
            "button_text": "#11111B",
            "accent_active": "#89DCEB",
            "success": "#A6E3A1",
            "error": "#F38BA8"
        }

        self.bg_color = self.colors["bg"]
        self.card_color = self.colors["card"]
        self.text_color = self.colors["text"]
        self.accent_color = self.colors["accent"]

        self.selected_file = None
        self.decoded_text = None
        self.secure_clipboard = SecureClipboard(
    self.parent.winfo_toplevel()
)

        self.create_page()

    def create_page(self):

        self.container = tk.Frame(
            self.parent,
            bg=self.bg_color
        )

        self.container.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        # Page heading
        tk.Label(
            self.container,
            text="Secure QR Reader",
            font=("Segoe UI", 22, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 8))

        tk.Label(
            self.container,
            text="Read QR codes while keeping decoded content protected.",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.colors["muted"]
        ).pack(anchor="w", pady=(0, 25))

        # File selection card
        self.file_card = tk.Frame(
            self.container,
            bg=self.card_color,
            highlightbackground=self.colors["border"],
            highlightthickness=1
        )

        self.file_card.pack(
            fill="x",
            pady=(0, 15)
        )

        tk.Label(
            self.file_card,
            text="Select QR Image",
            font=("Segoe UI", 12, "bold"),
            bg=self.card_color,
            fg=self.text_color
        ).pack(anchor="w", padx=20, pady=(18, 8))

        self.file_label = tk.Label(
            self.file_card,
            text="No image selected",
            font=("Segoe UI", 10),
            bg=self.card_color,
            fg=self.colors["muted"],
            anchor="w"
        )

        self.file_label.pack(
            fill="x",
            padx=20,
            pady=(0, 12)
        )

        self.select_button = tk.Button(
            self.file_card,
            text="Choose QR Vault",
            command=self.select_image,
            font=("Segoe UI", 10, "bold"),
            bg=self.accent_color,
            fg=self.colors["button_text"],
            activebackground=self.colors["accent_active"],
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=8
        )
        self.select_button.pack(
            anchor="w",
            padx=20,
            pady=(0, 18)
        )
        # Vault password field
        self.password_card = tk.Frame(
            self.container,
            bg=self.card_color,
            highlightbackground=self.colors["border"],
            highlightthickness=1
        )

        self.password_card.pack(
            fill="x",
            pady=(0, 15)
        )

        tk.Label(
            self.password_card,
            text="Vault Password",
            font=("Segoe UI", 12, "bold"),
            bg=self.card_color,
            fg=self.text_color
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 8)
        )

        self.vault_password_entry = tk.Entry(
            self.password_card,
            font=("Segoe UI", 11),
            show="•",
            bg=self.colors["bg"],
            fg=self.text_color,
            insertbackground=self.text_color,
            relief="flat"
        )

        self.vault_password_entry.pack(
            fill="x",
            padx=20,
            ipady=10,
            pady=(0, 15)
        )

        # Decoded content card
        self.result_card = tk.Frame(
            self.container,
            bg=self.card_color,
            highlightbackground=self.colors["border"],
            highlightthickness=1
        )

        self.result_card.pack(
            fill="both",
            expand=True
        )

        tk.Label(
            self.result_card,
            text="Decoded Content",
            font=("Segoe UI", 12, "bold"),
            bg=self.card_color,
            fg=self.text_color
        ).pack(anchor="w", padx=20, pady=(18, 10))

        self.result_entry = tk.Entry(
            self.result_card,
            font=("Segoe UI", 11),
            show="•",
            state="readonly",
            readonlybackground=self.colors["bg"],
            fg=self.text_color,
            insertbackground=self.text_color,
            relief="flat"
        )

        self.result_entry.pack(
            fill="x",
            padx=20,
            ipady=12,
            pady=(0, 15)
        )

        # Action buttons
        self.action_frame = tk.Frame(
            self.result_card,
            bg=self.card_color
        )

        self.action_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 18)
        )

        self.read_button = tk.Button(
            self.action_frame,
            text="Read QR Code",
            command=self.read_qr,
            font=("Segoe UI", 10, "bold"),
            bg=self.accent_color,
            fg=self.colors["button_text"],
            activebackground=self.colors["accent_active"],
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=8
        )

        self.read_button.pack(side="left")

        self.copy_button = tk.Button(
            self.action_frame,
            text="Copy for 5 Seconds",
            command=self.copy_result,
            font=("Segoe UI", 10, "bold"),
            bg=self.card_color,
            fg=self.colors["muted"],
            activebackground=self.colors["border"],
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=8,
            state="disabled"
        )

        self.copy_button.pack(side="left", padx=(10, 0))

        # Status
        self.status_label = tk.Label(
            self.container,
            text="Ready",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg=self.colors["muted"]
        )

        self.status_label.pack(
            anchor="w",
            pady=(12, 0)
        )


    def select_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Secure QR Vault",
            filetypes=[
                ("QR Vault Files", "*.qrvault"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return

        extension = Path(file_path).suffix.lower()

        if extension != ".qrvault":
            messagebox.showerror(
                "Unsupported File",
                "Please select a .qrvault file."
            )
            return

        self.selected_file = Path(file_path)

        self.file_label.config(
            text=self.selected_file.name,
            fg=self.colors["success"]
        )

        self.decoded_text = None

        self.result_entry.config(state="normal")
        self.result_entry.delete(0, tk.END)
        self.result_entry.config(state="readonly")

        self.copy_button.config(state="disabled")

        self.status_label.config(
            text="Secure Vault selected. Enter its password to continue.",
            fg=self.colors["success"]
        )

    def read_qr(self):

        if self.selected_file is None:
            messagebox.showwarning(
                "No Vault Selected",
                "Please select a .qrvault file first."
            )
            return

        password = self.vault_password_entry.get()

        if not password:
            messagebox.showwarning(
                "Password Required",
                "Please enter the Vault password."
            )
            return

        try:
            self.read_button.config(state="disabled")
            self.status_label.config(
                text="Decrypting and reading QR code...",
                fg=self.colors["muted"]
            )
            self.container.update_idletasks()

            # Decrypt the QR image entirely in memory.
            png_data = extract_secure_qr(
                self.selected_file,
                password
            )

            # Open decrypted PNG bytes without creating a disk file.
            import io

            with Image.open(io.BytesIO(png_data)) as source:
                image = source.convert("RGB")

            results = zxingcpp.read_barcodes(
                image,
                formats=zxingcpp.BarcodeFormat.QRCode
            )

            valid_results = [
                result for result in results
                if result.valid and result.text
            ]

            if not valid_results:
                self.decoded_text = None
                self.copy_button.config(state="disabled")

                self.result_entry.config(state="normal")
                self.result_entry.delete(0, tk.END)
                self.result_entry.config(state="readonly")

                self.status_label.config(
                    text="No valid QR code found in this Vault.",
                    fg=self.colors["error"]
                )

                messagebox.showwarning(
                    "QR Not Found",
                    "The Vault was opened, but no valid QR code was detected."
                )
                return

            self.decoded_text = valid_results[0].text

            self.result_entry.config(state="normal")
            self.result_entry.delete(0, tk.END)
            self.result_entry.insert(0, self.decoded_text)
            self.result_entry.config(state="readonly")

            self.copy_button.config(state="normal")

            self.status_label.config(
                text="QR code successfully decoded. Content is masked.",
                fg=self.colors["success"]
            )

        except (OSError, ValueError, zxingcpp.Error) as error:
            self.decoded_text = None
            self.copy_button.config(state="disabled")

            self.result_entry.config(state="normal")
            self.result_entry.delete(0, tk.END)
            self.result_entry.config(state="readonly")

            self.status_label.config(
                text="Unable to decrypt or read this Vault.",
                fg=self.colors["error"]
            )

            messagebox.showerror(
                "Secure QR Reader Error",
                "Unable to decrypt or process the selected Vault.\n\n"
                "Check the password and file integrity.\n\n"
                f"Details: {error}"
            )

        finally:
            # Remove the password from the visible input field.
            self.vault_password_entry.delete(0, tk.END)
            self.read_button.config(state="normal")

    def copy_result(self):
        if not self.decoded_text:
            messagebox.showwarning(
                "No Content",
                "There is no decoded QR content to copy."
            )
            return

        try:
            self.secure_clipboard.copy_for_seconds(
                self.decoded_text,
                seconds=5
            )

            self.status_label.config(
                text="Content copied. Clipboard will be cleared after 5 seconds.",
                fg=self.colors["success"]
            )

        except Exception as error:
            self.status_label.config(
                text="Clipboard operation failed.",
                fg=self.colors["error"]
            )

            messagebox.showerror(
                "Clipboard Error",
                f"Unable to copy QR content:\n{error}"
            )

    def clear_sensitive_data(self):

    # Clear clipboard content if it still belongs to this app.
        self.secure_clipboard.cancel()

        # Clear decoded content from memory.
        self.decoded_text = None
        self.selected_file = None

        # Clear Vault password.
        self.vault_password_entry.delete(0, tk.END)

        # Clear masked result field.
        self.result_entry.config(state="normal")
        self.result_entry.delete(0, tk.END)
        self.result_entry.config(state="readonly")

        # Disable copy button.
        self.copy_button.config(state="disabled")

        # Reset file label.
        self.file_label.config(
            text="No Vault selected",
            fg=self.colors["muted"]
        )

        # Update status.
        self.status_label.config(
            text="Sensitive data cleared.",
            fg=self.colors["success"]
        )