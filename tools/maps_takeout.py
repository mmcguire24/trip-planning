#!/usr/bin/env python3
"""Parse a Google Maps Takeout export into one flat list of places.

    python3 tools/maps_takeout.py PATH_TO_TAKEOUT_DIR_OR_ZIP [--out private/places.json]

Reads: Maps (your places)/Saved Places.json, Reviews.json, and My Maps/*.kmz.
Deliberately does NOT read "My labeled places" (home, work, friends' addresses).
The output holds personal data, so keep it under private/ (gitignored); publish
only filtered, de-identified extracts.
"""
import argparse, collections, json, pathlib, re, sys, tempfile, urllib.parse, zipfile
import xml.etree.ElementTree as ET


def find_root(p):
    p = pathlib.Path(p)
    if p.suffix == '.zip':
        tmp = pathlib.Path(tempfile.mkdtemp(prefix='takeout-'))
        zipfile.ZipFile(p).extractall(tmp)
        p = tmp
    hits = list(p.rglob('Saved Places.json'))
    return hits[0].parent.parent if hits else p / 'Takeout'


def coords_from_url(url):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query).get('q', [''])[0]
    m = re.fullmatch(r'\s*(-?\d+\.\d+),\s*(-?\d+\.\d+)\s*', q)
    if m:
        return float(m[2]), float(m[1])        # lng, lat
    return None


def name_from_url(url):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query).get('q', [''])[0]
    return None if re.fullmatch(r'[-\d.,\s]+', q) else q or None


def geojson(path, source):
    out, issues = [], []
    for f in json.loads(path.read_text(encoding='utf8'))['features']:
        pr = f.get('properties', {})
        loc = pr.get('location', {})
        c = (f.get('geometry') or {}).get('coordinates')
        approx = False
        if not c or c == [0, 0]:
            c = coords_from_url(pr.get('google_maps_url', ''))
            approx = c is not None
        rec = dict(source=source, name=loc.get('name') or name_from_url(pr.get('google_maps_url', '')),
                   address=loc.get('address'), country=loc.get('country_code'),
                   lat=c[1] if c else None, lng=c[0] if c else None,
                   coords_from_url=approx, date=pr.get('date'),
                   rating=pr.get('five_star_rating_published'), review=(pr.get('review_text_published') or None),
                   url=pr.get('google_maps_url'))
        if rec['lat'] is None:
            issues.append(f"{source}: no coordinates ({rec['name']!r})")
        out.append(rec)
    return out, issues


def kmz(path):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
    ns = {'k': root.tag.split('}')[0][1:]}
    out = []
    for folder in root.iter('{%s}Folder' % ns['k']):
        layer = (folder.findtext('k:name', '', ns) or '').strip()
        for pm in folder.findall('k:Placemark', ns):
            pt = pm.find('.//k:Point/k:coordinates', ns)
            if pt is None:
                continue                      # polygons / lines (e.g. neighborhood outlines)
            lng, lat, *_ = map(float, pt.text.strip().split(','))
            out.append(dict(source=f'mymaps:{path.stem}', layer=layer,
                            name=(pm.findtext('k:name', '', ns) or '').strip(),
                            note=(pm.findtext('k:description', '', ns) or '').strip() or None,
                            lat=lat, lng=lng))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('--out')
    a = ap.parse_args()
    root = find_root(a.src)
    places, issues = [], []
    for sub, fn, tag in [('Maps (your places)', 'Saved Places.json', 'saved'),
                         ('Maps (your places)', 'Reviews.json', 'review')]:
        p = root / sub / fn
        if p.exists():
            r, i = geojson(p, tag); places += r; issues += i
        else:
            issues.append(f'missing: {sub}/{fn}')
    for k in sorted((root / 'My Maps').glob('*.kmz')):
        places += kmz(k)

    print(f'{len(places)} records from {root}')
    for s, n in collections.Counter(p['source'] for p in places).items():
        print(f'  {s}: {n}')
    ok = [p for p in places if p['lat'] is not None]
    print(f'with coordinates: {len(ok)}/{len(places)}  (recovered from URL: {sum(p.get("coords_from_url", False) for p in ok)})')
    dates = sorted(p['date'] for p in places if p.get('date'))
    if dates:
        print(f'saved/reviewed dates: {dates[0][:10]} .. {dates[-1][:10]}')
    print('top countries:', collections.Counter(p.get('country') or '?' for p in places if p['source'] in ('saved', 'review')).most_common(8))
    for i in issues:
        print('issue:', i)
    if a.out:
        o = pathlib.Path(a.out); o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(json.dumps(places, indent=1, ensure_ascii=False)); print('wrote', o)


if __name__ == '__main__':
    main()
