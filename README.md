# QR Toolkit

**A Desktop QR Code Management Suite built with Python.**

QR Toolkit is a graphical desktop application that combines two essential QR Code utilities in one integrated interface: QR Code Generator and QR Code Reader.

Built with Python and Tkinter, it provides a simple and user-friendly environment for creating, customizing, scanning, and managing QR Codes.

## Features

### QR Code Generator
- Generate QR Codes from text and URLs.
- Customize QR Code foreground color.
- Customize background color.
- Preview generated QR Codes.
- Save QR Codes as PNG or JPEG images.
- High error correction level (Level H).

### QR Code Reader
- Load QR Code images from your computer.
- Support PNG, JPG, JPEG, BMP, and WEBP formats.
- Decode QR Codes using the ZXing-C++ engine.
- Display extracted QR Code content.
- Detect and display multiple QR Codes from an image.
- Format Wi-Fi QR Code information into readable fields.
- Copy decoded results to the clipboard.

## Technologies Used

- **Python** â€” Core programming language.
- **Tkinter** â€” Graphical user interface.
- **qrcode** â€” QR Code generation.
- **Pillow** â€” Image processing and preview.
- **ZXing-C++** â€” QR Code detection and decoding.

## Project Structure

```text
QR_Toolkit/
|
|-- main.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|-- QR_Toolkit.spec
|
|-- modules/
|   |-- home.py
|   |-- generator.py
|   |-- reader.py
|   |-- settings.py
|   |-- theme.py
|   |-- about.py
|
|-- assets/
|   |-- icons/
|   |-- images/
|
|-- generated_qr/
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/E93223/QR_Toolkit.git
```

### 2. Navigate to the Project Directory

```bash
cd QR_Toolkit
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Launch QR Toolkit using:

```bash
python main.py
```

## Interface

QR Toolkit provides a unified graphical interface with dedicated sections for:

- Home
- QR Reader
- QR Generator
- Settings
- About

## Requirements

- Python 3
- Tkinter support
- Windows, macOS, or Linux
- Required Python packages listed in `requirements.txt`


## Project Status

**Version 1.1.0 - Feature Update**

QR Toolkit is an actively developed desktop application. This release introduces new interface customization and application management features while preserving the original QR Code generation and reading functionality.

### What's New in Version 1.1.0

- Added Dark and Light themes.
- Added persistent application settings.
- Added customizable default QR Code colors.
- Added configurable default save location.
- Added a dedicated About page.
- Improved visual consistency across application pages.

## Version History

### v1.1.0
- Introduced Dark and Light themes.
- Expanded application settings.
- Added About page.
- Improved user interface consistency.

### v1.0.0
- Initial release of QR Toolkit.
- QR Code Generator.
- QR Code Reader.
- PNG and JPEG image support.

---

**Built with Python.**
