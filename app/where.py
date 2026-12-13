"""Finds where a film is streaming in the US, using JustWatch (a free site).

Used by "Netflix on TV" to get Netflix's own number for the film, so the TV
can jump straight to the film. JustWatch is not an official partner, so this
can stop working if they change their site.
"""
import json
import re
import urllib.request

API = "https://apis.justwatch.com/graphql"
QUERY = """
query GetSearchTitles($searchTitlesFilter: TitleFilter!, $country: Country!, $language: Language!, $first: Int!, $filter: OfferFilter!) {
  popularTitles(country: $country, filter: $searchTitlesFilter, first: $first, sortBy: POPULAR, sortRandomSeed: 0) {
    edges { node {
      content(country: $country, language: $language) { title originalReleaseYear }
      offers(country: $country, platform: WEB, filter: $filter) {
        monetizationType standardWebURL package { clearName technicalName }
      }
    } }
  }
}
"""
KINDS = {"FLATRATE": "with subscription", "FREE": "free", "ADS": "free with ads", "RENT": "rent", "BUY": "buy"}


def lookup(title, year=None):
    """Every place the film can be watched in the US, best first.

    Each place is a dict: service, kind, url, included (True for subscription or free).
    """
    film_filter = {"searchQuery": title, "objectTypes": ["MOVIE"], "includeTitlesWithoutUrl": True}
    if year and str(year).isdigit():
        film_filter["releaseYear"] = {"min": int(year), "max": int(year)}
    body = {
        "operationName": "GetSearchTitles",
        "query": QUERY,
        "variables": {"first": 3, "searchTitlesFilter": film_filter, "country": "US",
                      "language": "en", "filter": {"bestOnly": False}},
    }
    req = urllib.request.Request(API, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": "tv-remote"})
    with urllib.request.urlopen(req, timeout=10) as r:
        data = json.loads(r.read().decode())
    edges = (data.get("data") or {}).get("popularTitles", {}).get("edges", [])
    if not edges:
        return []
    out = []
    for o in edges[0]["node"].get("offers") or []:
        kind = KINDS.get(o.get("monetizationType"), "other")
        offer = {"service": (o.get("package") or {}).get("clearName", "?"), "kind": kind,
                 "url": o.get("standardWebURL") or "", "included": kind == "with subscription" or kind.startswith("free")}
        offer["label"] = f"{offer['service']} ({kind})"
        if all(x["label"] != offer["label"] for x in out):
            out.append(offer)
    return sorted(out, key=lambda x: 0 if x["included"] else 1)


def netflix_id(url):
    m = re.search(r"netflix\.com/(?:[a-z-]+/)?title/(\d+)", url)
    return m.group(1) if m else None
