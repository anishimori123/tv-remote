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
    changed = False
    if client.client_key and client.client_key != cfg.get("client_key"):
        cfg["client_key"] = client.client_key
        changed = True
    macs = sorted(set(client.mac_addresses.values()))  # the TV's network ID, to wake it up later
    if macs and macs != cfg.get("macs"):
        cfg["macs"] = macs
        changed = True
    if changed:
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


async def find_tv_app(client, name):
    """Finds a TV app by part of its name, for example "Disney" finds Disney+."""
    def clean(t):
        return t.lower().replace("+", "").replace(" plus", "").strip()
    wanted = clean(name)
    for app in (await client.get_apps()) or []:
        title = clean(app.get("title", ""))
        if len(title) >= 3 and (wanted in title or title in wanted):
            return app.get("id")
    return None


async def watch_film(client, title, year):
    """Watch on TV: find where the film is, then open it in the first service on the TV that has it."""
    try:
        offers = await asyncio.to_thread(where.lookup, title, year)
    except Exception:
        return f"Couldn't check where {title} is (internet?). Open the app and use 'Type title on TV'."
    if not offers:
        return f"{title} isn't streaming anywhere we know of in the US right now."
    for offer in [o for o in offers if o["included"]]:
        nid = where.netflix_id(offer["url"])
        if nid:
            await client.launch_app_with_content_id(APPS["netflix"], f"m=https://www.netflix.com/title/{nid}&source_type=4")
            return f"Opening {title} on Netflix. Choose your profile if Netflix asks."
        app_id = await find_tv_app(client, offer["service"])
        if not app_id:
            continue
        # Most TV apps accept the film's web address and open that film
        await client.launch_app_with_params(app_id, {"contentTarget": offer["url"]})
        await toast(client, f"🎬 {title} on {offer['service']}")
        return f"Opening {title} on {offer['service']}. If it only shows the app's home, use 'Type title on TV' in its search."
    return f"{title} isn't included in a service on your TV right now. It's on: " + ", ".join(o["label"] for o in offers[:4]) + "."


async def power_on():
    """Turn the TV on with Wake-on-LAN. Needs "Turn on via Wi-Fi" in the TV settings."""
    cfg = config.load()
    macs = cfg.get("macs") or []
    if not macs:
        raise RuntimeError("The remote doesn't know your TV's ID yet. Turn the TV on with its own remote once, "
                           "press any button here, then try again.")
    await forget()
    waker = WebOsClient(cfg.get("ip") or "0.0.0.0")
    await waker.turn_on(mac_addresses=macs)
    return "Wake-up sent. The TV should turn on in a few seconds."


async def run_command(cmd, arg):
    """Every button on the remote ends up here."""
    if cmd == "power_on":
        return await power_on()  # the TV is off, so don't try to connect first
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
    elif cmd == "app_by_name":
        app_id = await find_tv_app(client, arg)
        if not app_id:
            raise RuntimeError(f"{arg} isn't installed on your TV. Install it from the LG Content Store.")
        await client.launch_app(app_id)
    elif cmd == "movies":
        await client.launch_app_with_params(APPS["browser"], {"target": MOVIES_URL})
    # --- movie night ---
    elif cmd == "trailer":
        query = urllib.parse.quote_plus(f"{arg} official trailer")
        await client.launch_app_with_params(APPS["youtube"], {"contentTarget": f"https://www.youtube.com/tv#/search?q={query}"})
        await toast(client, f"🎬 Trailer: {arg}")
    elif cmd == "watch":
        title, _, year = str(arg).partition("|")
        return await watch_film(client, title, year)
    elif cmd == "type":
        await client.request("com.webos.service.ime/insertText", {"text": str(arg), "replace": 0})
    elif cmd == "toast":
        await toast(client, str(arg))
    # --- add new functions above this line ---
    else:
        raise RuntimeError(f"Unknown command: {cmd}")
    return None
