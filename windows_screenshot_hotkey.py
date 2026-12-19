"""Windows screenshot utility: Ctrl+Alt+S saves, Ctrl+Alt+Q quits.

Requirements: Windows and Pillow (install with: py -m pip install pillow).
Run: py windows_screenshot_hotkey.py
"""

import ctypes
from ctypes import wintypes
from datetime import datetime
from pathlib import Path
import sys


HOTKEY_CAPTURE = 1
HOTKEY_QUIT = 2
WM_HOTKEY = 0x0312
MOD_ALT = 0x0001
MOD_CONTROL = 0x0002
MOD_NOREPEAT = 0x4000
VK_S = 0x53
VK_Q = 0x51


def capture_screenshot() -> None:
    """Capture all connected displays and save a timestamped PNG."""
    from PIL import ImageGrab

    destination = Path.home() / "Pictures" / "Screenshots"
    destination.mkdir(parents=True, exist_ok=True)
    filename = datetime.now().strftime("screenshot_%Y%m%d_%H%M%S_%f.png")
    path = destination / filename
    image = ImageGrab.grab(all_screens=True)
    image.save(path, format="PNG")
    print(f"Saved: {path}", flush=True)


def main() -> int:
    if sys.platform != "win32":
        print("This script must be run on Windows.", file=sys.stderr)
        return 1

    try:
        import PIL  # noqa: F401
    except ImportError:
        print("Pillow is required. Install it: py -m pip install pillow", file=sys.stderr)
        return 1

    user32 = ctypes.WinDLL("user32", use_last_error=True)
    register = user32.RegisterHotKey
    register.argtypes = (wintypes.HWND, ctypes.c_int, wintypes.UINT, wintypes.UINT)
    register.restype = wintypes.BOOL
    unregister = user32.UnregisterHotKey
    unregister.argtypes = (wintypes.HWND, ctypes.c_int)
    unregister.restype = wintypes.BOOL
    get_message = user32.GetMessageW
    get_message.argtypes = (ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT)
    get_message.restype = ctypes.c_int

    modifiers = MOD_CONTROL | MOD_ALT | MOD_NOREPEAT
    registered = []
    try:
        for identifier, key in [(HOTKEY_CAPTURE, VK_S), (HOTKEY_QUIT, VK_Q)]:
            if not register(None, identifier, modifiers, key):
                raise ctypes.WinError(ctypes.get_last_error())
            registered.append(identifier)

        print("Ready. Ctrl+Alt+S: screenshot | Ctrl+Alt+Q: quit", flush=True)
        print("Screenshots save to your Pictures/Screenshots folder.", flush=True)
        message = wintypes.MSG()
        while True:
            result = get_message(ctypes.byref(message), None, 0, 0)
            if result == -1:
                raise ctypes.WinError(ctypes.get_last_error())
            if result == 0:
                break
            if message.message == WM_HOTKEY:
                if message.wParam == HOTKEY_CAPTURE:
                    try:
                        capture_screenshot()
                    except Exception as exc:
                        print(f"Screenshot failed: {exc}", file=sys.stderr, flush=True)
                elif message.wParam == HOTKEY_QUIT:
                    print("Exiting.")
                    break
    finally:
        for identifier in registered:
            unregister(None, identifier)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nStopped.")
        sys.exit(0)
    except OSError as exc:
        print(f"Windows API error: {exc}", file=sys.stderr)
        sys.exit(1)
