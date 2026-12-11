
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# AES-256-GCM security parameters
AES_KEY_LENGTH = 32       # 256-bit key
AES_NONCE_LENGTH = 12     # 96-bit nonce
AES_TAG_LENGTH = 16       # 128-bit authentication tag

def encrypt_data(
    data: bytes,
    key: bytes,
    associated_data: bytes = b"",
    nonce: bytes | None = None
) -> tuple[bytes, bytes]:
    """
    Encrypt data using AES-256-GCM.

    Returns:
        ciphertext: Encrypted data including the authentication tag.
        nonce: Random 12-byte nonce.
    """
    if not isinstance(data, bytes):
        raise TypeError("Data must be bytes.")

    if not data:
        raise ValueError("Data cannot be empty.")

    if not isinstance(key, bytes):
        raise TypeError("Key must be bytes.")

    if len(key) != AES_KEY_LENGTH:
        raise ValueError("AES-256 requires a 32-byte key.")

    if not isinstance(associated_data, bytes):
        raise TypeError("Associated data must be bytes.")

    if nonce is None:
        nonce = os.urandom(AES_NONCE_LENGTH)
    elif not isinstance(nonce, bytes) or len(nonce) != AES_NONCE_LENGTH:
        raise ValueError("Nonce must contain exactly 12 bytes.")
    aesgcm = AESGCM(key)

    ciphertext = aesgcm.encrypt(
        nonce,
        data,
        associated_data
    )

    return ciphertext, nonce


def decrypt_data(
    ciphertext: bytes,
    key: bytes,
    nonce: bytes,
    associated_data: bytes = b""
) -> bytes:
    """
    Decrypt data using AES-256-GCM.

    Authentication is verified before plaintext is returned.
    """
    if not isinstance(ciphertext, bytes):
        raise TypeError("Ciphertext must be bytes.")

    if len(ciphertext) <= AES_TAG_LENGTH:
        raise ValueError("Ciphertext is too short.")

    if not isinstance(key, bytes):
        raise TypeError("Key must be bytes.")

    if len(key) != AES_KEY_LENGTH:
        raise ValueError("AES-256 requires a 32-byte key.")

    if not isinstance(nonce, bytes):
        raise TypeError("Nonce must be bytes.")

    if len(nonce) != AES_NONCE_LENGTH:
        raise ValueError("Nonce must contain exactly 12 bytes.")

    if not isinstance(associated_data, bytes):
        raise TypeError("Associated data must be bytes.")

    aesgcm = AESGCM(key)

    return aesgcm.decrypt(
        nonce,
        ciphertext,
        associated_data
    )
