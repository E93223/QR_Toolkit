
from pathlib import Path

from services.qr_service import generate_qr_png
from security.secure_container import create_container, open_container


VAULT_EXTENSION = ".qrvault"


def save_secure_qr(
    data: str,
    password: str,
    output_path: str,
    fill_color: str = "#000000",
    back_color: str = "#FFFFFF",
) -> Path:
    """
    Generate a QR image in memory, encrypt it,
    and save it as a .qrvault file.
    """

    destination = Path(output_path)

    if destination.suffix.lower() != VAULT_EXTENSION:
        raise ValueError("Output file must use the .qrvault extension.")

    if destination.exists():
        raise FileExistsError("The destination file already exists.")

    # Generate PNG directly in memory.
    png_data = generate_qr_png(
        data,
        fill_color=fill_color,
        back_color=back_color,
    )

    # Encrypt PNG data using the supplied password.
    encrypted_container = create_container(
        png_data,
        password,
    )

    # Create the destination directory if necessary.
    destination.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Save only the encrypted container.
    with destination.open("xb") as file:
        file.write(encrypted_container)

    return destination


def extract_secure_qr(
    vault_path: str,
    password: str,
) -> bytes:
    """
    Decrypt a .qrvault file and return PNG bytes in memory.

    No decrypted image file is written to disk.
    """

    source = Path(vault_path)

    if source.suffix.lower() != VAULT_EXTENSION:
        raise ValueError("Selected file is not a .qrvault file.")

    if not source.is_file():
        raise FileNotFoundError("QR Vault file was not found.")

    # Check file size before reading it.
    from security.secure_container import (
        HEADER_SIZE,
        MAX_PAYLOAD_SIZE,
        AUTH_TAG_LENGTH,
    )

    max_file_size = HEADER_SIZE + MAX_PAYLOAD_SIZE + AUTH_TAG_LENGTH

    if source.stat().st_size > max_file_size:
        raise ValueError("QR Vault file exceeds the maximum allowed size.")

    encrypted_container = source.read_bytes()

    # Decrypt entirely in memory.
    png_data = open_container(
        encrypted_container,
        password,
    )

    # Verify that decrypted content is a PNG image.
    if not png_data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("Decrypted content is not a valid PNG image.")

    return png_data
