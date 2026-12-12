"""Settings shared by every part of the app. Change values here."""
from pathlib import Path

VERSION = "0.3.0"
PORT = 8765                      # the remote opens at http://127.0.0.1:8765
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"             # your private files (never uploaded to GitHub)
CONFIG_FILE = DATA / "tv_config.json"      # TV address and pairing key
MOVIES_CACHE = DATA / "movies_cache.json"  # saved copy of your movies list
MOVIES_URL = "https://anishimori123.github.io/News/agents/movies-list.html"
