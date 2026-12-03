
import tkinter as tk
import webbrowser


class AboutPage:

    def __init__(self, parent, colors=None):

        self.parent = parent

        self.colors = colors or {
            "bg": "#1E1E2E",
            "card": "#313244",
            "accent": "#00D4FF",
            "text": "#FFFFFF",
            "secondary": "#CDD6F4",
            "muted": "#A6ADC8",
            "border": "#45475A",
            "button_text": "#11111B",
            "accent_active": "#89DCEB"
        }

        self.create_page()

    def create_page(self):

        container = tk.Frame(
            self.parent,
            bg=self.colors["bg"]
        )
        container.pack(fill="both", expand=True, padx=35, pady=25)

        tk.Label(
            container,
            text="About QR Toolkit",
            font=("Segoe UI", 25, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["accent"]
        ).pack(pady=(10, 5))

        tk.Label(
            container,
            text="QR Code Management Suite",
            font=("Segoe UI", 12),
            bg=self.colors["bg"],
            fg=self.colors["secondary"]
        ).pack(pady=(0, 20))

        card = tk.Frame(
            container,
            bg=self.colors["card"],
            highlightbackground=self.colors["border"],
            highlightthickness=1
        )
        card.pack(fill="x", padx=20, pady=5)

        tk.Label(
            card,
            text="QR Toolkit",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors["card"],
            fg=self.colors["text"]
        ).pack(pady=(20, 5))

        tk.Label(
            card,
            text="Version 1.1.0",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors["card"],
            fg=self.colors["accent"]
        ).pack(pady=5)

        description = (
            "A desktop application designed to generate, "
            "read and manage QR Codes easily."
        )

        tk.Label(
            card,
            text=description,
            font=("Segoe UI", 11),
            bg=self.colors["card"],
            fg=self.colors["secondary"],
            wraplength=650,
            justify="center"
        ).pack(padx=20, pady=10)

        features = [
            "QR Code Generation",
            "QR Code Reading",
            "PNG and JPG Image Support",
            "Custom QR Colors",
            "Dark and Light Themes",
            "Custom Save Location"
        ]

        tk.Label(
            card,
            text="Main Features",
            font=("Segoe UI", 13, "bold"),
            bg=self.colors["card"],
            fg=self.colors["text"]
        ).pack(pady=(10, 5))

        for feature in features:
            tk.Label(
                card,
                text=f"• {feature}",
                font=("Segoe UI", 10),
                bg=self.colors["card"],
                fg=self.colors["secondary"]
            ).pack(pady=2)

        tk.Label(
            card,
            text="Built with Python, Tkinter, Pillow, "
                 "qrcode and ZXing-C++",
            font=("Segoe UI", 9),
            bg=self.colors["card"],
            fg=self.colors["muted"],
            wraplength=650
        ).pack(pady=(15, 20))

        github_button = tk.Button(
            container,
            text="View Project on GitHub",
            font=("Segoe UI", 10, "bold"),
            bg=self.colors["accent"],
            fg=self.colors["button_text"],
            activebackground=self.colors["accent_active"],
            activeforeground=self.colors["button_text"],
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=9,
            command=lambda: webbrowser.open(
                "https://github.com/E93223/QR_Toolkit"
            )
        )
        github_button.pack(pady=15)
