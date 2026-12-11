
import unittest
from unittest.mock import Mock, patch

from services.clipboard_service import SecureClipboard


class TestSecureClipboard(unittest.TestCase):

    def setUp(self):
        self.root = Mock()
        self.root.after.return_value = "timer_1"

        self.clipboard = SecureClipboard(self.root)

    @patch("services.clipboard_service.sys.platform", "win32")
    @patch.object(
        SecureClipboard,
        "_set_windows_clipboard",
        return_value=100
    )
    def test_copy_schedules_timeout(
        self,
        mock_set_clipboard
    ):
        self.clipboard.copy_for_seconds(
            "SECRET-CONTENT",
            seconds=5
        )

        mock_set_clipboard.assert_called_once_with(
            "SECRET-CONTENT"
        )

        self.assertEqual(
            self.clipboard._copied_text,
            "SECRET-CONTENT"
        )

        self.assertEqual(
            self.clipboard._clipboard_sequence,
            100
        )

        self.root.after.assert_called_once_with(
            5000,
            unittest.mock.ANY
        )

        self.assertEqual(
            self.clipboard._after_id,
            "timer_1"
        )

    def test_rejects_non_string_content(self):
        with self.assertRaises(TypeError):
            self.clipboard.copy_for_seconds(123)

    def test_rejects_empty_content(self):
        with self.assertRaises(ValueError):
            self.clipboard.copy_for_seconds("")

    def test_rejects_invalid_timeout(self):
        for seconds in (0, -1, 1.5, "5"):
            with self.subTest(seconds=seconds):
                with self.assertRaises(ValueError):
                    self.clipboard.copy_for_seconds(
                        "SECRET-CONTENT",
                        seconds=seconds
                    )

    @patch.object(
        SecureClipboard,
        "_clear_windows_clipboard"
    )
    def test_clear_if_unchanged_clears_internal_state(
        self,
        mock_clear
    ):
        self.clipboard._copied_text = "SECRET-CONTENT"
        self.clipboard._clipboard_sequence = 100
        self.clipboard._after_id = "timer_1"

        self.clipboard._clear_if_unchanged()

        mock_clear.assert_called_once()

        self.assertIsNone(
            self.clipboard._copied_text
        )

        self.assertIsNone(
            self.clipboard._clipboard_sequence
        )

        self.assertIsNone(
            self.clipboard._after_id
        )

    @patch.object(
        SecureClipboard,
        "_clear_windows_clipboard"
    )
    def test_cancel_stops_timer_and_clears_state(
        self,
        mock_clear
    ):
        self.clipboard._after_id = "timer_1"
        self.clipboard._copied_text = "SECRET-CONTENT"
        self.clipboard._clipboard_sequence = 100

        self.clipboard.cancel()

        self.root.after_cancel.assert_called_once_with(
            "timer_1"
        )

        mock_clear.assert_called_once()

        self.assertIsNone(
            self.clipboard._after_id
        )

        self.assertIsNone(
            self.clipboard._copied_text
        )

        self.assertIsNone(
            self.clipboard._clipboard_sequence
        )


if __name__ == "__main__":
    unittest.main()
