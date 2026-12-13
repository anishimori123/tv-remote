# TV Remote · Movie Night (version 0.9.0)

Control your smart TV from your Windows laptop over home Wi‑Fi, and pick films from your movies list.
Works today with **LG TVs (webOS)**. Free. Nothing goes on the internet: the remote opens only on your laptop.

👉 **New here? Read the step-by-step guide: [How to use](docs/HOW-TO-USE.md)**

![Screenshot](docs/screenshot.png)

## Folders (what lives where)

| Folder / file | What it is |
|---|---|
| `start.bat` | Double-click to start the remote (laptop only) |
| `start-with-phone.bat` | Same, but your Android phone can use the remote too (home Wi‑Fi only) |
| `app/main.py` | The small web server that runs the remote |
| `app/tvs/lg.py` | Everything the LG TV can do. **New functions go here** |
| `app/web/remote.html` | The remote page you see (laptop and phone). **New buttons go here** |
| `app/web/pin.html` | The page where a new phone types the PIN |
| `app/movies.py` | Reads your movies list website |
| `app/where.py` | Asks JustWatch where a film is streaming (to open it on Netflix, Disney+...) |
| `app/discover.py` | Finds your LG TV on the Wi‑Fi by itself |
| `app/settings.py` | Settings (version, port, movies list address) |
| `data/` | Your private files: TV address, pairing key, saved movies list. Never uploaded |
| `docs/` | The how-to-use guide and screenshots |
| `CHANGELOG.md` | What changed in each version |

## Quick start (full steps in [How to use](docs/HOW-TO-USE.md))

1. Install **Python 3.13** from the Microsoft Store (free). Success: `python --version` in Command Prompt shows `Python 3.13...`.
2. Turn on the TV (same Wi‑Fi as the laptop).
3. Double-click `start.bat`. The first time it sets up for about 1 minute. Keep the black window open.
4. In the remote page: click **🔍 Find my TV automatically**, then click **Vol +**.
5. Press **Accept** on the TV with the TV remote. Success: the volume goes up.

## Movie night buttons

- **🎲 Pick tonight's film**: random film, its name shows on the TV.
- **▶ Trailer on TV**: opens YouTube on the TV with a trailer search.
- **▶ Watch on TV**: opens the film in Netflix, Disney+ or another app on your TV that has it. If none has it, it tells you where to rent it.
- **🧒 Kids**: show only films for age 10 and under.
- **⌨ Type title on TV**: open a search box on the TV first, then press this. The title is typed for you.

## Adding a new function

1. In `app/tvs/lg.py`, add an `elif cmd == "your_name":` above the line `# --- add new functions above this line ---`.
2. In `app/web/remote.html`, add a button: `<button onclick="cmd('your_name')">My button</button>`.
3. Add a line to `CHANGELOG.md` and raise the version in `app/settings.py`.

A new TV brand = a new file in `app/tvs/` (for example `samsung.py`) with the same `run_command`.

## Use it from your phone

Double-click `start-with-phone.bat`, then follow **Part D** in [How to use](docs/HOW-TO-USE.md). Your phone needs the same home Wi‑Fi, and the laptop must be on.

## Security

- The remote page opens only on this laptop, and a secret code stops other websites from pressing buttons.
- The TV only obeys devices you accepted on the TV screen.
- A phone must type a 6-number PIN from the laptop once. Each PIN works once. 5 wrong tries make a new PIN.
- Phone mode is off unless you start with `start-with-phone.bat`.
- To remove all access (laptop and phones), delete the files in `data/`.
