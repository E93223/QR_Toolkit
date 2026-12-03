
import os
import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox

import qrcode
from PIL import Image, ImageTk


class GeneratorPage:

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
        self.accent_color = self.colors["accent"]
        self.text_color = self.colors["text"]

        self.qr_color = self.settings.get(
            "qr_color",
            "#000000"
        )

        self.background_color = self.settings.get(
            "background_color",
            "#FFFFFF"
        )

        self.save_location = self.settings.get(
            "save_location",
            os.path.join(os.path.expanduser("~"), "Desktop")
        )

        self.current_qr_image = None
        self.preview_image = None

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

        # Title
        tk.Label(
            self.container,
            text="QR Code Generator",
            font=("Segoe UI", 23, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack(anchor="w", pady=(5, 8))

        tk.Label(
            self.container,
            text="Create, customize and save your QR Codes.",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.colors["secondary"]
        ).pack(anchor="w", pady=(0, 20))

        # Input section
        tk.Label(
            self.container,
            text="Enter Text or URL:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 8))

        self.input_text = tk.Text(
            self.container,
            height=4,
            font=("Segoe UI", 11),
            bg=self.colors["input"],
            fg=self.text_color,
            insertbackground=self.text_color,
            relief="flat",
            padx=10,
            pady=10
        )

        self.input_text.pack(
            fill="x",
            pady=(0, 15)
        )

        # Color selection
        color_frame = tk.Frame(
            self.container,
            bg=self.bg_color
        )

        color_frame.pack(
            fill="x",
            pady=5
        )

        # QR Color button
        tk.Button(
            color_frame,
            text="QR Color",
            command=self.choose_qr_color,
            bg=self.card_color,
            fg=self.text_color,
            activebackground=self.colors["border"],
            activeforeground=self.text_color,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(
            side="left",
            padx=(0, 10)
        )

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

        # Background Color button
        tk.Button(
            color_frame,
            text="Background Color",
            command=self.choose_background_color,
            bg=self.card_color,
            fg=self.text_color,
            activebackground=self.colors["border"],
            activeforeground=self.text_color,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(
            side="left",
            padx=(0, 10)
        )

        self.background_color_label = tk.Label(
            color_frame,
            text=self.background_color,
            bg=self.bg_color,
            fg=self.text_color
        )

        self.background_color_label.pack(
            side="left"
        )

        # Generate button
        tk.Button(
            self.container,
            text="GENERATE QR CODE",
            command=self.generate_qr,
            font=("Segoe UI", 11, "bold"),
            bg=self.accent_color,
            fg=self.colors["button_text"],
            activebackground=self.colors["accent_active"],
            activeforeground=self.colors["button_text"],
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2"
        ).pack(pady=12)

        # Save button
        self.save_button = tk.Button(
            self.container,
            text="SAVE QR CODE",
            command=self.save_qr,
            font=("Segoe UI", 10, "bold"),
            bg=self.colors["success"],
            fg=self.colors["button_text"],
            activebackground=self.colors["success"],
            relief="flat",
            padx=25,
            pady=9,
            cursor="hand2",
            state="disabled"
        )

        self.save_button.pack(pady=8)

        # Preview section
        self.preview_frame = tk.Frame(
            self.container,
            bg=self.card_color,
            padx=15,
            pady=15,
            highlightthickness=1,
            highlightbackground=self.colors["border"]
        )

        self.preview_frame.pack(pady=5)

        self.preview_label = tk.Label(
            self.preview_frame,
            text="QR Code Preview",
            font=("Segoe UI", 10),
            bg=self.card_color,
            fg=self.colors["muted"],
            width=28,
            height=10
        )

        self.preview_label.pack()

        # Status
        self.status_label = tk.Label(
            self.container,
            text="Ready to generate QR Code",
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

    def generate_qr(self):

        data = self.input_text.get(
            "1.0",
            "end-1c"
        ).strip()

        if not data:

            messagebox.showwarning(
                "Empty Input",
                "Please enter text or a URL first."
            )

            return

        try:

            qr = qrcode.QRCode(
                version=None,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4
            )

            qr.add_data(data)
            qr.make(fit=True)

            self.current_qr_image = qr.make_image(
                fill_color=self.qr_color,
                back_color=self.background_color
            ).convert("RGB")

            # Create preview
            preview = self.current_qr_image.copy()
            preview.thumbnail((220, 220))

            self.preview_image = ImageTk.PhotoImage(
                preview,
                master=self.preview_label
            )

            self.preview_label.config(
                image=self.preview_image,
                text="",
                width=0,
                height=0
            )

            self.save_button.config(
                state="normal"
            )

            self.status_label.config(
                text="QR Code generated successfully!",
                fg=self.colors["success"]
            )

        except Exception as error:

            self.current_qr_image = None

            self.save_button.config(
                state="disabled"
            )

            messagebox.showerror(
                "Generation Error",
                str(error)
            )

            self.status_label.config(
                text="QR Code generation failed.",
                fg=self.colors["error"]
            )

    def save_qr(self):

        if self.current_qr_image is None:

            messagebox.showwarning(
                "No QR Code",
                "Please generate a QR Code first."
            )

            return

        initial_directory = self.save_location

        if not os.path.isdir(initial_directory):
            initial_directory = os.path.expanduser("~")

        file_path = filedialog.asksaveasfilename(
            parent=self.container,
            title="Save QR Code",
            defaultextension=".png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg;*.jpeg")
            ],
            initialfile="qr_code.png",
            initialdir=initial_directory
        )

        if not file_path:
            return

        try:

            image = self.current_qr_image

            if file_path.lower().endswith((".jpg", ".jpeg")):
                image = image.convert("RGB")

            image.save(file_path)

            self.status_label.config(
                text="QR Code saved successfully!",
                fg=self.colors["success"]
            )

            messagebox.showinfo(
                "Success",
                "QR Code saved successfully."
            )

        except (OSError, ValueError) as error:

            messagebox.showerror(
                "Save Error",
                str(error)
            )

            self.status_label.config(
                text="QR Code saving failed.",
                fg=self.colors["error"]
            )
