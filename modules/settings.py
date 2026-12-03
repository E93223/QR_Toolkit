
import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox
import os


class SettingsPage:

    def __init__(self, parent, settings, on_save, colors=None):

        self.parent = parent
        self.settings = settings
        self.on_save = on_save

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

        self.bg_color = self.colors["bg"]
        self.card_color = self.colors["card"]
        self.accent_color = self.colors["accent"]
        self.text_color = self.colors["text"]

        self.theme_var = tk.StringVar(
            value=self.settings.get("theme", "Dark")
        )

        self.qr_color = tk.StringVar(
            value=self.settings.get("qr_color", "#000000")
        )

        self.background_color = tk.StringVar(
            value=self.settings.get("background_color", "#FFFFFF")
        )

        self.save_location = tk.StringVar(
            value=self.settings.get(
                "save_location",
                os.path.join(os.path.expanduser("~"), "Desktop")
            )
        )

        self.create_page()

    def create_page(self):

        container = tk.Frame(
            self.parent,
            bg=self.bg_color
        )

        container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=25
        )

        # Page heading
        tk.Label(
            container,
            text="Settings",
            font=("Segoe UI", 23, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            container,
            text="Customize your QR Toolkit experience.",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.colors["secondary"]
        ).pack(anchor="w", pady=(0, 20))

        # Appearance card
        appearance_card = tk.Frame(
            container,
            bg=self.card_color,
            padx=20,
            pady=15,
            highlightthickness=1,
            highlightbackground=self.colors["border"]
        )

        appearance_card.pack(
            fill="x",
            pady=8
        )

        tk.Label(
            appearance_card,
            text="Appearance",
            font=("Segoe UI", 13, "bold"),
            bg=self.card_color,
            fg=self.accent_color
        ).pack(anchor="w", pady=(0, 10))

        tk.Label(
            appearance_card,
            text="Application Theme",
            font=("Segoe UI", 10),
            bg=self.card_color,
            fg=self.text_color
        ).pack(anchor="w", pady=(0, 5))

        self.theme_menu = tk.OptionMenu(
            appearance_card,
            self.theme_var,
            "Dark",
            "Light"
        )

        self.theme_menu.config(
            bg=self.colors["input"],
            fg=self.text_color,
            activebackground=self.colors["border"],
            activeforeground=self.text_color,
            relief="flat",
            highlightthickness=0,
            width=15,
            cursor="hand2"
        )

        self.theme_menu["menu"].config(
            bg=self.card_color,
            fg=self.text_color,
            activebackground=self.accent_color,
            activeforeground=self.colors["button_text"]
        )

        self.theme_menu.pack(anchor="w")

        # QR Generator card
        qr_card = tk.Frame(
            container,
            bg=self.card_color,
            padx=20,
            pady=15,
            highlightthickness=1,
            highlightbackground=self.colors["border"]
        )

        qr_card.pack(
            fill="x",
            pady=8
        )

        tk.Label(
            qr_card,
            text="QR Generator Defaults",
            font=("Segoe UI", 13, "bold"),
            bg=self.card_color,
            fg=self.accent_color
        ).pack(anchor="w", pady=(0, 12))

        # QR color
        tk.Label(
            qr_card,
            text="Default QR Color",
            font=("Segoe UI", 10),
            bg=self.card_color,
            fg=self.text_color
        ).pack(anchor="w")

        qr_color_frame = tk.Frame(
            qr_card,
            bg=self.card_color
        )

        qr_color_frame.pack(
            fill="x",
            pady=(5, 12)
        )

        self.qr_color_label = tk.Label(
            qr_color_frame,
            textvariable=self.qr_color,
            bg=self.card_color,
            fg=self.text_color
        )

        self.qr_color_label.pack(
            side="left",
            padx=(0, 15)
        )

        tk.Button(
            qr_color_frame,
            text="Choose QR Color",
            command=self.choose_qr_color,
            bg=self.colors["input"],
            fg=self.text_color,
            activebackground=self.colors["border"],
            activeforeground=self.text_color,
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2"
        ).pack(side="left")

        # Background color
        tk.Label(
            qr_card,
            text="Default Background Color",
            font=("Segoe UI", 10),
            bg=self.card_color,
            fg=self.text_color
        ).pack(anchor="w")

        background_frame = tk.Frame(
            qr_card,
            bg=self.card_color
        )

        background_frame.pack(
            fill="x",
            pady=(5, 0)
        )

        self.background_color_label = tk.Label(
            background_frame,
            textvariable=self.background_color,
            bg=self.card_color,
            fg=self.text_color
        )

        self.background_color_label.pack(
            side="left",
            padx=(0, 15)
        )

        tk.Button(
            background_frame,
            text="Choose Background",
            command=self.choose_background_color,
            bg=self.colors["input"],
            fg=self.text_color,
            activebackground=self.colors["border"],
            activeforeground=self.text_color,
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2"
        ).pack(side="left")

        # Save location card
        location_card = tk.Frame(
            container,
            bg=self.card_color,
            padx=20,
            pady=15,
            highlightthickness=1,
            highlightbackground=self.colors["border"]
        )

        location_card.pack(
            fill="x",
            pady=8
        )

        tk.Label(
            location_card,
            text="Default Save Location",
            font=("Segoe UI", 13, "bold"),
            bg=self.card_color,
            fg=self.accent_color
        ).pack(anchor="w", pady=(0, 10))

        location_frame = tk.Frame(
            location_card,
            bg=self.card_color
        )

        location_frame.pack(fill="x")

        self.location_entry = tk.Entry(
            location_frame,
            textvariable=self.save_location,
            font=("Segoe UI", 9),
            bg=self.colors["input"],
            fg=self.text_color,
            insertbackground=self.text_color,
            relief="flat"
        )

        self.location_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=7,
            padx=(0, 10)
        )

        tk.Button(
            location_frame,
            text="Browse",
            command=self.choose_save_location,
            bg=self.colors["input"],
            fg=self.text_color,
            activebackground=self.colors["border"],
            activeforeground=self.text_color,
            relief="flat",
            padx=15,
            pady=6,
            cursor="hand2"
        ).pack(side="right")

        # Save settings button
        tk.Button(
            container,
            text="SAVE SETTINGS",
            command=self.save_settings,
            font=("Segoe UI", 10, "bold"),
            bg=self.accent_color,
            fg=self.colors["button_text"],
            activebackground=self.colors["accent_active"],
            activeforeground=self.colors["button_text"],
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2"
        ).pack(
            anchor="w",
            pady=15
        )

    def choose_qr_color(self):

        color = colorchooser.askcolor(
            color=self.qr_color.get(),
            title="Choose Default QR Color"
        )

        if color and color[1]:
            self.qr_color.set(color[1])

    def choose_background_color(self):

        color = colorchooser.askcolor(
            color=self.background_color.get(),
            title="Choose Default Background Color"
        )

        if color and color[1]:
            self.background_color.set(color[1])

    def choose_save_location(self):

        folder = filedialog.askdirectory(
            title="Select Default Save Location"
        )

        if folder:
            self.save_location.set(folder)

    def save_settings(self):

        folder = self.save_location.get().strip()

        if not os.path.isdir(folder):

            messagebox.showerror(
                "Invalid Folder",
                "Please select a valid save location."
            )

            return

        updated_settings = {
            "theme": self.theme_var.get(),
            "qr_color": self.qr_color.get(),
            "background_color": self.background_color.get(),
            "save_location": folder
        }

        self.on_save(updated_settings)
