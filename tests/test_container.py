
import unittest

from security.secure_container import (
    create_container,
    open_container,
    MAGIC,
)


class TestSecureContainer(unittest.TestCase):

    def setUp(self):
        self.password = "Strong-Password-2026!"
        self.payload = b"QR Toolkit Vault Test Payload"

    def test_container_magic_header(self):

        container = create_container(
            self.payload,
            self.password
        )

        self.assertTrue(container.startswith(MAGIC))

    def test_container_roundtrip(self):

        container = create_container(
            self.payload,
            self.password
        )

        recovered = open_container(
            container,
            self.password
        )

        self.assertEqual(recovered, self.payload)

    def test_wrong_password_is_rejected(self):

        container = create_container(
            self.payload,
            self.password
        )

        with self.assertRaises(ValueError):

            open_container(
                container,
                "Another-Password-2026!"
            )

    def test_tampered_container_is_rejected(self):

        container = bytearray(
            create_container(
                self.payload,
                self.password
            )
        )

        container[-1] ^= 1

        with self.assertRaises(ValueError):

            open_container(
                bytes(container),
                self.password
            )

    def test_independent_containers_use_different_salts_and_nonces(self):

        first = create_container(
            self.payload,
            self.password
        )

        second = create_container(
            self.payload,
            self.password
        )

        self.assertNotEqual(first, second)

        self.assertNotEqual(
            first[24:40],
            second[24:40]
        )

        self.assertNotEqual(
            first[40:52],
            second[40:52]
        )


if __name__ == "__main__":
    unittest.main()
