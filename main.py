
import tkinter as tk
from tkinter import messagebox
import os
import json
from modules.security import SecurityPage
from modules.secure_generator import SecureGeneratorPage
from modules.about import AboutPage
from core.session_manager import SessionManager
from modules.secure_reader import SecureReaderPage
from modules.home import HomePage
from modules.settings import SettingsPage
from modules.theme import get_theme


class QRToolkitApp:

    def __init__(self, root):
        self.root = root
        # Register secure application shutdown handler.
        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.secure_shutdown
        )

        self.root.title("QR Toolkit")
        self.root.geometry("1000x700")
        self.root.minsize(850, 600)

        self.nav_buttons = {}
        self.current_page = None
        self.page_instance = None

        self.settings_directory = os.path.join(
            os.getenv("APPDATA", os.path.expanduser("~")),
            "QR_Toolkit"
        )

        self.settings_file = os.path.join(
            self.settings_directory,
            "settings.json"
        )

        self.settings = self.load_settings()

        self.apply_theme()

        self.session_manager = SessionManager(self.root)
        self.create_layout()
        self.show_page("Home")

        self.root.bind_all(
            "<KeyPress>",
            self.refresh_session_activity,
            add="+"
        )

        self.root.bind_all(
            "<ButtonPress>",
            self.refresh_session_activity,
            add="+"
        )

        self.root.bind_all(
            "<MouseWheel>",
            self.refresh_session_activity,
            add="+"
        )

    def refresh_session_activity(self, event=None):

        if not hasattr(self, "session_manager"):
            return

        if self.session_manager.is_active:
            self.session_manager.refresh()


    def load_settings(self):

        default_settings = {
            "theme": "Dark",
            "qr_color": "#000000",
            "background_color": "#FFFFFF",
            "save_location": os.path.join(
                os.path.expanduser("~"),
                "Desktop"
            )
        }

        try:
            if os.path.exists(self.settings_file):

                with open(
                    self.settings_file,
                    "r",
                    encoding="utf-8"
                ) as file:

                    saved_settings = json.load(file)

                if isinstance(saved_settings, dict):
                    default_settings.update(saved_settings)

        except (OSError, json.JSONDecodeError):
            pass

        return default_settings

    def apply_theme(self):

        self.colors = get_theme(
            self.settings.get("theme", "Dark")
        )

        self.bg_color = self.colors["bg"]
        self.sidebar_color = self.colors["sidebar"]
        self.accent_color = self.colors["accent"]
        self.text_color = self.colors["text"]

        self.root.configure(
            bg=self.bg_color
        )

    def save_settings(self, updated_settings):

        try:
            os.makedirs(
                self.settings_directory,
                exist_ok=True
            )

            with open(
                self.settings_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    updated_settings,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            self.settings = updated_settings

            self.apply_theme()

            # Rebuild the interface using the new theme
            for widget in self.root.winfo_children():
                widget.destroy()

            self.nav_buttons = {}
            self.page_instance = None

            self.create_layout()

            self.show_page(
                self.current_page or "Settings"
            )

            messagebox.showinfo(
                "Settings Saved",
                "Your settings have been saved successfully."
            )

        except OSError as error:

            messagebox.showerror(
                "Settings Error",
                str(error)
            )

    def create_layout(self):

        self.sidebar = tk.Frame(
            self.root,
            bg=self.sidebar_color,
            width=220
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        self.content = tk.Frame(
            self.root,
            bg=self.bg_color
        )

        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

        tk.Label(
            self.sidebar,
            text="QR TOOLKIT",
            font=("Segoe UI", 20, "bold"),
            bg=self.sidebar_color,
            fg=self.accent_color
        ).pack(pady=(30, 10))

        tk.Label(
            self.sidebar,
            text="QR Code Management Suite",
            font=("Segoe UI", 9),
            bg=self.sidebar_color,
            fg=self.colors["muted"]
        ).pack(pady=(0, 30))

        pages = [
            "Home",
            "QR Reader",
            "QR Generator",
            "Security",
            "Settings",
            "About",
        ]

        for page in pages:
            self.create_navigation_button(page)

    def create_navigation_button(self, page_name):

        button = tk.Button(
            self.sidebar,
            text=page_name,
            font=("Segoe UI", 11),
            bg=self.sidebar_color,
            fg=self.text_color,
            activebackground=self.accent_color,
            activeforeground=self.colors["button_text"],
            relief="flat",
            anchor="w",
            padx=25,
            height=2,
            cursor="hand2",
            command=lambda: self.show_page(page_name)
        )

        button.pack(
            fill="x",
            padx=10,
            pady=4
        )

        self.nav_buttons[page_name] = button

    def show_page(self, page_name):

        if self.page_instance is not None:
            cleanup = getattr(
                self.page_instance,
                "clear_sensitive_data",
                None
            )

            if callable(cleanup):
                cleanup()

        # Destroy widgets from the previous page.
        for widget in self.content.winfo_children():
            widget.destroy()

        self.current_page = page_name
        self.page_instance = None
        # Start inactivity session only on sensitive pages.
        if page_name in ("QR Generator", "QR Reader"):
            self.session_manager.start(
                self.handle_session_timeout
            )
        else:
            self.session_manager.end()

        for name, button in self.nav_buttons.items():

            if name == page_name:
                button.configure(
                    bg=self.accent_color,
                    fg=self.colors["button_text"]
                )

            else:
                button.configure(
                    bg=self.sidebar_color,
                    fg=self.text_color
                )

        if page_name == "Home":

            self.page_instance = HomePage(
                self.content,
                self.show_page,
                self.colors
            )
            return

        if page_name == "QR Generator":

            self.page_instance = SecureGeneratorPage(
                self.content,
                self.settings,
                self.colors
            )
            return

        if page_name == "QR Reader":
            self.page_instance = SecureReaderPage(
                self.content,
                self,
                self.colors
            )
            return

        if page_name == "Settings":

            self.page_instance = SettingsPage(
                self.content,
                self.settings,
                self.save_settings,
                self.colors
            )
            return

        if page_name == "About":

            self.page_instance = AboutPage(
                self.content,
                self.colors
            )
            return

        if page_name == "Security":

            self.page_instance = SecurityPage(
                self.content,
                self,
                self.colors
            )
            return
    def handle_session_timeout(self):
        self.show_page("Home")
        messagebox.showwarning(
            "Session Expired",
            "Your session has expired due to inactivity.\n"
            "Return to Home and reopen sensitive files when needed."
        )

    def run(self):
        self.root.mainloop()

    def secure_shutdown(self):

        try:
            # Clear sensitive data from the current page.
            if self.page_instance is not None:

                cleanup = getattr(
                    self.page_instance,
                    "clear_sensitive_data",
                    None
                )

                if callable(cleanup):
                    cleanup()

        finally:
            try:
                # Stop the inactivity session timer.
                if hasattr(self, "session_manager"):
                    self.session_manager.end()

            finally:
                # Close the application window.
                self.root.destroy()


if __name__ == "__main__":

    root = tk.Tk()
    app = QRToolkitApp(root)
    app.run()
