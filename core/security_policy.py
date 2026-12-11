
# QR Toolkit Secure Edition - Security Policy

# Password policy
MIN_PASSWORD_LENGTH = 12
MAX_PASSWORD_BYTES = 1024

# Clipboard policy
CLIPBOARD_TIMEOUT_SECONDS = 5

# Session policy
SESSION_TIMEOUT_SECONDS = 60

# Secure container policy
MAX_VAULT_PAYLOAD_SIZE = 10 * 1024 * 1024  # 10 MiB

# QR data policy
MAX_QR_DATA_BYTES = 1273


def validate_password(password: str) -> None:
    """Validate a password according to the application policy."""

    if not isinstance(password, str):
        raise TypeError("Password must be a string.")

    if len(password) < MIN_PASSWORD_LENGTH:
        raise ValueError(
            f"Password must contain at least {MIN_PASSWORD_LENGTH} characters."
        )

    if len(password.encode("utf-8")) > MAX_PASSWORD_BYTES:
        raise ValueError("Password exceeds the maximum allowed size.")


def validate_qr_data(data: str) -> None:
    """Validate QR text data before generating a QR code."""

    if not isinstance(data, str):
        raise TypeError("QR data must be a string.")

    if not data.strip():
        raise ValueError("QR data cannot be empty.")

    if len(data.encode("utf-8")) > MAX_QR_DATA_BYTES:
        raise ValueError("QR data exceeds the maximum allowed size.")
