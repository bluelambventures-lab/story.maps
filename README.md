# Story Maps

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
├── multipolar-world/
│   └── index.html          ← the story map (one self-contained file)
└── data/
    └── multipolar-world/   ← source map layers (KML/KMZ, open in Google My Maps or Google Earth)
```

## Adding a new story map

1. Create a new folder, e.g. `ports-of-the-pacific/`, and put its `index.html` inside.
2. Put its data files in `data/ports-of-the-pacific/`.
3. Add a card for it on the home page (`index.html`) and a row to the table above.

## Notes

Figures are approximate and drawn from my own research. Shipping routes are simplified.
Base map: Natural Earth via [world-atlas](https://github.com/topojson/world-atlas) (public domain).
