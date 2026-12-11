
import tkinter as tk

from core.security_policy import (
    MIN_PASSWORD_LENGTH,
    MAX_PASSWORD_BYTES,
    CLIPBOARD_TIMEOUT_SECONDS,
    SESSION_TIMEOUT_SECONDS,
    MAX_VAULT_PAYLOAD_SIZE,
    MAX_QR_DATA_BYTES,
)

from security.key_derivation import (
    ARGON2_TIME_COST,
    ARGON2_MEMORY_COST,
    ARGON2_PARALLELISM,
    ARGON2_HASH_LENGTH,
)

from security.crypto_service import (
    AES_KEY_LENGTH,
    AES_NONCE_LENGTH,
    AES_TAG_LENGTH,
)

from security.secure_container import (
    FORMAT_VERSION,
    MAGIC,
)


class SecurityPage:

    def __init__(self, parent, app, colors):
        self.parent = parent
        self.app = app
        self.colors = colors

        self.bg = colors.get("bg", "#1E1E2E")
        self.card = colors.get("card", "#313244")
        self.text = colors.get("text", "#FFFFFF")
        self.muted = colors.get("muted", "#A6ADC8")
        self.accent = colors.get("accent", "#00D4FF")
        self.border = colors.get("border", "#45475A")
        self.success = colors.get("success", "#A6E3A1")
        self.warning = colors.get("warning", "#F9E2AF")

        self.create_page()

    def create_page(self):

        self.outer_frame = tk.Frame(
            self.parent,
            bg=self.bg
        )
        self.outer_frame.pack(
            fill="both",
            expand=True
        )

        self.canvas = tk.Canvas(
            self.outer_frame,
            bg=self.bg,
            highlightthickness=0
        )
        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.scrollbar = tk.Scrollbar(
            self.outer_frame,
            orient="vertical",
            command=self.canvas.yview
        )
        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.main_frame = tk.Frame(
            self.canvas,
            bg=self.bg
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.main_frame,
            anchor="nw"
        )

        self.main_frame.bind(
            "<Configure>",
            self._update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self._resize_content
        )

        self.create_header()
        self.create_security_profile()
        self.create_protection_policy()
        self.create_session_status()
        self.create_footer()

        self._bind_mousewheel(self.outer_frame)

    def _update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def _resize_content(self, event):

        self.canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    def _on_mousewheel(self, event):

        self.canvas.yview_scroll(
            int(-event.delta / 120),
            "units"
        )

    def _bind_mousewheel(self, widget):

        widget.bind(
            "<MouseWheel>",
            self._on_mousewheel
        )

        for child in widget.winfo_children():
            self._bind_mousewheel(child)

    def create_header(self):

        header = tk.Frame(
            self.main_frame,
            bg=self.bg
        )
        header.pack(
            fill="x",
            padx=25,
            pady=(20, 20)
        )

        tk.Label(
            header,
            text="Security Center",
            font=("Segoe UI", 22, "bold"),
            bg=self.bg,
            fg=self.text
        ).pack(anchor="w")

        tk.Label(
            header,
            text="QR Toolkit Secure Edition",
            font=("Segoe UI", 10),
            bg=self.bg,
            fg=self.muted
        ).pack(anchor="w", pady=(5, 0))

    def create_card(self, title):

        card = tk.Frame(
            self.main_frame,
            bg=self.card,
            highlightbackground=self.border,
            highlightthickness=1
        )
        card.pack(
            fill="x",
            padx=25,
            pady=(0, 12)
        )

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 12, "bold"),
            bg=self.card,
            fg=self.accent
        ).pack(
            anchor="w",
            padx=15,
            pady=(12, 8)
        )

        return card

    def add_info_row(self, parent, label, value):

        row = tk.Frame(
            parent,
            bg=self.card
        )
        row.pack(
            fill="x",
            padx=15,
            pady=4
        )

        tk.Label(
            row,
            text=label,
            font=("Segoe UI", 10),
            bg=self.card,
            fg=self.muted,
            anchor="w"
        ).pack(side="left")

        tk.Label(
            row,
            text=value,
            font=("Segoe UI", 10, "bold"),
            bg=self.card,
            fg=self.text,
            anchor="e"
        ).pack(side="right")

    def create_security_profile(self):

        card = self.create_card("Cryptographic Profile")

        memory_mib = ARGON2_MEMORY_COST // 1024
        key_bits = AES_KEY_LENGTH * 8
        tag_bits = AES_TAG_LENGTH * 8
        nonce_bits = AES_NONCE_LENGTH * 8

        self.add_info_row(
            card, "Key Derivation", "Argon2id"
        )

        self.add_info_row(
            card,
            "Argon2id Parameters",
            f"Time: {ARGON2_TIME_COST} | Memory: {memory_mib} MiB | Parallelism: {ARGON2_PARALLELISM}"
        )

        self.add_info_row(
            card,
            "Derived Key",
            f"{ARGON2_HASH_LENGTH * 8}-bit"
        )

        self.add_info_row(
            card,
            "Encryption",
            f"AES-256-GCM ({key_bits}-bit)"
        )

        self.add_info_row(
            card, "Nonce", f"{nonce_bits}-bit"
        )

        self.add_info_row(
            card,
            "Authentication Tag",
            f"{tag_bits}-bit"
        )

        self.add_info_row(
            card,
            "Vault Format",
            f"Version {FORMAT_VERSION}"
        )

        self.add_info_row(
            card,
            "Vault Identifier",
            MAGIC.decode("ascii")
        )

    def create_protection_policy(self):

        card = self.create_card("Security Policies")

        self.add_info_row(
            card,
            "Minimum Password Length",
            f"{MIN_PASSWORD_LENGTH} characters"
        )

        self.add_info_row(
            card,
            "Maximum Password Size",
            f"{MAX_PASSWORD_BYTES} UTF-8 bytes"
        )

        self.add_info_row(
            card,
            "Clipboard Auto-Clear",
            f"{CLIPBOARD_TIMEOUT_SECONDS} seconds"
        )

        timeout_minutes = SESSION_TIMEOUT_SECONDS // 60
        timeout_seconds = SESSION_TIMEOUT_SECONDS % 60

        if timeout_seconds == 0:
            timeout_display = (
                f"{timeout_minutes} minute"
                if timeout_minutes == 1
                else f"{timeout_minutes} minutes"
            )
        elif timeout_minutes == 0:
            timeout_display = (
                f"{timeout_seconds} second"
                if timeout_seconds == 1
                else f"{timeout_seconds} seconds"
            )
        else:
            timeout_display = (
                f"{timeout_minutes} minutes "
                f"{timeout_seconds} seconds"
            )

        self.add_info_row(
            card,
            "Session Inactivity Timeout",
            timeout_display
        )

        self.add_info_row(
            card,
            "Maximum QR Data",
            f"{MAX_QR_DATA_BYTES} bytes"
        )

        self.add_info_row(
            card,
            "Maximum Vault Payload",
            f"{MAX_VAULT_PAYLOAD_SIZE // (1024 * 1024)} MiB"
        )

    def create_session_status(self):

        card = self.create_card("Application Session")

        self.session_status_label = tk.Label(
            card,
            text="Session management integration pending",
            font=("Segoe UI", 10, "bold"),
            bg=self.card,
            fg=self.warning
        )
        self.session_status_label.pack(
            anchor="w",
            padx=15,
            pady=(0, 8)
        )

        tk.Label(
            card,
            text=(
                "Each QR Vault uses its own independent password. "
                "There is no application-wide master password."
            ),
            font=("Segoe UI", 9),
            bg=self.card,
            fg=self.muted,
            wraplength=650,
            justify="left"
        ).pack(
            anchor="w",
            padx=15,
            pady=(0, 12)
        )

        self.refresh_button = tk.Button(
            card,
            text="Refresh Status",
            command=self.refresh_status,
            font=("Segoe UI", 9, "bold"),
            bg=self.accent,
            fg="#181825",
            activebackground=self.accent,
            activeforeground="#181825",
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=6
        )
        self.refresh_button.pack(
            anchor="w",
            padx=15,
            pady=(0, 12)
        )

        self.refresh_status()

    def refresh_status(self):

        session_manager = getattr(
            self.app,
            "session_manager",
            None
        )

        if session_manager is None:
            status = "Session management integration pending"
            color = self.warning

        elif session_manager.is_active:
            status = "Active"
            color = self.success

        else:
            status = "Inactive"
            color = self.warning

        self.session_status_label.config(
            text=f"Session Status: {status}",
            fg=color
        )

    def create_footer(self):

        tk.Label(
            self.main_frame,
            text=(
                "Security controls are implemented in the application core. "
                "This page displays the configured security policy."
            ),
            font=("Segoe UI", 8),
            bg=self.bg,
            fg=self.muted,
            wraplength=700,
            justify="left"
        ).pack(
            fill="x",
            padx=25,
            pady=(5, 20)
        )
