"""Talks to LG TVs (webOS) over your home Wi-Fi.

To add a new function: add one more `elif cmd == "...":` in run_command below,
then add a button for it in app/web/remote.html.
"""
import asyncio
import urllib.parse

from aiowebostv import WebOsClient

import config
import where
from settings import MOVIES_URL

APPS = {
    "netflix": "netflix",
    "youtube": "youtube.leanback.v4",
    "browser": "com.webos.app.browser",
}

_client = None


async def get_client():
    """Connect to the TV. The first time, the TV shows a pop-up: press Accept."""
    global _client
    if _client and _client.is_connected():
        return _client
    cfg = config.load()
    if not cfg.get("ip"):
        raise RuntimeError("No TV address yet. Type it in the box at the top.")
    client = WebOsClient(cfg["ip"], client_key=cfg.get("client_key"), connect_timeout=30)
    await client.connect()
    if client.client_key and client.client_key != cfg.get("client_key"):
        cfg["client_key"] = client.client_key
        config.save(cfg)
    _client = client
    return client


async def forget():
    """Drop the connection (for example after a new TV address is saved)."""
    global _client
    old, _client = _client, None
    if old:
        try:
            await old.disconnect()
        except Exception:
            pass


async def toast(client, message):
    """Show a small message in the corner of the TV."""
    try:
        await client.request("system.notifications/createToast", {"message": message[:60]})
    except Exception:
        pass  # nice to have, not needed


async def run_command(cmd, arg):
    """Every button on the remote ends up here."""
    client = await get_client()
    # --- basic remote buttons ---
    if cmd == "button":
        await client.button(arg)
    elif cmd == "volume_up":
        await client.volume_up()
    elif cmd == "volume_down":
        await client.volume_down()
    elif cmd == "mute":
        await client.set_mute(not client.tv_state.muted)
    elif cmd == "power_off":
        await client.power_off()
    # --- pointer (touchpad) ---
    elif cmd == "move":
        dx, dy = (int(v) for v in str(arg).split(","))
        await client.move(dx, dy)
    elif cmd == "scroll":
        dx, dy = (int(v) for v in str(arg).split(","))
        await client.scroll(dx, dy)
    elif cmd == "click":
        await client.click()
    # --- apps ---
    elif cmd == "app":
        await client.launch_app(APPS[arg])
    elif cmd == "movies":
        await client.launch_app_with_params(APPS["browser"], {"target": MOVIES_URL})
    # --- movie night ---
    elif cmd == "trailer":
        query = urllib.parse.quote_plus(f"{arg} official trailer")
        await client.launch_app_with_params(APPS["youtube"], {"contentTarget": f"https://www.youtube.com/tv#/search?q={query}"})
        await toast(client, f"🎬 Trailer: {arg}")
    elif cmd == "netflix_film":
        title, _, year = str(arg).partition("|")
        try:
            netflix_id, places = await asyncio.to_thread(where.lookup, title, year)
        except Exception:
            netflix_id, places = None, None
        if netflix_id:
            # Netflix's own number for the film: the TV jumps straight to it
            await client.launch_app_with_content_id(
                APPS["netflix"], f"m=https://www.netflix.com/title/{netflix_id}&source_type=4")
            return f"Opening {title} on Netflix. Choose your profile if Netflix asks."
        await client.launch_app(APPS["netflix"])
        if places is None:
            return f"Opened Netflix. Couldn't check where {title} is, so search for it with 'Type title on TV'."
        where_text = ", ".join(places[:4]) if places else "nowhere we know of"
        await toast(client, f"{title} is not on Netflix now")
        return f"{title} is not on Netflix in the US right now. It's on: {where_text}."
    elif cmd == "type":
        await client.request("com.webos.service.ime/insertText", {"text": str(arg), "replace": 0})
    elif cmd == "toast":
        await toast(client, str(arg))
    # --- add new functions above this line ---
    else:
        raise RuntimeError(f"Unknown command: {cmd}")
    return None
