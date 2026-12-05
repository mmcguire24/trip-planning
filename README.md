# Japan 2027 — Family Trip Planning

A small static site (plain HTML/CSS, no build step) with draft itineraries for a family trip to Japan in cherry-blossom season, late March to April 2027.

| Page | What it is |
| --- | --- |
| `index.html` | Overview, side-by-side comparison, cherry-blossom timing, open questions |
| `itineraries/compact-8.html` | 8 days: Tokyo + Kyoto |
| `itineraries/classic-11.html` | 11 days: Tokyo, Hakone, Kyoto, Osaka (recommended) |
| `itineraries/family-fun-12.html` | 12 days: theme parks and kid-focused |
| `itineraries/grand-15.html` | 15 days: adds Kanazawa, Himeji, Hiroshima, Miyajima |
| `planning.html` | Booking timeline (with a checklist), transport, money, budget, packing |

## Publishing with GitHub Pages

1. Merge this branch into `main`.
2. In the repo, go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, then pick `main` and `/ (root)`.
4. After a minute the site is live at `https://mmcguire24.github.io/trip-planning/`.

Note: on a free GitHub plan, Pages only works for **public** repositories.

## Editing

Each page is a plain HTML file. To change a day, edit its `<div class="day">` block. Styles are in `css/style.css`. To preview locally, open `index.html` in a browser or run `python3 -m http.server`.
