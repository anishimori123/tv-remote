"""TV Remote (Movie Night edition): the small web server that runs on your laptop.

It opens http://127.0.0.1:8765 in your browser. Only your laptop can open it.
Nothing is put on the internet.
"""
import asyncio
import secrets
import sys
import webbrowser

from aiohttp import web

import config
import movies
from settings import PORT, ROOT, VERSION
from tvs import lg as tv          # the TV brand in use

TOKEN = secrets.token_urlsafe(16)  # stops other websites from pressing buttons
WEB = ROOT / "app" / "web"
lock = asyncio.Lock()


def check_request(request):
    # Only this laptop, and only this page (with its secret token), may send commands.
    if request.headers.get("X-Token") != TOKEN:
        raise web.HTTPForbidden(text="Wrong token")
    if request.host not in (f"127.0.0.1:{PORT}", f"localhost:{PORT}"):
        raise web.HTTPForbidden(text="Wrong host")


async def page(request):
    html = (WEB / "remote.html").read_text(encoding="utf-8")
    html = html.replace("__TOKEN__", TOKEN).replace("__VERSION__", VERSION)
    return web.Response(text=html, content_type="text/html")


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


async def api_movies(request):
    check_request(request)
    films, source = await asyncio.to_thread(movies.load_movies)
    return web.json_response({"movies": films, "source": source})


async def api_cmd(request):
    check_request(request)
    data = await request.json()
    async with lock:
        try:
            await tv.run_command(data.get("cmd"), data.get("arg"))
            return web.json_response({"ok": True})
        except Exception as err:  # show a simple message on the page
            await tv.forget()
            return web.json_response({"ok": False, "error": str(err) or type(err).__name__})


def main():
    app = web.Application()
    app.add_routes([
        web.get("/", page),
        web.get("/api/status", api_status),
        web.post("/api/ip", api_set_ip),
        web.get("/api/movies", api_movies),
        web.post("/api/cmd", api_cmd),
    ])
    url = f"http://127.0.0.1:{PORT}/"
    print(f"TV Remote {VERSION} is running. Open {url}")
    print("Keep this window open. Close it to stop the remote.")
    if "--no-browser" not in sys.argv:
        webbrowser.open(url)
    web.run_app(app, host="127.0.0.1", port=PORT, print=None)


if __name__ == "__main__":
    main()
