
import tkinter as tk


class HomePage:

    def __init__(self, parent, navigate, colors=None):
        self.parent = parent
        self.navigate = navigate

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

        self.create_page()

    def create_page(self):

        container = tk.Frame(
            self.parent,
            bg=self.bg_color
        )

        container.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=35
        )

        # Welcome section
        tk.Label(
            container,
            text="Welcome to QR Toolkit",
            font=("Segoe UI", 25, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack(
            anchor="w",
            pady=(15, 8)
        )

        tk.Label(
            container,
            text="Your complete QR Code management workspace.",
            font=("Segoe UI", 11),
            bg=self.bg_color,
            fg=self.colors["secondary"]
        ).pack(
            anchor="w",
            pady=(0, 35)
        )

        # Cards container
        cards = tk.Frame(
            container,
            bg=self.bg_color
        )

        cards.pack(
            fill="x",
            pady=10
        )

        cards.grid_columnconfigure(0, weight=1)
        cards.grid_columnconfigure(1, weight=1)

        # Reader Card
        self.create_card(
            cards,
            column=0,
            title="QR READER",
            description="Scan and decode QR Codes\nfrom image files.",
            button_text="Open QR Reader",
            command=lambda: self.navigate("QR Reader")
        )

        # Generator Card
        self.create_card(
            cards,
            column=1,
            title="QR GENERATOR",
            description="Create and customize\nQR Codes easily.",
            button_text="Open QR Generator",
            command=lambda: self.navigate("QR Generator")
        )

        # Footer
        footer = tk.Frame(
            container,
            bg=self.bg_color
        )

        footer.pack(
            side="bottom",
            fill="x",
            pady=15
        )

        tk.Label(
            footer,
            text="QR TOOLKIT  |  QR Code Management Suite",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg=self.colors["muted"]
        ).pack(anchor="w")

    def create_card(
        self,
        parent,
        column,
        title,
        description,
        button_text,
        command
    ):

        card = tk.Frame(
            parent,
            bg=self.card_color,
            padx=20,
            pady=25,
            highlightthickness=1,
            highlightbackground=self.colors["border"]
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=10,
            pady=10
        )

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 16, "bold"),
            bg=self.card_color,
            fg=self.accent_color
        ).pack(
            anchor="w",
            pady=(5, 15)
        )

        tk.Label(
            card,
            text=description,
            font=("Segoe UI", 10),
            bg=self.card_color,
            fg=self.text_color,
            justify="left"
        ).pack(
            anchor="w",
            pady=(0, 25)
        )

        tk.Button(
            card,
            text=button_text,
            font=("Segoe UI", 10, "bold"),
            bg=self.accent_color,
            fg=self.colors["button_text"],
            activebackground=self.colors["accent_active"],
            activeforeground=self.colors["button_text"],
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=9,
            command=command
        ).pack(anchor="w")
