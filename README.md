# AFK Auto Clicker for Steal an Egg

A simple Python auto clicker that keeps you active while AFK in *Steal an Egg*. It clicks once every other minute, so it stays light and not too excessive. It works on Windows and macOS.

## Features

- Left click once every 120 seconds
- Start/stop with a hotkey
- Installs dependencies (`pynput`) in a temporary environment on launch and deletes it on exit
- Works on Windows and macOS

## Requirements

- Python 3.9 or newer
- Internet connection on launch (to install `pynput`)

## Usage

1. Download or clone this repository.
2. Open a terminal and navigate to the project folder.
3. Run:

```bash
python launcher.py
```
On macOS, use `python3 launcher.py` if `python` isn't found.

4. Switch to the game, hover your mouse over the spot you want clicked, and press the start key.

## Controls

| Key | Action |
|-----|--------|
| `1` | Start / pause clicking |
| `0` | Quit the app |

Change `TOGGLE_KEY` and `EXIT_KEY` at the top of `autoclicker.py` to use different keys. The click interval is set by `DELAY`, in seconds (`60` for one click per minute).

## macOS permissions

macOS blocks input control by default. Add the app you launch from (Terminal, iTerm or VS Code) in **System Settings → Privacy & Security** under both:

- Accessibility (Device Control and Data Access for later versions)
- Input Monitoring

Then fully quit and reopen that app, and run the launcher again.

## Windows notes

- Tick "Add Python to PATH" when installing Python.
- If the game runs as administrator, run your terminal as administrator too.

## Troubleshooting

- **"This process is not trusted" (macOS):** the permissions above aren't set for the app running Python.
- **No clicks happen:** make sure the game window is focused and the clicker is toggled on.
- **Leftover `autoclicker_env_*` folders in your temp directory:** these come from closing the terminal abruptly. The launcher removes them on the next run.

## Disclaimer

Use at your own risk. Some games and platforms prohibit automation in their terms of service, and accounts can be penalized or banned. Check the rules of the game before using this tool.