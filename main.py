
import tkinter as tk
from modules.home import HomePage
from modules.generator import GeneratorPage
from modules.reader import ReaderPage


class QRToolkitApp:
    def __init__(self, root):
        self.root = root

        self.root.title("QR Toolkit")
        self.root.geometry("1000x700")
        self.root.minsize(850, 600)
        self.root.configure(bg="#1E1E2E")

        self.bg_color = "#1E1E2E"
        self.sidebar_color = "#181825"
        self.accent_color = "#00D4FF"
        self.text_color = "#FFFFFF"

        self.nav_buttons = {}
        self.current_page = None
        self.page_instance = None

        self.create_layout()
        self.show_page("Home")

    def create_layout(self):
        self.sidebar = tk.Frame(
            self.root,
            bg=self.sidebar_color,
            width=220
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.content = tk.Frame(
            self.root,
            bg=self.bg_color
        )
        self.content.pack(side="right", fill="both", expand=True)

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
            fg="#A6ADC8"
        ).pack(pady=(0, 30))

        pages = [
            "Home",
            "QR Reader",
            "QR Generator",
            "Settings",
            "About"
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
            activeforeground="#000000",
            relief="flat",
            anchor="w",
            padx=25,
            height=2,
            cursor="hand2",
            command=lambda: self.show_page(page_name)
        )

        button.pack(fill="x", padx=10, pady=4)
        self.nav_buttons[page_name] = button

    def show_page(self, page_name):
        for widget in self.content.winfo_children():
            widget.destroy()

        self.current_page = page_name
        self.page_instance = None

        for name, button in self.nav_buttons.items():
            if name == page_name:
                button.configure(
                    bg=self.accent_color,
                    fg="#000000"
                )
            else:
                button.configure(
                    bg=self.sidebar_color,
                    fg=self.text_color
                )

        if page_name == "Home":
            self.page_instance = HomePage(
                self.content,
                self.show_page
            )
            return
        
        if page_name == "QR Generator":
            self.page_instance = GeneratorPage(
                self.content
            )
            return
        if page_name == "QR Reader":
            self.page_instance = ReaderPage(
                self.content
         )
            return

    
        page_titles = {
            "QR Reader": "QR Code Reader",
            "QR Generator": "QR Code Generator",
            "Settings": "Application Settings",
            "About": "About QR Toolkit"
        }

        descriptions = {
            "QR Reader": "Read and decode QR Codes from image files.",
            "QR Generator": "Create and customize your own QR Codes.",
            "Settings": "Application configuration will be available here.",
            "About": "QR Toolkit - QR Code Management Suite."
        }

        tk.Label(
            self.content,
            text=page_titles[page_name],
            font=("Segoe UI", 24, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack(pady=(100, 20))

        tk.Label(
            self.content,
            text=descriptions[page_name],
            font=("Segoe UI", 12),
            bg=self.bg_color,
            fg="#CDD6F4"
        ).pack(pady=10)


    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = QRToolkitApp(root)
    app.run()
