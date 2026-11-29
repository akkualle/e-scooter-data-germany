# E-Scooter Data Germany

Spec data for 70 e-scooter models currently listed on akku-alle.de for the German market, exported from [akku-alle.de](https://akku-alle.de) on 29 November 2026.

The files hold one row per model. You get the specs from the model pages of the site, in a form you can load into a spreadsheet, a notebook or your own app. One difference: the range column holds the manufacturer's figure, while the model pages show our practical estimate.

## Files

| File | Content |
|---|---|
| `data/escooter_models.csv` | 70 rows, one per model |
| `data/escooter_models.json` | the same 70 models plus a `meta` block (source, export date, count, license) |
| `scripts/export.py` | rebuilds both files from the public site API |
| `LICENSE` | MIT License for the code in `scripts/` |
| `DATA_LICENSE` | CC BY 4.0 for the data in `data/` |

## Columns

| Column | Meaning |
|---|---|
| `id` | model slug on akku-alle.de |
| `model`, `brand` | model name and manufacturer |
| `street_legal_de` | `true` if akku-alle.de lists the model as road-legal in Germany (ABE / eKFV) |
| `range_km_manufacturer` | range in km as the manufacturer states it, not a test result |
| `motor_w` | rated motor power in watts |
| `battery_wh` | battery capacity in watt-hours |
| `weight_kg` | weight in kg |
| `max_speed_kmh` | top speed in km/h |
| `akkualle_score` | AkkuAlle rating from 0 to 100 |
| `source_url` | the model page on akku-alle.de |

Empty cells in the CSV and `null` in the JSON mean we have no value. That applies to 22 scores, one motor rating and one weight. A missing score is not a score of 0.

## What is not in here

Prices, shop links and stock status. They change daily and belong to the retailers, so this dataset leaves them out.

Models that akku-alle.de has retired are also left out. The export covers the models the public API returns as current.

## Coverage

- 70 models from 18 brands
- 69 of them listed as road-legal in Germany
- 48 with an AkkuAlle score

## Rebuild the data

Python 3.8 or newer, no extra packages:

```
python scripts/export.py
```

The script reads `https://akku-alle.de/api/scooters` and overwrites the two files in `data/`. The row count will change as models are added or retired.

## License

The code in `scripts/` is licensed under the MIT License, see `LICENSE`.

The data in `data/` is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may copy, change and use it, also commercially, if you credit "AkkuAlle (akku-alle.de)" and link to the source. Full text in `DATA_LICENSE`.

## Corrections

If a value is wrong, open an issue with the model name and a link to the manufacturer page. We check reports and correct the value on akku-alle.de where needed.
