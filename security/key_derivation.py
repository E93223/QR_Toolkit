from argon2.low_level import Type, hash_secret_raw
from core.security_policy import validate_password


# Argon2id security parameters
ARGON2_TIME_COST = 3
ARGON2_MEMORY_COST = 65536  # KiB = 64 MiB
ARGON2_PARALLELISM = 4
ARGON2_HASH_LENGTH = 32  # 256-bit key
ARGON2_SALT_LENGTH = 16  # Minimum salt length


def derive_key(password: str, salt: bytes) -> bytes:
    """
    Derive a 256-bit encryption key from a password using Argon2id.

    The salt must be randomly generated and unique for each vault file.
    The password is never stored by this module.
    """
    validate_password(password)

    if not isinstance(salt, bytes):
        raise TypeError("Salt must be bytes.")

    if len(salt) < ARGON2_SALT_LENGTH:
        raise ValueError("Salt must contain at least 16 bytes.")

    password_bytes = password.encode("utf-8")

    if len(password_bytes) > 1024:
        raise ValueError("Password is too long.")

    return hash_secret_raw(
        secret=password_bytes,
        salt=salt,
        time_cost=ARGON2_TIME_COST,
        memory_cost=ARGON2_MEMORY_COST,
        parallelism=ARGON2_PARALLELISM,
        hash_len=ARGON2_HASH_LENGTH,
        type=Type.ID,
    )
