
import io
import unittest

from PIL import Image
import zxingcpp

from services.qr_service import generate_qr_png
from services.secure_storage import save_secure_qr, extract_secure_qr


class TestQRSecurity(unittest.TestCase):

    def setUp(self):
        self.payload = "QR Toolkit Secure End-to-End Test"
        self.password = "Strong-Password-2026!"

    def test_qr_png_is_generated_in_memory(self):

        png_data = generate_qr_png(self.payload)

        self.assertTrue(
            png_data.startswith(b"\x89PNG\r\n\x1a\n")
        )

        image = Image.open(io.BytesIO(png_data))
        self.assertEqual(image.format, "PNG")

    def test_qr_vault_roundtrip_and_decode(self):

        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as temp_dir:

            vault_path = (
                Path(temp_dir) / "secure_test.qrvault"
            )

            save_secure_qr(
                self.payload,
                self.password,
                vault_path
            )

            self.assertTrue(vault_path.exists())

            png_data = extract_secure_qr(
                vault_path,
                self.password
            )

            image = Image.open(
                io.BytesIO(png_data)
            ).convert("RGB")

            results = zxingcpp.read_barcodes(
                image,
                formats=zxingcpp.BarcodeFormat.QRCode
            )

            valid_results = [
                result for result in results
                if result.valid
            ]

            self.assertTrue(valid_results)

            self.assertEqual(
                valid_results[0].text,
                self.payload
            )

    def test_wrong_password_is_rejected(self):

        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as temp_dir:

            vault_path = (
                Path(temp_dir) / "wrong_password.qrvault"
            )

            save_secure_qr(
                self.payload,
                self.password,
                vault_path
            )

            with self.assertRaises(ValueError):

                extract_secure_qr(
                    vault_path,
                    "Wrong-Password-2026!"
                )


if __name__ == "__main__":
    unittest.main()
