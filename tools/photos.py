#!/usr/bin/env python3
"""Fill photo strips and the credits page from data/photos.json.

Every <div class="photos" data-photos="key1,key2"></div> in the site's HTML gets
captioned <figure>s for those keys (images live in img/<key>.jpg). credits.html is
rebuilt with the author and license of every photo in use. Re-run after editing
data/photos.json or changing data-photos lists:

    python3 tools/photos.py
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIB = json.loads((ROOT / 'data' / 'photos.json').read_text())
STRIP = re.compile(r'(<div class="photos" data-photos="([^"]*)">)(.*?)(</div>)', re.S)
esc = html.escape


def short(name, n=40):
    return name if len(name) <= n else name[: n - 1].rstrip() + '…'


def figure(key, prefix):
    p = LIB[key]
    return (
        f'\n      <figure><img src="{prefix}img/{key}.jpg" alt="{esc(p["title"])}" loading="lazy" width="{p["w"]}" height="{p["h"]}">'
        f'<figcaption>{esc(p["title"])}<a class="credit" href="{esc(p["page"])}" target="_blank" rel="noopener">'
        f'Photo: {esc(short(p["artist"] or "Unknown"))} · {esc(p["license"])}</a></figcaption></figure>'
    )


used, missing = {}, set()
pages = [p for p in ROOT.rglob('*.html') if 'node_modules' not in p.parts and p.name != 'credits.html']
for page in pages:
    depth = len(page.relative_to(ROOT).parts) - 1
    prefix = '../' * depth
    text = page.read_text()

    def fill(m):
        keys = [k.strip() for k in m.group(2).split(',') if k.strip()]
        figs = ''
        for k in keys:
            if k in LIB:
                figs += figure(k, prefix)
                used.setdefault(k, set()).add(str(page.relative_to(ROOT)))
            else:
                missing.add(k)
        return m.group(1) + figs + ('\n    ' if figs else '') + m.group(4)

    new = STRIP.sub(fill, text)
    if new != text:
        page.write_text(new)

rows = '\n'.join(
    f'        <tr><td><img src="img/{k}.jpg" alt="" loading="lazy" style="width:96px;border-radius:6px"></td>'
    f'<td>{esc(LIB[k]["title"])}</td><td><a href="{esc(LIB[k]["page"])}" target="_blank" rel="noopener">{esc(LIB[k]["file"])}</a></td>'
    f'<td>{esc(LIB[k]["artist"] or "Unknown")}</td>'
    f'<td>' + (f'<a href="{esc(LIB[k]["license_url"])}" target="_blank" rel="noopener">{esc(LIB[k]["license"])}</a>' if LIB[k]['license_url'] else esc(LIB[k]['license'])) + '</td></tr>'
    for k in sorted(used, key=lambda k: LIB[k]['title'].lower())
)
credits = (ROOT / 'tools' / 'credits.template.html').read_text().replace('<!--ROWS-->', rows)
(ROOT / 'credits.html').write_text(credits)

print(f'{len(used)} photos placed on {len(pages)} pages; credits.html rebuilt.')
if missing:
    print('No photo in data/photos.json for:', ', '.join(sorted(missing)), file=sys.stderr)
