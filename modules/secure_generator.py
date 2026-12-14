
import os
import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox

from services.secure_storage import save_secure_qr


class SecureGeneratorPage:

    def __init__(self, parent, settings=None, colors=None):

        self.parent = parent
        self.settings = settings or {}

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

        self.qr_color = self.settings.get(
            "qr_color", "#000000"
        )

        self.background_color = self.settings.get(
            "background_color", "#FFFFFF"
        )

        self.save_location = self.settings.get(
            "save_location",
            os.path.join(os.path.expanduser("~"), "Desktop")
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

        tk.Label(
            self.container,
            text="Secure QR Generator",
            font=("Segoe UI", 23, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack(anchor="w", pady=(5, 8))

        tk.Label(
            self.container,
            text="Create encrypted QR Vault files without displaying QR images.",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.colors["secondary"]
        ).pack(anchor="w", pady=(0, 25))

        tk.Label(
            self.container,
            text="Secret Text or URL:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 8))

        self.input_entry = tk.Entry(
            self.container,
            font=("Segoe UI", 12),
            show="•",
            bg=self.colors["input"],
            fg=self.text_color,
            insertbackground=self.text_color,
            relief="flat"
        )

        self.input_entry.pack(
            fill="x",
            ipady=10,
            pady=(0, 20)
        )

        tk.Label(
            self.container,
            text="Vault Password:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 8))

        self.password_entry = tk.Entry(
            self.container,
            font=("Segoe UI", 12),
            show="•",
            bg=self.colors["input"],
            fg=self.text_color,
            insertbackground=self.text_color,
            relief="flat"
        )

        self.password_entry.pack(
            fill="x",
            ipady=10,
            pady=(0, 15)
        )

        tk.Label(
            self.container,
            text="Confirm Vault Password:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 8))

        self.confirm_password_entry = tk.Entry(
            self.container,
            font=("Segoe UI", 12),
            show="•",
            bg=self.colors["input"],
            fg=self.text_color,
            insertbackground=self.text_color,
            relief="flat"
        )

        self.confirm_password_entry.pack(
            fill="x",
            ipady=10,
            pady=(0, 20)
        )

        color_frame = tk.Frame(
            self.container,
            bg=self.bg_color
        )

        color_frame.pack(
            fill="x",
            pady=5
        )

        tk.Button(
            color_frame,
            text="QR Color",
            command=self.choose_qr_color,
            bg=self.card_color,
            fg=self.text_color,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=(0, 10))

        self.qr_color_label = tk.Label(
            color_frame,
            text=self.qr_color,
            bg=self.bg_color,
            fg=self.text_color
        )

        self.qr_color_label.pack(
            side="left",
            padx=(0, 20)
        )

        tk.Button(
            color_frame,
            text="Background Color",
            command=self.choose_background_color,
            bg=self.card_color,
            fg=self.text_color,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=(0, 10))

        self.background_color_label = tk.Label(
            color_frame,
            text=self.background_color,
            bg=self.bg_color,
            fg=self.text_color
        )

        self.background_color_label.pack(side="left")

        self.save_button = tk.Button(
            self.container,
            text="CREATE ENCRYPTED QR VAULT",
            command=self.create_vault,
            font=("Segoe UI", 11, "bold"),
            bg=self.accent_color,
            fg=self.colors["button_text"],
            activebackground=self.colors["accent_active"],
            relief="flat",
            padx=20,
            pady=12,
            cursor="hand2"
        )

        self.save_button.pack(pady=25)

        self.status_label = tk.Label(
            self.container,
            text="Ready to create an encrypted QR Vault.",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg=self.colors["muted"]
        )

        self.status_label.pack(pady=5)

    def choose_qr_color(self):

        color = colorchooser.askcolor(
            color=self.qr_color,
            title="Choose QR Code Color"
        )

        if color and color[1]:

            self.qr_color = color[1]

            self.qr_color_label.config(
                text=self.qr_color
            )

    def choose_background_color(self):

        color = colorchooser.askcolor(
            color=self.background_color,
            title="Choose Background Color"
        )

        if color and color[1]:

            self.background_color = color[1]

            self.background_color_label.config(
                text=self.background_color
            )

    def clear_sensitive_data(self):

        self.input_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.confirm_password_entry.delete(0, tk.END)

    def create_vault(self):

        data = self.input_entry.get()
        password = self.password_entry.get()
        confirmation = self.confirm_password_entry.get()

        if not data.strip():

            messagebox.showwarning(
                "Empty Input",
                "Please enter the secret text or URL."
            )

            return

        if not password:

            messagebox.showwarning(
                "Missing Password",
                "Please enter a Vault password."
            )

            return

        if password != confirmation:

            messagebox.showerror(
                "Password Mismatch",
                "The two passwords do not match."
            )

            self.confirm_password_entry.delete(0, tk.END)
            return

        initial_directory = self.save_location

        if not os.path.isdir(initial_directory):
            initial_directory = os.path.expanduser("~")

        file_path = filedialog.asksaveasfilename(
            parent=self.container,
            title="Save Encrypted QR Vault",
            defaultextension=".qrvault",
            filetypes=[
                ("QR Vault Files", "*.qrvault")
            ],
            initialfile="secure_qr.qrvault",
            initialdir=initial_directory
        )

        if not file_path:
            self.clear_sensitive_data()
            return

        try:

            self.save_button.config(state="disabled")
            self.status_label.config(
                text="Encrypting and saving QR Vault...",
                fg=self.colors["muted"]
            )

            self.container.update_idletasks()

            saved_path = save_secure_qr(
                data=data,
                password=password,
                output_path=file_path,
                fill_color=self.qr_color,
                back_color=self.background_color
            )

            self.status_label.config(
                text="Encrypted QR Vault created successfully.",
                fg=self.colors["success"]
            )

            messagebox.showinfo(
                "Secure Vault Created",
                "The encrypted QR Vault was saved successfully.\n\n"
                "Keep your password safe. It cannot be recovered "
                "if lost."
            )

        except FileExistsError:
            self.status_label.config(
                text="QR Vault creation failed.",
                fg=self.colors["error"]
            )

            messagebox.showerror(
                "File Already Exists",
                "The selected file already exists. "
                "Choose another filename."
            )

        except (ValueError, TypeError, OSError):

            self.status_label.config(
                text="QR Vault creation failed.",
                fg=self.colors["error"]
            )

            messagebox.showerror(
                "Secure Vault Error",
                "The QR Vault could not be created. "
                "Please check your input, password, and save location."
            )

        except Exception:

            self.status_label.config(
                text="QR Vault creation failed.",
                fg=self.colors["error"]
            )

            messagebox.showerror(
                "Secure Vault Error",
                "An unexpected error occurred. "
                "The Vault could not be created."
            )

        finally:

            self.clear_sensitive_data()
            self.save_button.config(state="normal")
