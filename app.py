from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_BASE = "https://www.gamerpower.com/api/giveaways"

PLATFORMS = [
    ("", "All platforms"),
    ("pc", "PC"),
    ("steam", "Steam"),
    ("epic-games-store", "Epic Games Store"),
    ("gog", "GOG"),
    ("ps4", "PlayStation 4"),
    ("ps5", "PlayStation 5"),
    ("xbox-series-xs", "Xbox Series X/S"),
    ("xbox-one", "Xbox One"),
    ("switch", "Switch"),
    ("android", "Android"),
    ("ios", "iOS"),
    ("drm-free", "DRM-Free"),
    ("itchio", "itch.io"),
]

TYPES = [
    ("", "All types"),
    ("game", "Game"),
    ("loot", "In-game loot"),
    ("beta", "Beta key"),
]

SORTS = [
    ("date", "Newest"),
    ("value", "Highest value"),
    ("popularity", "Most popular"),
]


def fetch_giveaways(platform="", type_="", sort_by="date"):
    params = {}
    if platform:
        params["platform"] = platform
    if type_:
        params["type"] = type_
    if sort_by:
        params["sort-by"] = sort_by

    headers = {"User-Agent": "Mozilla/5.0 (educational project; GamerPower attribution given)"}

    response = requests.get(API_BASE, params=params, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()

    # Normalize fields defensively — API may omit fields on some entries
    giveaways = []
    for item in data:
        giveaways.append({
            "id": item.get("id"),
            "title": item.get("title", "Untitled giveaway"),
            "worth": item.get("worth") or "N/A",
            "image": item.get("image", ""),
            "description": item.get("description", ""),
            "instructions": item.get("instructions", ""),
            "type": item.get("type", "game"),
            "platforms": item.get("platforms", ""),
            "end_date": item.get("end_date", "N/A"),
            "users": item.get("users", 0),
            "open_giveaway_url": item.get("open_giveaway_url", "#"),
            "published_date": item.get("published_date", ""),
        })
    return giveaways


@app.route("/")
def index():
    platform = request.args.get("platform", "")
    type_ = request.args.get("type", "")
    sort_by = request.args.get("sort_by", "date")

    error = None
    giveaways = []

    try:
        giveaways = fetch_giveaways(platform, type_, sort_by)
    except requests.RequestException as e:
        error = f"Could not load giveaways right now: {e}"
    except ValueError:
        error = "Received an unexpected response from GamerPower. Try again shortly."

    return render_template(
        "index.html",
        giveaways=giveaways,
        error=error,
        platforms=PLATFORMS,
        types=TYPES,
        sorts=SORTS,
        selected_platform=platform,
        selected_type=type_,
        selected_sort=sort_by,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
