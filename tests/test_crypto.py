
import os
import unittest

from cryptography.exceptions import InvalidTag

from security.crypto_service import encrypt_data, decrypt_data
from security.key_derivation import derive_key


class TestCryptoService(unittest.TestCase):

    def setUp(self):
        self.password = "Strong-Password-2026!"
        self.salt = os.urandom(16)
        self.key = derive_key(self.password, self.salt)
        self.plaintext = b"QR Toolkit Secure Test"

    def test_encryption_and_decryption(self):

        ciphertext, nonce = encrypt_data(
            self.plaintext,
            self.key
        )

        decrypted = decrypt_data(
            ciphertext,
            self.key,
            nonce
        )

        self.assertEqual(decrypted, self.plaintext)

    def test_nonce_is_12_bytes(self):

        _, nonce = encrypt_data(
            self.plaintext,
            self.key
        )

        self.assertEqual(len(nonce), 12)

    def test_different_encryptions_use_different_nonces(self):

        _, nonce1 = encrypt_data(
            self.plaintext,
            self.key
        )

        _, nonce2 = encrypt_data(
            self.plaintext,
            self.key
        )

        self.assertNotEqual(nonce1, nonce2)

    def test_tampered_ciphertext_is_rejected(self):

        ciphertext, nonce = encrypt_data(
            self.plaintext,
            self.key
        )

        tampered = bytearray(ciphertext)
        tampered[0] ^= 1

        with self.assertRaises(InvalidTag):

            decrypt_data(
                bytes(tampered),
                self.key,
                nonce
            )

    def test_wrong_key_is_rejected(self):

        wrong_key = os.urandom(32)

        ciphertext, nonce = encrypt_data(
            self.plaintext,
            self.key
        )

        with self.assertRaises(InvalidTag):

            decrypt_data(
                ciphertext,
                wrong_key,
                nonce
            )


if __name__ == "__main__":
    unittest.main()
