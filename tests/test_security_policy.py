
import unittest

from core.security_policy import (
    MIN_PASSWORD_LENGTH,
    MAX_PASSWORD_BYTES,
    CLIPBOARD_TIMEOUT_SECONDS,
    SESSION_TIMEOUT_SECONDS,
    MAX_VAULT_PAYLOAD_SIZE,
    MAX_QR_DATA_BYTES,
    validate_password,
    validate_qr_data,
)


class TestSecurityPolicy(unittest.TestCase):

    def test_security_policy_constants(self):
        self.assertEqual(MIN_PASSWORD_LENGTH, 12)
        self.assertEqual(MAX_PASSWORD_BYTES, 1024)
        self.assertEqual(CLIPBOARD_TIMEOUT_SECONDS, 5)
        self.assertEqual(SESSION_TIMEOUT_SECONDS, 60)
        self.assertEqual(MAX_VAULT_PAYLOAD_SIZE, 10 * 1024 * 1024)
        self.assertEqual(MAX_QR_DATA_BYTES, 1273)

    def test_valid_password(self):
        validate_password("Strong-Password-2026!")

    def test_password_shorter_than_minimum_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_password("Short123!")

    def test_password_exceeding_byte_limit_is_rejected(self):
        password = "A" * 1025

        with self.assertRaises(ValueError):
            validate_password(password)

    def test_non_string_password_is_rejected(self):
        with self.assertRaises(TypeError):
            validate_password(123456789012)

    def test_valid_qr_data(self):
        validate_qr_data("QR Toolkit Secure Edition")

    def test_empty_qr_data_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_qr_data("")

    def test_whitespace_only_qr_data_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_qr_data("   \n\t")

    def test_qr_data_exceeding_byte_limit_is_rejected(self):
        data = "A" * (MAX_QR_DATA_BYTES + 1)

        with self.assertRaises(ValueError):
            validate_qr_data(data)

    def test_non_string_qr_data_is_rejected(self):
        with self.assertRaises(TypeError):
            validate_qr_data(12345)


if __name__ == "__main__":
    unittest.main()
