
import io

import qrcode
from qrcode.constants import ERROR_CORRECT_H
from core.security_policy import validate_qr_data

def generate_qr_png(
    data: str,
    fill_color: str = "#000000",
    back_color: str = "#FFFFFF",
) -> bytes:
    """
    Generate a QR code directly in memory.

    Returns:
        PNG image bytes without writing a temporary file.
    """

    validate_qr_data(data)

    if not isinstance(fill_color, str) or not fill_color:
        raise ValueError("Invalid QR foreground color.")

    if not isinstance(back_color, str) or not back_color:
        raise ValueError("Invalid QR background color.")

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color=fill_color,
        back_color=back_color,
    )

    image_buffer = io.BytesIO()

    image.save(
        image_buffer,
        format="PNG",
    )

    return image_buffer.getvalue()
