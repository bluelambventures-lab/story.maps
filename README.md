<p align="center">
  <a href="https://bluelambventures-lab.github.io/story.maps/multipolar-world/"><img src="assets/preview.png" alt="Mapping a multipolar world: sovereign wealth funds, green bonds and shipping lanes" width="900"></a>
</p>
<h3 align="center"><a href="https://bluelambventures-lab.github.io/story.maps/multipolar-world/">Open the live map →</a></h3>

# Story Maps · Blue Lamb Ventures

<img src="assets/blv-lamb-256.png" alt="Blue Lamb Ventures lamb logo" width="120">

Scrolling story maps on multipolarity, global capital markets and trade.

**Live site:** https://bluelambventures-lab.github.io/story.maps/

## Maps

| Map | Folder | Description |
|---|---|---|
| Mapping a Multipolar World | `multipolar-world/` | Sovereign wealth funds, sovereign green bonds, maritime chokepoints and shipping lanes |

## How this repository is organized

```
story.maps/
├── index.html              ← home page listing all maps
├── assets/                 ← Blue Lamb Ventures logos and color palette
├── multipolar-world/
│   └── index.html          ← the story map (one self-contained file)
└── data/
    └── multipolar-world/   ← source map layers (KML/KMZ, open in Google My Maps or Google Earth)
```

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
