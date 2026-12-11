from core.security_policy import SESSION_TIMEOUT_SECONDS

class SessionManager:
    def __init__(
        self,
        root,
        timeout_seconds: int = SESSION_TIMEOUT_SECONDS
    ):
        if (
            isinstance(timeout_seconds, bool)
            or not isinstance(timeout_seconds, int)
            or timeout_seconds <= 0
        ):
            raise ValueError(
                "Session timeout must be a positive integer."
            )

        self.root = root
        self.timeout_ms = timeout_seconds * 1000
        self._after_id = None
        self._active = False
        self._on_timeout = None


    @property
    def is_active(self) -> bool:
        return self._active

    def start(self, on_timeout=None):
        self.end()

        self._active = True
        self._on_timeout = on_timeout
        self._schedule_timeout()

    def refresh(self):
        if not self._active:
            return

        self._schedule_timeout()

    def _schedule_timeout(self):
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)

        self._after_id = self.root.after(
            self.timeout_ms,
            self._handle_timeout
        )

    def _handle_timeout(self):
        self._after_id = None
        self._active = False

        callback = self._on_timeout
        self._on_timeout = None

        if callback is not None:
            callback()

    def end(self):
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None

        self._active = False
        self._on_timeout = None
