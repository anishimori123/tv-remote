# TV Remote · Movie Night (version 0.3.1)

Control your smart TV from your Windows laptop over home Wi‑Fi, and pick films from your movies list.
Works today with **LG TVs (webOS)**. Free. Nothing goes on the internet: the remote opens only on your laptop.

👉 **New here? Read the step-by-step guide: [How to use](docs/HOW-TO-USE.md)**

![Screenshot](docs/screenshot.png)

## Folders (what lives where)

| Folder / file | What it is |
|---|---|
| `start.bat` | Double-click to start the remote |
| `app/main.py` | The small web server that runs the remote |
| `app/tvs/lg.py` | Everything the LG TV can do. **New functions go here** |
| `app/web/remote.html` | The remote page you see. **New buttons go here** |
| `app/movies.py` | Reads your movies list website |
| `app/settings.py` | Settings (version, port, movies list address) |
| `data/` | Your private files: TV address, pairing key, saved movies list. Never uploaded |
| `docs/` | The how-to-use guide and screenshots |
| `CHANGELOG.md` | What changed in each version |

## Quick start (full steps in [How to use](docs/HOW-TO-USE.md))

1. Install **Python 3.13** from the Microsoft Store (free). Success: `python --version` in Command Prompt shows `Python 3.13...`.
2. Find your TV address: TV **Settings > All Settings > General > Network > Wi‑Fi Connection > Advanced Wi‑Fi Settings > IP Address** (looks like `192.168.1.25`).
3. Double-click `start.bat`. The first time it sets up for about 1 minute. Keep the black window open.
4. In the remote page: type the TV address, click **Save**, click **Vol +**.
5. Press **Accept** on the TV with the TV remote. Success: the volume goes up.

## Movie night buttons

- **🎲 Pick tonight's film**: random film, its name shows on the TV.
- **▶ Trailer on TV**: opens YouTube on the TV with a trailer search.
- **Netflix on TV**: opens Netflix and shows the film name.
- **⌨ Type title on TV**: open a search box on the TV first, then press this. The title is typed for you.

## Adding a new function

1. In `app/tvs/lg.py`, add an `elif cmd == "your_name":` above the line `# --- add new functions above this line ---`.
2. In `app/web/remote.html`, add a button: `<button onclick="cmd('your_name')">My button</button>`.
3. Add a line to `CHANGELOG.md` and raise the version in `app/settings.py`.

A new TV brand = a new file in `app/tvs/` (for example `samsung.py`) with the same `run_command`.

## Security

- The remote page opens only on this laptop, and a secret code stops other websites from pressing buttons.
- The TV only obeys devices you accepted on the TV screen.
- To remove the laptop's access, delete the files in `data/`.
