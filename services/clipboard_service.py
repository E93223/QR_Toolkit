
import ctypes
import sys
from ctypes import wintypes

from core.security_policy import CLIPBOARD_TIMEOUT_SECONDS


class SecureClipboard:

    CF_UNICODETEXT = 13
    GMEM_MOVEABLE = 0x0002

    def __init__(self, root):
        self.root = root
        self._after_id = None
        self._copied_text = None
        self._clipboard_sequence = None

    def _windows_api(self):

        user32 = ctypes.WinDLL("user32", use_last_error=True)
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

        user32.OpenClipboard.argtypes = [wintypes.HWND]
        user32.OpenClipboard.restype = wintypes.BOOL

        user32.EmptyClipboard.argtypes = []
        user32.EmptyClipboard.restype = wintypes.BOOL

        user32.CloseClipboard.argtypes = []
        user32.CloseClipboard.restype = wintypes.BOOL

        user32.SetClipboardData.argtypes = [
            wintypes.UINT,
            wintypes.HANDLE
        ]
        user32.SetClipboardData.restype = wintypes.HANDLE

        user32.RegisterClipboardFormatW.argtypes = [
            wintypes.LPCWSTR
        ]
        user32.RegisterClipboardFormatW.restype = wintypes.UINT

        user32.GetClipboardSequenceNumber.argtypes = []
        user32.GetClipboardSequenceNumber.restype = wintypes.DWORD

        kernel32.GlobalAlloc.argtypes = [
            wintypes.UINT,
            ctypes.c_size_t
        ]
        kernel32.GlobalAlloc.restype = wintypes.HGLOBAL

        kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalLock.restype = ctypes.c_void_p

        kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalUnlock.restype = wintypes.BOOL

        kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalFree.restype = wintypes.HGLOBAL

        return user32, kernel32

    def _allocate_clipboard_data(
        self,
        kernel32,
        data: bytes
    ):

        memory = kernel32.GlobalAlloc(
            self.GMEM_MOVEABLE,
            len(data)
        )

        if not memory:
            raise MemoryError("Unable to allocate clipboard memory.")

        locked_memory = kernel32.GlobalLock(memory)

        if not locked_memory:
            kernel32.GlobalFree(memory)
            raise OSError("Unable to lock clipboard memory.")

        try:
            ctypes.memmove(
                locked_memory,
                data,
                len(data)
            )
        finally:
            kernel32.GlobalUnlock(memory)

        return memory
    def _set_windows_clipboard(self, text: str):

        user32, kernel32 = self._windows_api()

        hwnd = self.root.winfo_id()

        if not user32.OpenClipboard(hwnd):
            raise OSError("Unable to open Windows clipboard.")

        allocated_handles = []
        transferred_handles = []
        clipboard_sequence = None

        try:

            if not user32.EmptyClipboard():
                raise OSError("Unable to empty Windows clipboard.")

            unicode_data = (
                text.encode("utf-16-le") + b"\x00\x00"
            )

            text_memory = self._allocate_clipboard_data(
                kernel32,
                unicode_data
            )

            allocated_handles.append(text_memory)

            if not user32.SetClipboardData(
                self.CF_UNICODETEXT,
                text_memory
            ):
                raise OSError("Unable to set clipboard text.")

            transferred_handles.append(text_memory)

            security_formats = [
                ("ExcludeClipboardContentFromMonitorProcessing", 1),
                ("CanIncludeInClipboardHistory", 0),
                ("CanUploadToCloudClipboard", 0),
            ]

            for format_name, value in security_formats:

                format_id = user32.RegisterClipboardFormatW(
                    format_name
                )

                if not format_id:
                    raise OSError(
                        f"Unable to register format: {format_name}"
                    )

                format_memory = self._allocate_clipboard_data(
                    kernel32,
                    value.to_bytes(4, "little")
                )

                allocated_handles.append(format_memory)

                if not user32.SetClipboardData(
                    format_id,
                    format_memory
                ):
                    raise OSError(
                        f"Unable to set format: {format_name}"
                    )

                transferred_handles.append(format_memory)

        except Exception:

            user32.EmptyClipboard()
            raise

        finally:

            user32.CloseClipboard()

            for memory in allocated_handles:

                if memory not in transferred_handles:
                    kernel32.GlobalFree(memory)

        clipboard_sequence = user32.GetClipboardSequenceNumber()

        return clipboard_sequence


    def _clear_windows_clipboard(self):

        user32, _ = self._windows_api()

        current_sequence = user32.GetClipboardSequenceNumber()

        if current_sequence != self._clipboard_sequence:
            return

        hwnd = self.root.winfo_id()

        if not user32.OpenClipboard(hwnd):
            raise OSError("Unable to open Windows clipboard for cleanup.")

        try:

            current_sequence = user32.GetClipboardSequenceNumber()

            if current_sequence == self._clipboard_sequence:

                if not user32.EmptyClipboard():
                    raise OSError("Unable to clear Windows clipboard.")

        finally:
            user32.CloseClipboard()

    def copy_for_seconds(
        self,
        text: str,
        seconds: int = CLIPBOARD_TIMEOUT_SECONDS
    ):

        if not isinstance(text, str):
            raise TypeError("Clipboard content must be text.")

        if not text:
            raise ValueError("Clipboard content cannot be empty.")

        if not isinstance(seconds, int) or seconds <= 0:
            raise ValueError("Duration must be a positive integer.")

        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None

        if sys.platform == "win32":

            sequence = self._set_windows_clipboard(text)
            self._clipboard_sequence = sequence

        else:

            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.root.update()

            self._clipboard_sequence = None

        self._copied_text = text

        self._after_id = self.root.after(
            seconds * 1000,
            self._clear_if_unchanged
        )

    def _clear_if_unchanged(self):

        self._after_id = None

        try:

            if sys.platform == "win32":

                self._clear_windows_clipboard()

            else:

                current_text = self.root.clipboard_get()

                if current_text == self._copied_text:
                    self.root.clipboard_clear()
                    self.root.update()

        except Exception as error:

            print(
                f"Secure clipboard cleanup failed: {error}"
            )

        finally:

            self._copied_text = None
            self._clipboard_sequence = None

    def cancel(self):

        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None

        try:

            if self._copied_text is not None:

                if sys.platform == "win32":

                    self._clear_windows_clipboard()

                else:

                    current_text = self.root.clipboard_get()

                    if current_text == self._copied_text:
                        self.root.clipboard_clear()
                        self.root.update()

        except Exception as error:

            print(
                f"Secure clipboard cancellation failed: {error}"
            )

        finally:

            self._copied_text = None
            self._clipboard_sequence = None
