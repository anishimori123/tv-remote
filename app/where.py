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
    """Answer: (netflix_id or None, list of 'Service (kind)' strings)."""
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
        return None, []
    offers = edges[0]["node"].get("offers") or []
    netflix_id, places = None, []
    for o in offers:
        pkg = o.get("package") or {}
        url = o.get("standardWebURL") or ""
        m = re.search(r"netflix\.com/(?:[a-z-]+/)?title/(\d+)", url)
        if m and not netflix_id:
            netflix_id = m.group(1)
        label = f"{pkg.get('clearName', '?')} ({KINDS.get(o.get('monetizationType'), 'other')})"
        if label not in places:
            places.append(label)
    return netflix_id, places
