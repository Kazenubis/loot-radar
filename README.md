# Loot Radar

A Flask website that pulls live free game giveaways, beta keys, and
in-game loot from the [GamerPower API](https://www.gamerpower.com/api-read)
— no API key required.

## Features

- Live giveaway data on every page load — no stale cache
- Filter by platform (Steam, Epic Games Store, PS5, Xbox, Switch, and more)
- Filter by type (game, in-game loot, beta key)
- Sort by newest, highest value, or most popular
- Graceful error handling — if the API is unreachable, the page still
  loads with a clear message instead of crashing

## Tech Stack

- **Flask** — routing and server-rendered templates
- **requests** — HTTP calls to the GamerPower API
- **Jinja2** — templating for the filter form and results grid

## Setup & Run

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python app.py
```

Then open your browser to:

```
http://127.0.0.1:5000/
```

## Project Structure

```
gamerpower-site/
├── app.py                  # Flask app + GamerPower API calls
├── requirements.txt
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Data Source

All giveaway data is provided by [GamerPower.com](https://www.gamerpower.com),
used here under their free, attribution-based API terms.
