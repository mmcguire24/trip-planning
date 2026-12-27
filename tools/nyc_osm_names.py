#!/usr/bin/env python3
"""Find public business names for your most-visited places in each NYC neighborhood (OpenStreetMap).

    python3 tools/nyc_osm_names.py --kmz KMZ --timeline Timeline.json \
        [--per-hood 6] [--min-visits 2] --out private/osm_names.json

Visits are grouped by Timeline placeId, ranked per neighborhood, then each place's coordinate is
reverse-geocoded against the OSM POI layer (Nominatim, 1 request/second, results cached in
private/osm_cache.json so reruns resume). Only businesses/attractions/parks within --max-m metres are kept;
residences, offices, healthcare, schools, lodging, gyms and anything near home/work are dropped.
Output maps neighborhood -> up to --top {n, id, lat, lng}: the OSM name plus Google's own placeId and recorded location (for Maps links); no counts or dates. Still keep it in private/ until reviewed.
"""
import argparse, collections, json, math, pathlib, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import nyc_neighborhoods as nn

UA = 'personal-nyc-neighborhood-map/1.0'
OK = {
    'amenity': {'restaurant', 'cafe', 'bar', 'pub', 'fast_food', 'food_court', 'ice_cream', 'biergarten', 'nightclub',
                'cinema', 'theatre', 'arts_centre', 'library', 'marketplace', 'bbq', 'events_venue'},
    'tourism': {'attraction', 'museum', 'gallery', 'zoo', 'aquarium', 'viewpoint', 'theme_park', 'artwork'},
    'leisure': {'park', 'garden', 'nature_reserve', 'stadium', 'marina', 'beach_resort', 'dog_park', 'water_park', 'bowling_alley', 'miniature_golf'},
    'historic': None, 'shop': None,                         # None = any type
}
BAD_SHOP = {'doctors', 'hairdresser', 'beauty', 'massage', 'tattoo', 'pawnbroker', 'funeral_directors', 'travel_agency', 'estate_agent'}


def hav(a, b):
    p = math.pi / 180
    h = math.sin((b[0]-a[0])*p/2)**2 + math.cos(a[0]*p)*math.cos(b[0]*p)*math.sin((b[1]-a[1])*p/2)**2
    return 12742000 * math.asin(math.sqrt(h))


NAME_BAD = re.compile(r'construction|^\W*$', re.I)


