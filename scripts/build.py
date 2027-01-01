#!/usr/bin/env python3
"""Snow in the Alps by winter, from station records. Usage: python3 scripts/build.py   (standard library only)

Winter N runs from November N-1 to May N. A station's winter counts only if all seven months have a value.
Uses the source's gap-filled series, which fills short gaps from neighbouring stations.
"""
import csv, io, pathlib, zipfile
from collections import defaultdict
R = pathlib.Path(__file__).resolve().parent.parent
COUNTRY = {"AT": "Austria", "CH": "Switzerland", "DE": "Germany", "SI": "Slovenia", "IT": "Italy"}
meta = {r["Name"]: r for r in csv.DictReader(open(R / "archive/meta_all.csv"))}
m = defaultdict(dict)
for z in sorted((R / "archive").glob("data_monthly_*.zip")):
    with zipfile.ZipFile(z) as f, f.open(z.stem + ".csv") as h:
        for r in csv.DictReader(io.TextIOWrapper(h)):
            mo = int(r["month"])
            if mo in (6, 7, 8, 9, 10) or r["HSmean_gapfill"] in ("", "NA") or r["SCD1_gapfill"] in ("", "NA"): continue
            m[r["Name"], int(r["year"]) + (mo > 10)][mo] = (float(r["HSmean_gapfill"]), float(r["SCD1_gapfill"]), float(r["frac_gapfilled"] or 0))
DAYS = {11: 30, 12: 31, 1: 31, 2: 28.25, 3: 31, 4: 30, 5: 31}
band = lambda e: "below 1,000 m" if e < 1000 else "1,000 to 2,000 m" if e < 2000 else "above 2,000 m"
rows = []
for (n, w), d in m.items():
    if len(d) != 7: continue
    s = meta[n]; e = float(s["Elevation"])
    rows.append((n, s["Provider"], COUNTRY[s["Provider"][:2]], round(e), w, round(sum(d[k][0] * DAYS[k] for k in d) / sum(DAYS.values()), 1), round(sum(v[1] for v in d.values())), round(sum(d[k][2] * DAYS[k] for k in d) / sum(DAYS.values()), 2)))
rows.sort(key=lambda r: (r[0], r[4]))
FIRST, LAST = 1971, 2019
have = defaultdict(set)
for r in rows: have[r[0]].add(r[4])
steady = {n for n, y in have.items() if all(w in y for w in range(FIRST, LAST + 1))}
g = defaultdict(list)
for r in rows:
    if r[0] in steady and FIRST <= r[4] <= LAST: g[band(r[3]), r[4]].append(r)
by = [(b, w, len(v), round(sum(x[5] for x in v) / len(v), 1), round(sum(x[6] for x in v) / len(v), 1)) for (b, w), v in g.items()]
order = ["below 1,000 m", "1,000 to 2,000 m", "above 2,000 m"]
by.sort(key=lambda r: (order.index(r[0]), r[1]))
def out(name, head, data):
    with open(R / f"data/{name}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(data)
out("snow-by-station", ["station", "provider", "country", "elevation_m", "winter", "mean_depth_cm", "snow_days", "share_gap_filled"], rows)
out("snow-by-elevation", ["elevation", "winter", "stations", "mean_depth_cm", "snow_days"], by)
print(len(rows), "station winters,", len(have), "stations,", len(steady), "with every winter", FIRST, "to", LAST)
