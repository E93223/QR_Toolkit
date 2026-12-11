
import unittest
from unittest.mock import Mock

from core.session_manager import SessionManager


class TestSessionManager(unittest.TestCase):

    def setUp(self):
        self.root = Mock()
        self.root.after.return_value = "timer_1"

        self.manager = SessionManager(self.root)

    def test_default_timeout_is_one_minute(self):
        self.assertEqual(
            self.manager.timeout_ms,
            60000
        )

    def test_start_activates_session_and_schedules_timeout(self):
        callback = Mock()

        self.manager.start(callback)

        self.assertTrue(self.manager.is_active)

        self.root.after.assert_called_once_with(
            60000,
            unittest.mock.ANY
        )

        self.assertEqual(
            self.manager._after_id,
            "timer_1"
        )

    def test_refresh_reschedules_timeout(self):
        self.manager.start()

        self.root.after_cancel.reset_mock()
        self.root.after.reset_mock()
        self.root.after.return_value = "timer_2"

        self.manager.refresh()

        self.root.after_cancel.assert_called_once_with(
            "timer_1"
        )

        self.root.after.assert_called_once_with(
            60000,
            unittest.mock.ANY
        )

        self.assertEqual(
            self.manager._after_id,
            "timer_2"
        )

    def test_timeout_deactivates_session_and_calls_callback(self):
        callback = Mock()

        self.manager.start(callback)
        timeout_function = self.root.after.call_args.args[1]

        timeout_function()

        self.assertFalse(self.manager.is_active)
        self.assertIsNone(self.manager._after_id)
        callback.assert_called_once()

    def test_end_deactivates_session_and_cancels_timer(self):
        self.manager.start()

        self.manager.end()

        self.assertFalse(self.manager.is_active)
        self.assertIsNone(self.manager._after_id)

        self.root.after_cancel.assert_called_once_with(
            "timer_1"
        )

    def test_refresh_does_nothing_when_session_is_inactive(self):
        self.manager.refresh()

        self.root.after.assert_not_called()
        self.root.after_cancel.assert_not_called()

    def test_invalid_timeout_is_rejected(self):
        for timeout in (0, -1, 1.5, "300", True):
            with self.subTest(timeout=timeout):
                with self.assertRaises(ValueError):
                    SessionManager(
                        self.root,
                        timeout_seconds=timeout
                    )


if __name__ == "__main__":
    unittest.main()
