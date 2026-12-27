#!/usr/bin/env python3
"""Turn a Google Maps on-device Timeline.json into places visited and trips away.

    pip install reverse-geocode          # offline city lookup, no network needed
    python3 tools/maps_timeline.py Timeline.json [--out private/timeline.json] [--away-km 80]

Visits in this format have only a coordinate and a placeId (no names), so places
are labeled with the nearest city/region/country. Home, work and saved aliases are
dropped, and anything within --home-km of home is treated as "home area". A trip
is a run of visits more than --away-km from home, split by gaps of --gap-days.
Output is personal data: keep it under private/ (gitignored).
"""
import argparse, collections, datetime as dt, json, math, pathlib, re
import reverse_geocode

LL = re.compile(r'(-?\d+\.\d+)°?,\s*(-?\d+\.\d+)')


def ll(s):
    m = LL.search(s or '')
    return (float(m[1]), float(m[2])) if m else None


def km(a, b):
    p = math.pi / 180
    h = math.sin((b[0]-a[0])*p/2)**2 + math.cos(a[0]*p)*math.cos(b[0]*p)*math.sin((b[1]-a[1])*p/2)**2
    return 12742 * math.asin(math.sqrt(h))


def geo(c):
    g = reverse_geocode.get(c)
    return dict(city=g['city'], region=g.get('state'), country=g['country'], cc=g['country_code'])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('--out')
    ap.add_argument('--away-km', type=float, default=80)
    ap.add_argument('--home-km', type=float, default=3)
    ap.add_argument('--gap-days', type=float, default=2)
    a = ap.parse_args()
    d = json.loads(pathlib.Path(a.src).read_text(encoding='utf8'))
    home = next((ll(p['placeLocation']) for p in d.get('userLocationProfile', {}).get('frequentPlaces', [])
                 if p.get('label') == 'HOME'), None)
    if not home:
        raise SystemExit('no HOME in userLocationProfile; cannot compute distance from home')

    visits, skipped = [], collections.Counter()
    for s in d['semanticSegments']:
        v = s.get('visit')
        if not v:
            continue
        c = v['topCandidate']; pos = ll(c.get('placeLocation', {}).get('latLng'))
        if not pos:
            skipped['no coordinates'] += 1; continue
        if c.get('semanticType') in ('HOME', 'INFERRED_HOME', 'WORK', 'INFERRED_WORK', 'ALIASED_LOCATION'):
            skipped[c['semanticType']] += 1; continue
        t0, t1 = dt.datetime.fromisoformat(s['startTime']), dt.datetime.fromisoformat(s['endTime'])
        visits.append(dict(place=c.get('placeId'), pos=pos, t0=t0, t1=t1, dist=km(home, pos),
                           prob=c.get('probability', 0)))
    visits.sort(key=lambda x: x['t0'])

    agg = {}
    for v in visits:
        r = agg.setdefault(v['place'], dict(placeId=v['place'], lat=v['pos'][0], lng=v['pos'][1], visits=0,
                                            hours=0.0, first=v['t0'].date().isoformat(), last='', distKm=round(v['dist'])))
        r['visits'] += 1; r['hours'] += (v['t1'] - v['t0']).total_seconds() / 3600
        r['last'] = v['t1'].date().isoformat()
    places = list(agg.values())
    for p in places:
        p['hours'] = round(p['hours'], 1); p.update(geo((p['lat'], p['lng'])))

    trips, cur = [], None
    for v in visits:
        if v['dist'] < a.away_km:
            continue
        if cur and (v['t0'] - cur['end']).total_seconds() / 86400 <= a.gap_days:
            cur['end'] = max(cur['end'], v['t1']); cur['v'].append(v)
        else:
            cur = dict(start=v['t0'], end=v['t1'], v=[v]); trips.append(cur)
    out_trips = []
    for t in trips:
        gs = collections.Counter((geo(v['pos'])['country'], geo(v['pos'])['city']) for v in t['v'])
        far = max(t['v'], key=lambda v: v['dist'])
        out_trips.append(dict(start=t['start'].date().isoformat(), end=t['end'].date().isoformat(),
                              days=(t['end'].date() - t['start'].date()).days + 1, visits=len(t['v']),
                              farthestKm=round(far['dist']), countries=sorted({c for c, _ in gs}),
                              topCities=[f'{c}, {k}' for (k, c), _ in gs.most_common(4)]))

    print(f'home-area filter uses HOME from profile; {len(visits)} non-home/work visits, {len(places)} distinct places')
    print('skipped:', dict(skipped))
    print(f'{len(out_trips)} trips (> {a.away_km:.0f} km from home, gap <= {a.gap_days:g} d); '
          f'{sum(1 for t in out_trips if t["countries"] != ["United States"])} touch outside the US')
    byc = collections.Counter(p['country'] for p in places if p['distKm'] >= a.away_km)
    print('places away from home by country:', byc.most_common(12))
    print('trips per year:', dict(sorted(collections.Counter(t['start'][:4] for t in out_trips).items())))
    if a.out:
        o = pathlib.Path(a.out); o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(json.dumps(dict(places=places, trips=out_trips), indent=1, ensure_ascii=False))
        print('wrote', o)


if __name__ == '__main__':
    main()
