# Japan 2027 — Family Trip Planning

A small static site (plain HTML/CSS, no build step) planning a family trip to Japan for six adults in April 2027.

| Page | What it is |
| --- | --- |
| `index.html` | Overview: the plan, route map, photo links for highlights, what's decided and what's open |
| `itineraries/alps-islands-11.html` | The day-by-day itinerary: Tokyo, Takayama, Kyoto (+ Miyazu), Miyajima, Osaka, Tokyo |
| `planning.html` | Booking timeline (with a checklist), transport, money, budget, packing |

## Publishing with GitHub Pages

1. Changes go live from the `main` branch.
2. In the repo, go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, then pick `main` and `/ (root)`. No GitHub Actions workflow is needed.
4. After a minute the site is live at `https://mmcguire24.github.io/trip-planning/`.

Note: on a free GitHub plan, Pages only works for **public** repositories.

## Editing

Each page is a plain HTML file. To change a day, edit its `<div class="day">` block. Styles are in `css/style.css`. To preview locally, open `index.html` in a browser or run `python3 -m http.server`.
