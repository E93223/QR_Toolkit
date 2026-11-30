
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import zxingcpp


class ReaderPage:
    def __init__(self, parent):
        self.parent = parent

        # Theme
        self.bg_color = "#1E1E2E"
        self.card_color = "#313244"
        self.accent_color = "#00D4FF"
        self.text_color = "#FFFFFF"

        # Image references
        self.current_image = None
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
            padx=25,
            pady=15
        )

        # Title
        tk.Label(
            self.container,
            text="QR Code Reader",
            font=("Segoe UI", 23, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack(anchor="w", pady=(5, 5))

        tk.Label(
            self.container,
            text="Load an image and decode its QR Code content.",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg="#CDD6F4"
        ).pack(anchor="w", pady=(0, 15))

        # Select image button
        tk.Button(
            self.container,
            text="SELECT QR IMAGE",
            command=self.select_image,
            font=("Segoe UI", 10, "bold"),
            bg=self.accent_color,
            fg="#11111B",
            activebackground="#89DCEB",
            relief="flat",
            padx=20,
            pady=9,
            cursor="hand2"
        ).pack(anchor="w", pady=(0, 12))

        # Image preview
        self.preview_frame = tk.Frame(
            self.container,
            bg=self.card_color,
            padx=10,
            pady=10
        )
        self.preview_frame.pack(fill="x", pady=(0, 12))

        self.preview_label = tk.Label(
            self.preview_frame,
            text="No image selected",
            font=("Segoe UI", 10),
            bg=self.card_color,
            fg="#A6ADC8",
            height=7
        )
        self.preview_label.pack()

        # Scan button
        self.scan_button = tk.Button(
            self.container,
            text="SCAN QR CODE",
            command=self.scan_qr,
            font=("Segoe UI", 10, "bold"),
            bg="#A6E3A1",
            fg="#11111B",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2",
            state="disabled"
        )
        self.scan_button.pack(pady=(0, 12))

        # Result heading
        tk.Label(
            self.container,
            text="SCAN RESULT",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack(anchor="w", pady=(0, 6))

        # Result text box
        self.result_text = tk.Text(
            self.container,
            height=7,
            font=("Consolas", 10),
            bg=self.card_color,
            fg=self.text_color,
            insertbackground=self.text_color,
            relief="flat",
            wrap="word",
            padx=10,
            pady=10
        )
        self.result_text.pack(fill="both", expand=True)

        # Copy button
        tk.Button(
            self.container,
            text="COPY RESULT",
            command=self.copy_result,
            font=("Segoe UI", 9, "bold"),
            bg=self.card_color,
            fg=self.text_color,
            relief="flat",
            padx=18,
            pady=7,
            cursor="hand2"
        ).pack(anchor="w", pady=10)

        # Status
        self.status_label = tk.Label(
            self.container,
            text="Ready to scan",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg="#A6ADC8"
        )
        self.status_label.pack(anchor="w")

    def select_image(self):
        file_path = filedialog.askopenfilename(
            title="Select QR Code Image",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp *.webp"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return

        try:
            image = Image.open(file_path).convert("RGB")

            self.current_image = image

            # Create preview
            preview = image.copy()
            preview.thumbnail((400, 180))

            self.preview_image = ImageTk.PhotoImage(preview)

            self.preview_label.config(
                image=self.preview_image,
                text="",
                height=0
            )

            self.scan_button.config(state="normal")

            self.result_text.delete("1.0", "end")

            self.status_label.config(
                text="Image loaded successfully.",
                fg="#A6E3A1"
            )

        except Exception as error:
            self.current_image = None
            self.scan_button.config(state="disabled")

            messagebox.showerror(
                "Image Error",
                f"Cannot open image:\n{error}"
            )

    def format_qr_content(self, content):
        if not content.startswith("WIFI:"):
            return content

        wifi_data = content[5:].rstrip(";")
        fields = []
        current = ""
        escaped = False

        # Split fields while preserving escaped semicolons
        for char in wifi_data:
            if escaped:
                current += char
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == ";":
                fields.append(current)
                current = ""
            else:
                current += char

        if current:
            fields.append(current)

        labels = {
            "S": "Network Name (SSID)",
            "T": "Security Type",
            "P": "Password",
            "H": "Hidden Network"
        }

        result = ["Wi-Fi QR Code Information", ""]

        for field in fields:
            if ":" not in field:
                continue

            key, value = field.split(":", 1)

            # Restore escaped characters
            value = (
                value.replace(r"\;", ";")
                .replace(r"\:", ":")
                .replace(r"\\", "\\")
            )

            label = labels.get(key, key)

            result.append(f"{label}: {value}")

        return "\n".join(result)

    def scan_qr(self):
        if self.current_image is None:
            messagebox.showwarning(
                "No Image",
                "Please select an image first."
            )
            return

        try:
            barcodes = zxingcpp.read_barcodes(
                self.current_image
            )

            self.result_text.delete("1.0", "end")

            if not barcodes:
                self.result_text.insert(
                    "end",
                    "No QR Code detected by ZXing-C++."
                )

                self.status_label.config(
                    text="No QR Code detected.",
                    fg="#F38BA8"
                )
                return

            for index, barcode in enumerate(barcodes, start=1):
                formatted_content = self.format_qr_content(
                    barcode.text
                )

                self.result_text.insert(
                    "end",
                    f"QR Code {index}:\n"
                    f"{formatted_content}\n\n"
                )

            self.status_label.config(
                text=f"{len(barcodes)} QR Code(s) detected successfully!",
                fg="#A6E3A1"
            )

        except Exception as error:
            messagebox.showerror(
                "Scanning Error",
                str(error)
            )

            self.status_label.config(
                text="QR scanning failed.",
                fg="#F38BA8"
            )

    def copy_result(self):
        result = self.result_text.get(
            "1.0",
            "end-1c"
        ).strip()

        if not result:
            messagebox.showwarning(
                "Empty Result",
                "There is no result to copy."
            )
            return

        self.parent.clipboard_clear()
        self.parent.clipboard_append(result)
        self.parent.update()

        self.status_label.config(
            text="Result copied successfully!",
            fg="#A6E3A1"
        )
