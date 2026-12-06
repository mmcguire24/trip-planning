#!/usr/bin/env python3
"""Build the restyle preview in preview/ from the live pages.

The live HTML is copied as is, with paths pointed back at the shared img/ and js/
folders, the preview stylesheet and fonts linked, and a few markup tweaks the
restyle needs (no emoji in the logo, the lead plan marked with a dot instead of a star).
Re-run after changing live pages:  python3 preview/build.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'preview'
PAGES = ['index.html', 'planning.html', 'village-options.html', 'stays.html', 'credits.html',
         'itineraries/alps-kyoto-11.html', 'itineraries/tokyo-sendai-10.html', 'itineraries/alps-villages-10.html']
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Newsreader:opsz,wght@6..72,400;6..72,500&display=swap">\n'
         '  <meta name="robots" content="noindex">')

for page in PAGES:
    t = (ROOT / page).read_text()
    deep = page.count('/')
    up = '../' * (deep + 1)          # from preview/<page> back to the site root
    t = re.sub(r'(src|href)="(?:\.\./)*(img|js)/', lambda m: f'{m.group(1)}="{up}{m.group(2)}/', t)
    t = t.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
                  '<meta name="viewport" content="width=device-width, initial-scale=1">\n  ' + FONTS, 1)
    live = up + page
    t = t.replace('<body>', f'<body>\n<div class="preview-bar"><div class="wrap"><span>Design preview. The live site is unchanged</span>'
                            f'<a href="{live}">Live version of this page</a></div></div>', 1)
    t = t.replace(' 🌸</a>', '</a>')
    t = re.sub(r'<a href="([^"]*alps-kyoto-11\.html)"( aria-current="page")?>★ Alps &amp; Kyoto</a>',
               lambda m: f'<a class="lead" href="{m.group(1)}"{m.group(2) or ""}>Alps &amp; Kyoto</a>', t)
    t = t.replace('<h3>★ Alps, Kyoto &amp; the Japan Sea</h3>',
                  '<div class="lead-tag">Lead plan</div>\n      <h3>Alps, Kyoto &amp; the Japan Sea</h3>')
    t = t.replace('★ ', '')
    dest = OUT / page
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(t)
print('preview built:', len(PAGES), 'pages')
