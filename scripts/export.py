"""Export the public AkkuAlle e-scooter model data to JSON and CSV.

Source: the public endpoint https://akku-alle.de/api/scooters (no key needed).
Writes data/escooter_models.json and data/escooter_models.csv next to this folder.
Prices and shop links are left out on purpose.

Usage:  python scripts/export.py
"""
import csv
import datetime
import json
import pathlib
import urllib.request

API = "https://akku-alle.de/api/scooters"
SITE = "https://akku-alle.de/scooter/"
OUT = pathlib.Path(__file__).resolve().parent.parent / "data"

# output column -> API field
FIELDS = [
    ("model", "model"),
    ("brand", "brand"),
    ("street_legal_de", "streetLegalDe"),
    ("range_km_manufacturer", "manufacturerRangeKm"),
    ("motor_w", "motorW"),
    ("battery_wh", "batteryWh"),
    ("weight_kg", "weightKg"),
    ("max_speed_kmh", "maxSpeedKmh"),
    ("akkualle_score", "score"),
]


def clean(value):
    """0, empty string and missing values become null. Booleans stay as they are."""
    if isinstance(value, bool):
        return value
    if value in (None, "", 0):
        return None
    return value


def fetch():
    req = urllib.request.Request(API, headers={"User-Agent": "akkualle-open-data-export"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.load(resp)
    return data if isinstance(data, list) else data.get("scooters", [])


def main():
    rows = []
    for item in fetch():
        if not item.get("visible", True):
            continue
        slug = item.get("scooterId") or item.get("slug")
        row = {"id": slug}
        for out_name, api_name in FIELDS:
            row[out_name] = clean(item.get(api_name))
        row["source_url"] = SITE + slug
        rows.append(row)
    rows.sort(key=lambda r: (r["brand"].lower(), r["model"].lower()))

    OUT.mkdir(parents=True, exist_ok=True)
    meta = {
        "source": API,
        "exported": datetime.date.today().isoformat(),
        "count": len(rows),
        "license": "Data: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/",
        "attribution": "AkkuAlle (akku-alle.de)",
    }
    (OUT / "escooter_models.json").write_text(
        json.dumps({"meta": meta, "models": rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with open(OUT / "escooter_models.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if v is None else str(v).lower() if isinstance(v, bool) else v) for k, v in r.items()})
    print("wrote", len(rows), "models to", OUT)


if __name__ == "__main__":
    main()
