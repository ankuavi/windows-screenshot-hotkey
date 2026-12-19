# Windows Screenshot Hotkey

A small Python utility for **Windows 10/11** that captures the desktop when you press a keyboard shortcut. Screenshots are saved as timestamped PNG files in your Pictures folder.

## Features

- **Ctrl + Alt + S**: Capture a screenshot
- **Ctrl + Alt + Q**: Exit the utility
- Save screenshots with unique, timestamped filenames
- Capture all connected monitors
- Run locally with no cloud uploads

## Requirements

- Windows 10 or 11
- Python 3.9+
- Pillow (see `requirements.txt`)

## Installation

1. Download or clone this project.
2. Open PowerShell or Command Prompt in the project folder.
3. Install the dependency:

   ```powershell
   py -m pip install -r requirements.txt
   ```

## Usage

Start the utility:

```powershell
py windows_screenshot_hotkey.py
```

Leave the terminal running and use the shortcuts:

| Shortcut | Action |
| --- | --- |
| Ctrl + Alt + S | Capture all screens |
| Ctrl + Alt + Q | Quit |

Screenshots are saved under:

```text
%USERPROFILE%\Pictures\Screenshots\
```

Example filename: `screenshot_20261219_143025_123456.png`.

> **Note:** If another application has reserved one of the shortcuts, the script will report a Windows API error and stop. Choose a different key combination in the Python script if needed.

## How it works

Windows `RegisterHotKey` triggers the shortcuts, and Pillow's `ImageGrab.grab(all_screens=True)` captures the display(s). Files are stored locally, and the utility does not transmit screenshots.

## Troubleshooting

- **`No module named PIL`**: Run `py -m pip install -r requirements.txt` with the same Python installation you use to launch the script.
- **Hotkey registration failed**: Another program may be using the shortcut. Close the other program or edit the `VK_S`/`VK_Q` or modifier constants.
- **No screenshot appears**: Check `%USERPROFILE%\Pictures\Screenshots\` and the console for any reported error.
- **Need only the primary monitor?** Change `ImageGrab.grab(all_screens=True)` to `ImageGrab.grab()`.

## Privacy

This is a manual, hotkey-triggered screenshot tool. It does not run silently, automatically send images anywhere, or start itself on login. Treat screenshots as sensitive if they contain personal or confidential content.

## References

- [Pillow ImageGrab documentation](https://pillow.readthedocs.io/en/stable/reference/ImageGrab.html)
- [Microsoft RegisterHotKey documentation](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-registerhotkey)

## License

No license has been selected. Add an appropriate `LICENSE` file before offering reuse permissions to other contributors.
