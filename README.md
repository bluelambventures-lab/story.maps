# Story Maps · Blue Lamb Ventures

<img src="assets/blv-lamb-256.png" alt="Blue Lamb Ventures lamb logo" width="120">

Scrolling story maps on multipolarity, global capital markets, trade and housing.

**Live site:** https://bluelambventures-lab.github.io/story.maps/

## Maps

| Map | Folder | Description |
|---|---|---|
| Mapping a Multipolar World | `multipolar-world/` | Sovereign wealth funds, sovereign green bonds, maritime chokepoints and shipping lanes |
| California Housing Atlas | `california-housing-atlas/` | Companion to the California Housing Ecosystem Report 2026: five prosperity zones, data center, port and minerals sites, and county Tech / Capital / Community layers |

## How this repository is organized

```
story.maps/
├── index.html              ← home page listing all maps
├── assets/                 ← Blue Lamb Ventures logos and color palette
├── multipolar-world/
│   └── index.html          ← the story map (one self-contained file)
├── california-housing-atlas/
│   ├── index.html          ← the story map
│   └── atlas-data.js       ← built data (counties, sites, boundaries); do not edit by hand
├── tools/
│   └── california-housing-atlas/build_data.py   ← ETL that rebuilds atlas-data.js
└── data/
    ├── multipolar-world/   ← source map layers (KML/KMZ, open in Google My Maps or Google Earth)
    └── california-housing-atlas/
        ├── sites.csv       ← hand-compiled sites with sources (edit this to add a site)
        ├── counties.csv    ← built county table, for review in a spreadsheet
        └── raw/            ← download cache, gitignored
```

## California Housing Atlas

**Live:** https://bluelambventures-lab.github.io/story.maps/california-housing-atlas/

A scrolling companion to the report's chapters 5 and 6. It flies through the five prosperity zones (San Pedro Bay, Vallejo and Mare Island, West Oakland and the South Bay, Lithium Valley, the desert minerals towns) and lets the reader switch county shading between four themes:

| Theme | Measure | Source |
|---|---|---|
| Tech | Private businesses in NAICS 518 (computing infrastructure, data processing, web hosting) | BLS QCEW 2024 annual averages |
| Capital | Mid-tier home value change since Dec. 2019; port capital programs sized as circles | Zillow ZHVI; report sources |
| Community | Renters paying 30%+ of income on rent; foreign-born share in the tooltip | ACS 2019–2023 5-year (B25070, B05002) |
| Overlap | One point per theme where the county ranks high (25+ NAICS 518 businesses; top third for the other two). Illustrative only | Derived |

**Rebuild the data**

```bash
python3 tools/california-housing-atlas/build_data.py   # Python 3.9+, stdlib only; needs Node (npx) for TopoJSON
```

The county panel (home values, rent burden, income) is read from the [rural-housing-migration-patterns](https://github.com/bluelambventures-lab/rural-housing-migration-patterns) repo's processed data, so both maps use the same numbers.

**Privacy shield.** Public data only, at county level. No client, deal-flow, LP/GP or field-work data is used. BLS suppressed cells stay "Not published" and are never imputed. Site markers are approximate and come from the report's cited public sources. `.env` files, raw downloads and any `data/client/` or `data/private/` folder are gitignored.

**Layers still to add:** CDFI headquarters and Investment Area tracts (CDFI Fund), nonprofit developers near each port, and the full 115-site data center register.

## Adding a new story map

1. Create a new folder, e.g. `ports-of-the-pacific/`, and put its `index.html` inside.
2. Put its data files in `data/ports-of-the-pacific/`.
3. Add a card for it on the home page (`index.html`) and a row to the table above.

## Branding

Every page uses the Blue Lamb Ventures palette and logos from `assets/`.

| Color | Hex | Used for |
|---|---|---|
| Navy | `#184678` | Text, header and footer, sovereign wealth funds |
| Teal | `#31A1C2` | Chokepoints, the highlighted route, the geofence |
| Periwinkle | `#709EDA` | Sea and coastlines (as light tints) |
| Olive | `#6D8C2E` | Sovereign green bonds |
| Cream | `#FFF6E9` | Land and page background |

Logos: `blv-lamb.png` (lamb and wordmark, 512 px), `blv-lamb-256.png` and `blv-lamb-64.png` (favicon and header chip). New maps should link `../assets/` and include the footer badge: *Powered by Blue Lamb Ventures | Technology • Capital • Community*.

## Notes

Figures are approximate and drawn from my own research. Shipping routes are simplified.
Base map: Natural Earth via [world-atlas](https://github.com/topojson/world-atlas) (public domain).
