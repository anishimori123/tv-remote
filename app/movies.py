"""Loads your films from your movies list website."""
import html
import json
import re
import urllib.request

from settings import MOVIES_CACHE, MOVIES_URL


def _text(fragment):
    fragment = re.sub(r"<br\s*/?>", " ", fragment)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def parse_movies(page):
    """Read the films out of the movies list page."""
    movies, category = [], ""
    pattern = re.compile(r'<h2[^>]*>(.*?)</h2>|<tr data-ck="([^"]*)" data-name="([^"]*)"[^>]*>(.*?)</tr>', re.S)
    for m in pattern.finditer(page):
        if m.group(1) is not None:
            category = _text(m.group(1))
            continue
        cells = re.findall(r"<td[^>]*>(.*?)</td>", m.group(4), re.S)
        if len(cells) < 6:
            continue
        movies.append({
            "id": m.group(2),
            "title": html.unescape(m.group(3)),
            "category": category,
            "seen": "checked" in cells[0],
            "year": _text(cells[2]),
            "about": _text(cells[4]),
            "age": _text(cells[5]).replace("[parents' guide]", "").strip(),
        })
        age = re.search(r"age (\d+)\+", movies[-1]["age"])
        movies[-1]["minAge"] = int(age.group(1)) if age else None
    return movies


def load_movies():
    """Get the newest list from your website. If that fails, use the last saved copy."""
    try:
        req = urllib.request.Request(MOVIES_URL, headers={"User-Agent": "tv-remote"})
        with urllib.request.urlopen(req, timeout=15) as r:
            movies = parse_movies(r.read().decode("utf-8"))
        if movies:
            MOVIES_CACHE.parent.mkdir(exist_ok=True)
            MOVIES_CACHE.write_text(json.dumps(movies, indent=1, ensure_ascii=False), encoding="utf-8")
            return movies, "fresh"
    except Exception as err:
        print("Could not download the movies list:", err)
    if MOVIES_CACHE.exists():
        return json.loads(MOVIES_CACHE.read_text(encoding="utf-8")), "saved copy"
    return [], "none"
