#!/usr/bin/env python3
"""
Blue Lamb Ventures · California Housing Atlas · data build
Technology • Capital • Community

Builds california-housing-atlas/atlas-data.js, the one data file the story map
loads. Every number comes from public federal data or from the public sources
cited in the California Housing Ecosystem Report 2026. No client data is read.

    python3 tools/california-housing-atlas/build_data.py

Needs Python 3.9+ (standard library only) and Node.js (npx) for the TopoJSON
step. Raw downloads are cached in data/california-housing-atlas/raw/, which is
gitignored.

Sources
  Technology  BLS QCEW 2024 annual averages, NAICS 518 (computing infrastructure,
              data processing, web hosting), private ownership, by county
  Capital     Zillow ZHVI mid-tier home value change, Dec 2019 to latest, and
              price-to-income, from the rural-housing-migration-patterns panel
  Community   ACS 2019-2023 5-year: renters paying 30%+ of income on rent
              (B25070, via the same panel) and foreign-born share (B05002)
  Places      data/california-housing-atlas/sites.csv, compiled by hand from the
              report's cited public sources; marker locations are approximate
"""
import csv
import io
import json
import os
import subprocess
import sys
import tempfile
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA = os.path.join(ROOT, "data", "california-housing-atlas")
RAW = os.path.join(DATA, "raw")
OUT = os.path.join(ROOT, "california-housing-atlas", "atlas-data.js")

PANEL_REPO = "https://raw.githubusercontent.com/bluelambventures-lab/rural-housing-migration-patterns/main/data/processed/"
TECH_CLUSTER = 25  # NAICS 518 establishments that count as a cluster

URLS = {
    "qcew_518": "https://data.bls.gov/cew/data/api/2024/a/industry/518.csv",
    "acs_b05002": "https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/5YRData/acsdt5y2023-b05002.dat",
    "panel_csv": PANEL_REPO + "ca_county_panel.csv",
    "panel_geojson": PANEL_REPO + "ca_county_panel.geojson",
}


def fetch(key):
    """Download a source once and cache it under data/.../raw/."""
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, key + os.path.splitext(URLS[key])[1])
    if not os.path.exists(path):
        print("downloading", URLS[key])
        req = urllib.request.Request(URLS[key], headers={"User-Agent": "blv-housing-atlas/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def num(v, nd=1):
    try:
        return round(float(v), nd)
    except (TypeError, ValueError):
        return None


def load_panel():
    rows = {}
    with open(fetch("panel_csv"), newline="") as f:
        for r in csv.DictReader(f):
            rows[r["fips"].zfill(5)] = {
                "name": r["county"],
                "type": r["typology"],
                "pop": int(float(r["pop_2024"])),
                "zhvi_chg": num(r["zhvi_chg_pct"]),
                "zhvi": num(r["zhvi_latest"], 0),
                "pti": num(r["price_to_income"]),
                "income": num(r["median_hh_income"], 0),
                "rent": num(r["median_gross_rent"], 0),
                "burden": num(r["rent_burden_30plus_pct"]),
                "tech_share": num(r["tech_share_2024"]),
            }
    return rows


def add_qcew(rows):
    """NAICS 518 establishments and jobs. BLS suppresses small cells (code N);
    those jobs stay missing and are never imputed."""
    with open(fetch("qcew_518"), newline="") as f:
        for r in csv.DictReader(f):
            fips = r["area_fips"]
            if fips in rows and r["own_code"] == "5":
                rows[fips]["dc_estabs"] = int(r["annual_avg_estabs"])
                rows[fips]["dc_jobs"] = None if r["disclosure_code"] == "N" else int(r["annual_avg_emplvl"])


def add_foreign_born(rows):
    with open(fetch("acs_b05002"), newline="") as f:
        for r in csv.DictReader(f, delimiter="|"):
            geo = r["GEO_ID"]
            if geo.startswith("0500000US06"):
                fips = geo[-5:]
                total, fb = float(r["B05002_E001"]), float(r["B05002_E013"])
                if fips in rows and total:
                    rows[fips]["foreign_born"] = round(100 * fb / total, 1)


def tercile(rows, key):
    vals = sorted(v[key] for v in rows.values() if v.get(key) is not None)
    lo, hi = vals[len(vals) // 3], vals[2 * len(vals) // 3]
    return lambda x: None if x is None else (0 if x < lo else 1 if x < hi else 2)


def add_overlap(rows):
    """Illustrative overlap score: one point per theme where the county sits in
    is high: Technology when the county has 25 or more NAICS 518 establishments
    (most counties have fewer than 15, so a top-third cut would land on ties);
    Capital and Community when the county is in the state's top third for home
    value growth and renter cost burden. 0 to 3."""
    for r in rows.values():
        r["dc_per100k"] = round(r.get("dc_estabs", 0) / r["pop"] * 1e5, 1)
    for r in rows.values():
        r.setdefault("dc_estabs", 0)
    t = lambda x: 2 if x >= TECH_CLUSTER else 0
    c = tercile(rows, "zhvi_chg")
    m = tercile(rows, "burden")
    for r in rows.values():
        r["overlap"] = sum(int(f(r[k]) == 2) for f, k in ((t, "dc_estabs"), (c, "zhvi_chg"), (m, "burden")))


def load_sites():
    with open(os.path.join(DATA, "sites.csv"), newline="") as f:
        out = []
        for r in csv.DictReader(f):
            r["lon"], r["lat"] = float(r["lon"]), float(r["lat"])
            r["usd_m"] = num(r["usd_m"], 0)
            out.append(r)
        return out


def build_topology():
    """Simplify county shapes to a small TopoJSON with shared borders."""
    with open(fetch("panel_geojson")) as f:
        gj = json.load(f)
    for ft in gj["features"]:
        ft["properties"] = {"fips": ft["properties"]["fips"].zfill(5)}
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "c.geojson")
        with open(src, "w") as f:
            json.dump(gj, f)
        cmd = ("npx --yes -p topojson-server -p topojson-simplify -p topojson-client sh -c "
               f"\"geo2topo -q 1e5 counties={src} | toposimplify -P 0.25 -f\"")
        return json.loads(subprocess.check_output(cmd, shell=True))


def main():
    rows = load_panel()
    add_qcew(rows)
    add_foreign_born(rows)
    add_overlap(rows)
    payload = {
        "counties": rows,
        "sites": load_sites(),
        "topo": build_topology(),
        "note": "Public data only. County aggregates; suppressed cells left missing.",
    }
    with open(OUT, "w") as f:
        f.write("// Built by tools/california-housing-atlas/build_data.py. Do not edit by hand.\n")
        f.write("window.ATLAS=" + json.dumps(payload, separators=(",", ":")) + ";\n")
    with open(os.path.join(DATA, "counties.csv"), "w", newline="") as f:
        keys = ["fips"] + list(next(iter(rows.values())).keys())
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for fips, r in sorted(rows.items()):
            w.writerow({"fips": fips, **r})
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    sys.exit(main())
