"""TV Remote (Movie Night edition): the small web server that runs on your laptop.

It opens http://127.0.0.1:8765 in your browser. Only your laptop can open it.
Nothing is put on the internet.
"""
import asyncio
import json
import secrets
import socket
import sys
import webbrowser

from aiohttp import web

import config
import discover
import movies
from settings import DATA, PORT, ROOT, VERSION
from tvs import lg as tv          # the TV brand in use

TOKEN = secrets.token_urlsafe(16)  # stops other websites from pressing buttons
WEB = ROOT / "app" / "web"
PHONES_FILE = DATA / "phones.json"  # phones you allowed with the PIN
PHONE_MODE = "--phone" in sys.argv
lock = asyncio.Lock()
pin = {"code": f"{secrets.randbelow(1_000_000):06d}", "wrong": 0}


def laptop_ip():
    """The laptop's address on the home Wi-Fi (for example 192.168.1.20)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.168.0.1", 9))  # sends nothing, only picks the Wi-Fi card
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


def allowed_hosts():
    hosts = {f"127.0.0.1:{PORT}", f"localhost:{PORT}"}
    if PHONE_MODE:
        hosts.add(f"{laptop_ip()}:{PORT}")
    return hosts


def load_phones():
    if PHONES_FILE.exists():
        return set(json.loads(PHONES_FILE.read_text(encoding="utf-8")))
    return set()


def is_allowed(request):
    """The laptop itself is always allowed. A phone must have typed the PIN once."""
    if request.remote in ("127.0.0.1", "::1"):
        return True
    return PHONE_MODE and request.cookies.get("phone_key") in load_phones()


def check_request(request):
    # Only allowed devices, and only this page (with its secret token), may send commands.
    if request.host not in allowed_hosts():
        raise web.HTTPForbidden(text="Wrong host")
    if request.headers.get("X-Token") != TOKEN or not is_allowed(request):
        raise web.HTTPForbidden(text="Not allowed")


async def page(request):
    if request.host not in allowed_hosts():
        raise web.HTTPForbidden(text="Wrong host")
    if not is_allowed(request):
        return web.Response(text=(WEB / "pin.html").read_text(encoding="utf-8"), content_type="text/html")
    html = (WEB / "remote.html").read_text(encoding="utf-8")
    html = html.replace("__TOKEN__", TOKEN).replace("__VERSION__", VERSION)
    return web.Response(text=html, content_type="text/html")


async def api_pin(request):
    """A phone types the PIN shown in the laptop's black window."""
    if request.host not in allowed_hosts() or not PHONE_MODE:
        raise web.HTTPForbidden(text="Phone mode is off")
    data = await request.json()
    if str(data.get("pin", "")).strip() != pin["code"]:
        pin["wrong"] += 1
        if pin["wrong"] >= 5:  # too many wrong tries: make a new PIN
            pin["code"], pin["wrong"] = f"{secrets.randbelow(1_000_000):06d}", 0
            print(f"Too many wrong PINs. New phone PIN: {pin['code']}")
        return web.json_response({"ok": False, "error": "Wrong PIN. Look at the black window on the laptop."})
    key = secrets.token_urlsafe(24)
    phones = load_phones() | {key}
    PHONES_FILE.parent.mkdir(exist_ok=True)
    PHONES_FILE.write_text(json.dumps(sorted(phones)), encoding="utf-8")
    pin["code"], pin["wrong"] = f"{secrets.randbelow(1_000_000):06d}", 0  # each PIN works once
    print(f"A phone was allowed. Next phone PIN: {pin['code']}")
    resp = web.json_response({"ok": True})
    resp.set_cookie("phone_key", key, max_age=10 * 365 * 24 * 3600, httponly=True, samesite="Strict")
    return resp


async def manifest(request):
    return web.json_response({
        "name": "TV Remote", "short_name": "TV Remote", "start_url": "/",
        "display": "standalone", "background_color": "#16181d", "theme_color": "#16181d",
        "icons": [{"src": "/icon.svg", "sizes": "any", "type": "image/svg+xml"}],
    })


async def icon(request):
    return web.FileResponse(WEB / "icon.svg")


async def api_status(request):
    check_request(request)
    cfg = config.load()
    return web.json_response({"ip": cfg.get("ip", ""), "paired": bool(cfg.get("client_key"))})


async def api_set_ip(request):
    check_request(request)
    data = await request.json()
    ip = str(data.get("ip", "")).strip()
    parts = ip.split(".")
    if len(parts) != 4 or not all(p.isdigit() and 0 <= int(p) <= 255 for p in parts):
        return web.json_response({"ok": False, "error": "That does not look like a TV address, for example 192.168.1.25"})
    cfg = config.load()
    if cfg.get("ip") != ip:
        cfg = {"ip": ip}  # new TV: pair again
    config.save(cfg)
    await tv.forget()
    return web.json_response({"ok": True})


async def api_find(request):
    check_request(request)
    tvs = await asyncio.to_thread(discover.find_tvs)
    return web.json_response({"tvs": tvs})


async def api_movies(request):
    check_request(request)
    films, source = await asyncio.to_thread(movies.load_movies)
    return web.json_response({"movies": films, "source": source})


async def api_cmd(request):
    check_request(request)
    data = await request.json()
    async with lock:
        try:
            message = await tv.run_command(data.get("cmd"), data.get("arg"))
            return web.json_response({"ok": True, "message": message})
        except Exception as err:  # show a simple message on the page
            await tv.forget()
            return web.json_response({"ok": False, "error": str(err) or type(err).__name__})


def main():
    app = web.Application()
    app.add_routes([
        web.get("/", page),
        web.get("/manifest.json", manifest),
        web.get("/icon.svg", icon),
        web.post("/api/pin", api_pin),
        web.get("/api/status", api_status),
        web.post("/api/ip", api_set_ip),
        web.get("/api/movies", api_movies),
        web.get("/api/find", api_find),
        web.post("/api/cmd", api_cmd),
    ])
    url = f"http://127.0.0.1:{PORT}/"
    print(f"TV Remote {VERSION} is running. Open {url}")
    if PHONE_MODE:
        print()
        print("PHONE MODE IS ON (home Wi-Fi only)")
        print(f"  1. On your phone, open Chrome and go to:  http://{laptop_ip()}:{PORT}")
        print(f"  2. Type this PIN on the phone:  {pin['code']}")
        print()
    print("Keep this window open. Close it to stop the remote.")
    if "--no-browser" not in sys.argv:
        webbrowser.open(url)
    host = "0.0.0.0" if PHONE_MODE else "127.0.0.1"
    web.run_app(app, host=host, port=PORT, print=None)


if __name__ == "__main__":
    main()
