#!/usr/bin/env python3
"""Export EVERY visit in a Google Maps on-device Timeline.json to one flat CSV.

    pip install reverse-geocode
    python3 tools/maps_visits_export.py Timeline.json --out private/timeline_visits.csv \
        [--saved "Saved Places.json" --reviews Reviews.json] [--osm-cache private/osm_cache.json]

One row per visit segment, nothing dropped (home/work included, labelled in `kind`).
Timeline stores no place names, only a placeId and coordinates, so `name` is filled only where Google's own
name is known: a saved or reviewed pin within --match-m metres (default 25). `osm_guess` is an unverified
OpenStreetMap nearest-business guess from the cache, kept in its own column. Open any place with:
    https://www.google.com/maps/search/?api=1&query=<lat>,<lng>&query_place_id=<place_id>
Times are local to where the visit happened. Contains your movements: keep it private.
"""
import argparse, csv, datetime as dt, json, pathlib, re, sys
import reverse_geocode
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import nyc_osm_names as on

LL = re.compile(r'(-?\d+\.\d+)°?,\s*(-?\d+\.\d+)')


def pins(path):
    out = []
    if path:
        for f in json.loads(pathlib.Path(path).read_text(encoding='utf8'))['features']:
            c = (f.get('geometry') or {}).get('coordinates')
            n = (f['properties'].get('location') or {}).get('name')
            if c and c != [0, 0] and n:
                out.append((c[1], c[0], n))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('--out', required=True)
    ap.add_argument('--saved'); ap.add_argument('--reviews'); ap.add_argument('--osm-cache')
    ap.add_argument('--match-m', type=float, default=25)
    a = ap.parse_args()

    S = pins(a.saved) + pins(a.reviews)
    cache = json.loads(pathlib.Path(a.osm_cache).read_text()) if a.osm_cache and pathlib.Path(a.osm_cache).exists() else {}
    d = json.loads(pathlib.Path(a.src).read_text(encoding='utf8'))

    name_for, geo_for = {}, {}                   # per place: computed once
    rows = []
    for s in d['semanticSegments']:
        v = s.get('visit')
        if not v:
            continue
        c = v['topCandidate']; pid = c['placeId']; m = LL.search(c['placeLocation']['latLng'])
        lat, lng = float(m[1]), float(m[2])
        if pid not in name_for:
            best = min(((on.hav((lat, lng), (p[0], p[1])), p[2]) for p in S), default=(1e9, ''))
            name_for[pid] = best[1] if best[0] <= a.match_m else ''
            k = cache.get(pid) or {}
            ok = k.get('name') and k.get('m') is not None and k['m'] <= 40 and on.allowed(k.get('cat'), k.get('typ'))
            g = reverse_geocode.get((lat, lng))
            geo_for[pid] = (k['name'] if ok else '', g.get('city', ''), g.get('state', ''), g.get('country_code', ''))
        t0, t1 = dt.datetime.fromisoformat(s['startTime']), dt.datetime.fromisoformat(s['endTime'])
        osm, city, region, cc = geo_for[pid]
        rows.append((t0, [t0.strftime('%Y-%m-%d %H:%M'), t1.strftime('%Y-%m-%d %H:%M'),
                          round((t1 - t0).total_seconds() / 60), name_for[pid], osm, c.get('semanticType', ''),
                          v.get('hierarchyLevel', ''), f'{lat:.6f}', f'{lng:.6f}', city, region, cc, pid]))
    rows.sort(key=lambda r: r[0])                 # tz-aware datetimes sort chronologically
    out = pathlib.Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['start_local', 'end_local', 'minutes', 'name', 'osm_guess', 'kind', 'level', 'lat', 'lng', 'city', 'region', 'country', 'place_id'])
        w.writerows(r[1] for r in rows)
    print(f'{len(rows)} visits, {len(name_for)} distinct places -> {out} ({out.stat().st_size/1e6:.2f} MB)')
    print(f'named (Google, from saved/reviewed pins): {sum(1 for r in rows if r[1][3])} rows / {sum(1 for n in name_for.values() if n)} places')
    print(f'osm_guess filled: {sum(1 for r in rows if r[1][4])} rows')


if __name__ == '__main__':
    main()