def allowed(cat, typ):
    if cat not in OK or (cat == 'shop' and typ in BAD_SHOP):
        return False
    return OK[cat] is None or typ in OK[cat]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kmz', required=True); ap.add_argument('--timeline', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--per-hood', type=int, default=6); ap.add_argument('--top', type=int, default=3)
    ap.add_argument('--min-visits', type=int, default=2); ap.add_argument('--max-m', type=float, default=40)
    ap.add_argument('--exclude-m', type=float, default=2000, help='drop places this close to home (metres)')
    ap.add_argument('--work-exclude-m', type=float, default=400, help='drop places this close to work (metres)')
    ap.add_argument('--limit', type=int, default=0, help='lookups this run (0 = all); cache persists')
    a = ap.parse_args()

    P = nn.load_hoods(a.kmz)
    d = json.loads(pathlib.Path(a.timeline).read_text(encoding='utf8'))
    # home/work come from the Timeline file itself at runtime; never hardcode them in the repo
    anchors = []
    for f in d.get('userLocationProfile', {}).get('frequentPlaces', []):
        m = nn.LL.search(f.get('placeLocation', ''))
        if m and f.get('label') in ('HOME', 'WORK'):
            anchors.append(((float(m[1]), float(m[2])), a.exclude_m if f['label'] == 'HOME' else a.work_exclude_m))
    if len(anchors) < 2:
        sys.exit('could not find HOME and WORK in userLocationProfile; refusing to run without the privacy filter')
    per = collections.defaultdict(lambda: collections.defaultdict(lambda: dict(n=0, pts=[])))
    for s in d['semanticSegments']:
        v = s.get('visit')
        if not v or v['topCandidate'].get('semanticType') in ('HOME', 'INFERRED_HOME', 'WORK', 'INFERRED_WORK', 'ALIASED_LOCATION'):
            continue
        m = nn.LL.search(v['topCandidate'].get('placeLocation', {}).get('latLng', ''))
        if not m:
            continue
        lat, lng = float(m[1]), float(m[2])
        h = nn.locate_in(P, lng, lat)
        if h:
            r = per[h['name'] + '|' + h['borough']][v['topCandidate']['placeId']]; r['n'] += 1; r['pts'].append((lat, lng))

    todo = {}
    for hood, places in per.items():
        ranked = sorted(places.items(), key=lambda kv: -kv[1]['n'])
        for pid, r in [x for x in ranked if x[1]['n'] >= a.min_visits][:a.per_hood]:
            pt = (sum(p[0] for p in r['pts']) / len(r['pts']), sum(p[1] for p in r['pts']) / len(r['pts']))
            if all(hav(pt, c) > r for c, r in anchors):
                todo[pid] = pt

    cache_f = pathlib.Path('private/osm_cache.json'); cache_f.parent.mkdir(exist_ok=True)
    cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
    # also refresh named entries cached before POI positions were stored (needed for map links)
    pending = [(k, v) for k, v in todo.items() if k not in cache]
    if a.limit:
        pending = pending[:a.limit]
    print(f'{len(todo)} candidate places, {len(pending)} to look up (~{len(pending)*1.1/60:.0f} min)', flush=True)
    for i, (pid, (lat, lng)) in enumerate(pending, 1):
        url = 'https://nominatim.openstreetmap.org/reverse?' + urllib.parse.urlencode(
            dict(format='jsonv2', lat=f'{lat:.6f}', lon=f'{lng:.6f}', layer='poi', zoom=18, addressdetails=0))
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=30) as resp:
                j = json.load(resp)
            cache[pid] = dict(name=j.get('name') or None, cat=j.get('category'), typ=j.get('type'),
                              m=round(hav((lat, lng), (float(j['lat']), float(j['lon'])))) if 'lat' in j else None,
                              plat=round(float(j['lat']), 5) if 'lat' in j else None, plon=round(float(j['lon']), 5) if 'lon' in j else None)
        except Exception as e:                    # network hiccup: leave uncached, retry on next run
            print('lookup failed:', type(e).__name__, flush=True)
        if i % 25 == 0:
            cache_f.write_text(json.dumps(cache)); print(f'  {i}/{len(pending)}', flush=True)
        time.sleep(1.1)
    cache_f.write_text(json.dumps(cache))

    hood_names = {h['name'].lower() for h in P}
    out, kept = {}, 0
    for hood, places in per.items():
        names, seen = [], set()
        for pid, r in sorted(places.items(), key=lambda kv: -kv[1]['n']):
            if pid not in todo:                   # excluded: near home/work, too few visits, or outside the top N
                continue
            c = cache.get(pid)
            if c and c['name'] and not NAME_BAD.search(c['name']) and c['name'].lower() not in hood_names and c['m'] is not None and c['m'] <= a.max_m and allowed(c['cat'], c['typ']) and c['name'] not in seen:
                pts = per[hood][pid]['pts']          # Google's recorded location for this place
                seen.add(c['name']); names.append(dict(n=c['name'], id=pid, lat=round(sum(x[0] for x in pts) / len(pts), 5), lng=round(sum(x[1] for x in pts) / len(pts), 5)))
            if len(names) >= a.top:
                break
        if names:
            out[hood] = names; kept += len(names)
    pathlib.Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f'{len(out)} neighborhoods with names, {kept} names total -> {a.out}')


if __name__ == '__main__':
    main()
