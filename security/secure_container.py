
import secrets
import struct

from cryptography.exceptions import InvalidTag
from core.security_policy import MAX_VAULT_PAYLOAD_SIZE

from security.crypto_service import encrypt_data, decrypt_data
from security.key_derivation import (
    derive_key,
    ARGON2_TIME_COST,
    ARGON2_MEMORY_COST,
    ARGON2_PARALLELISM,
)


# Container format
MAGIC = b"QRVLT001"
FORMAT_VERSION = 1

KDF_ID_ARGON2ID = 1
CIPHER_ID_AES256_GCM = 1

SALT_LENGTH = 16
NONCE_LENGTH = 12

# Maximum plaintext payload: 10 MiB
MAX_PAYLOAD_SIZE = MAX_VAULT_PAYLOAD_SIZE

# Header fields:
# Magic, version, KDF ID, cipher ID, reserved,
# Argon2 memory, time, parallelism, salt, nonce
HEADER_FORMAT = ">8sBBBBIII16s12s"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)

AUTH_TAG_LENGTH = 16


def _build_header(salt: bytes, nonce: bytes) -> bytes:
    """Build the authenticated binary container header."""

    return struct.pack(
        HEADER_FORMAT,
        MAGIC,
        FORMAT_VERSION,
        KDF_ID_ARGON2ID,
        CIPHER_ID_AES256_GCM,
        0,
        ARGON2_MEMORY_COST,
        ARGON2_TIME_COST,
        ARGON2_PARALLELISM,
        salt,
        nonce,
    )


def create_container(data: bytes, password: str) -> bytes:
    """Encrypt data and create a QR Vault container."""

    if not isinstance(data, bytes):
        raise TypeError("Data must be bytes.")

    if not data:
        raise ValueError("Data cannot be empty.")

    if len(data) > MAX_PAYLOAD_SIZE:
        raise ValueError("Data exceeds the maximum allowed size.")

    if not isinstance(password, str):
        raise TypeError("Password must be a string.")

    if not password:
        raise ValueError("Password cannot be empty.")

    salt = secrets.token_bytes(SALT_LENGTH)
    nonce = secrets.token_bytes(NONCE_LENGTH)

    header = _build_header(salt, nonce)

    key = derive_key(password, salt)

    ciphertext, _ = encrypt_data(
        data,
        key,
        associated_data=header,
        nonce=nonce,
    )

    return header + ciphertext


def open_container(container: bytes, password: str) -> bytes:
    """Validate and decrypt a QR Vault container."""

    if not isinstance(container, bytes):
        raise TypeError("Container must be bytes.")

    if len(container) < HEADER_SIZE + AUTH_TAG_LENGTH + 1:
        raise ValueError("Container is too short.")

    if len(container) > HEADER_SIZE + MAX_PAYLOAD_SIZE + AUTH_TAG_LENGTH:
        raise ValueError("Container exceeds the maximum allowed size.")

    if not isinstance(password, str):
        raise TypeError("Password must be a string.")

    if not password:
        raise ValueError("Password cannot be empty.")

    header = container[:HEADER_SIZE]
    ciphertext = container[HEADER_SIZE:]

    try:
        (
            magic,
            version,
            kdf_id,
            cipher_id,
            reserved,
            memory_cost,
            time_cost,
            parallelism,
            salt,
            nonce,
        ) = struct.unpack(HEADER_FORMAT, header)

    except struct.error:
        raise ValueError("Invalid QR Vault header.") from None

    if magic != MAGIC:
        raise ValueError("Invalid QR Vault file.")

    if version != FORMAT_VERSION:
        raise ValueError("Unsupported container version.")

    if kdf_id != KDF_ID_ARGON2ID:
        raise ValueError("Unsupported key derivation algorithm.")

    if cipher_id != CIPHER_ID_AES256_GCM:
        raise ValueError("Unsupported encryption algorithm.")

    if reserved != 0:
        raise ValueError("Invalid reserved header field.")

    # Accept only the KDF parameters supported by this version.
    if (
        memory_cost != ARGON2_MEMORY_COST
        or time_cost != ARGON2_TIME_COST
        or parallelism != ARGON2_PARALLELISM
    ):
        raise ValueError("Unsupported or unsafe KDF parameters.")

    key = derive_key(password, salt)

    try:
        return decrypt_data(
            ciphertext,
            key,
            nonce,
            associated_data=header,
        )

    except InvalidTag:
        raise ValueError(
            "Incorrect password or damaged QR Vault file."
        ) from None
