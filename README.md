# Japan 2027 — Family Trip Planning

A small static site (plain HTML/CSS, no build step) planning a family trip to Japan for six adults in April 2027.

| Page | What it is |
| --- | --- |
| `index.html` | Overview: the three itineraries, what's decided and what's open |
| `itineraries/alps-islands-11.html` | Alps, Kyoto & Islands: Tokyo, Takayama, Kyoto (+ Miyazu), Miyajima, Osaka |
| `itineraries/tokyo-sendai-10.html` | Tokyo, Sendai & Yamagata: Matsushima, Yamadera, Ginzan Onsen |
| `itineraries/alps-villages-10.html` | Alps & Kiso Valley: Matsumoto, Kamikōchi, Magome, Tsumago |
| `village-options.html` | Four quieter village regions compared |
| `planning.html` | Booking checklist, transport, money, budget, packing |
| `credits.html` | Photo credits (generated) |

## Publishing with GitHub Pages

1. Changes go live from the `main` branch.
2. In the repo, go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, then pick `main` and `/ (root)`. No GitHub Actions workflow is needed.
4. After a minute the site is live at `https://mmcguire24.github.io/trip-planning/`.

Note: on a free GitHub plan, Pages only works for **public** repositories.

## Editing

Each page is a plain HTML file. To change a day, edit its `<div class="day">` block. Styles are in `css/style.css`. To preview locally, open `index.html` in a browser or run `python3 -m http.server`.

## Maps and photos

- Route maps are drawn by `js/route-map.js` from the definitions in `js/maps-data.js`. A page shows one with `<div data-map="name">`.
- Photos are freely licensed images from Wikimedia Commons, resized into `img/`, with their credits in `data/photos.json`. A page shows them with `<div class="photos" data-photos="key1,key2"></div>`. After changing either, run `python3 tools/photos.py` to fill the photo strips and rebuild `credits.html`.
