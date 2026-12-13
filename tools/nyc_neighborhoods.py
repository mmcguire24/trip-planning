#!/usr/bin/env python3
"""Build a self-contained HTML map of NYC neighborhoods you've visited.

    python3 tools/nyc_neighborhoods.py --kmz "NYC NEIGHBORHOODS MAP.kmz" \
        --timeline Timeline.json --saved "Saved Places.json" [--reviews Reviews.json] \
        --out private/nyc-neighborhoods.html

Outlines come from a My Maps KMZ (Polygon placemarks; description = borough) or, for
complete official boundaries, an NYC Open Data NTA GeoJSON (any --kmz path ending .geojson).
Timeline visits (home/work/aliases excluded) and saved/reviewed places are assigned to the
smallest polygon containing them. Output embeds personal data: keep it in private/.
"""
import argparse, collections, datetime as dt, json, math, pathlib, re, zipfile
import xml.etree.ElementTree as ET

SKIP = re.compile(r'wastewater|energy|racetrack|bus yard|mall|terminal|generating|facility|border|gated|power|landfill', re.I)
LL = re.compile(r'(-?\d+\.\d+)°?,\s*(-?\d+\.\d+)')


def clean(n):
    n = n.replace('\xa0', ' ').strip()
    return re.sub(r'\s*\(.*$', '', n).strip() or n


def polygons(kmz):
    z = zipfile.ZipFile(kmz); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
    ns = '{' + root.tag.split('}')[0][1:] + '}'
    out = []
    for pm in root.iter(ns + 'Placemark'):
        raw = (pm.findtext(ns + 'name') or '').replace('\xa0', ' ').strip()
        rings = []                                   # [(outer, [holes])]
        parse = lambda txt: [tuple(map(float, c.split(',')[:2])) for c in txt.split()]
        for poly in pm.iter(ns + 'Polygon'):
            ob = poly.find(f'{ns}outerBoundaryIs//{ns}coordinates')
            if ob is not None:
                rings.append((parse(ob.text), [parse(h.text) for h in poly.findall(f'{ns}innerBoundaryIs//{ns}coordinates')]))
        if not rings or SKIP.search(raw):
            continue
        out.append(dict(name=clean(raw), full=raw, borough=(pm.findtext(ns + 'description') or '').strip().title(), rings=rings))
    return out


def area(r):
    return abs(sum(r[i][0]*r[(i+1) % len(r)][1] - r[(i+1) % len(r)][0]*r[i][1] for i in range(len(r)))) / 2


def inside(pt, r):
    x, y = pt; c = False; j = len(r) - 1
    for i in range(len(r)):
        xi, yi = r[i]; xj, yj = r[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def rdp(pts, eps):
    """Ramer-Douglas-Peucker, iterative (no recursion limit), endpoints always kept."""
    if len(pts) < 4:
        return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True; stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        (x1, y1), (x2, y2) = pts[i], pts[j]; dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        best, k = -1.0, None
        for m in range(i + 1, j):
            x, y = pts[m]
            d = math.hypot(x - x1, y - y1) if L == 0 else abs(dy * (x - x1) - dx * (y - y1)) / L
            if d > best:
                best, k = d, m
        if k is not None and best > eps:
            keep[k] = True; stack += [(i, k), (k, j)]
    return [q for q, kp in zip(pts, keep) if kp]


def nta_polygons(path):
    """Official NYC Neighborhood Tabulation Areas (NYC Open Data, dataset 9nt8-h7nd), GeoJSON."""
    out = []
    for f in json.loads(pathlib.Path(path).read_text(encoding='utf8'))['features']:
        g, pr = f['geometry'], f['properties']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        rings = [([tuple(c[:2]) for c in poly[0]], [[tuple(c[:2]) for c in h] for h in poly[1:]]) for poly in polys]
        out.append(dict(name=pr['ntaname'].strip(), full=pr['ntaname'], borough=pr['boroname'].strip(), rings=rings))
    return out


def load_hoods(src):
    P = nta_polygons(src) if str(src).endswith(('.geojson', '.json')) else polygons(src)
    for p in P:
        p['area'] = sum(area(o) - sum(area(h) for h in hs) for o, hs in p['rings'])
        xs = [x for o, _ in p['rings'] for x, _ in o]; ys = [y for o, _ in p['rings'] for _, y in o]
        p['bb'] = (min(xs), min(ys), max(xs), max(ys))
    P.sort(key=lambda p: -p['area'])            # big first = drawn underneath
    for p in P:
        p.update(visits=0, hours=0.0, first=None, last=None, saved=[], places=set())
    return P


def locate_in(P, lng, lat):
    best = None
    for p in P:
        b = p['bb']
        if b[0] <= lng <= b[2] and b[1] <= lat <= b[3] and any(inside((lng, lat), o) and not any(inside((lng, lat), h) for h in hs) for o, hs in p['rings']):
            if best is None or p['area'] < best['area']:
                best = p
    return best


def main():
    ap = argparse.ArgumentParser()
    for k in ('kmz', 'timeline', 'saved', 'out'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--reviews')
    ap.add_argument('--public', action='store_true', help='emit only outlines, visited flag and --names (no counts/dates/saved)')
    ap.add_argument('--names', help='JSON {"Hood|Borough": [names]} from nyc_osm_names.py (public mode)')
    a = ap.parse_args()

    P = load_hoods(a.kmz)
    locate = lambda lng, lat: locate_in(P, lng, lat)

    d = json.loads(pathlib.Path(a.timeline).read_text(encoding='utf8'))
    n_in = 0
    for s in d['semanticSegments']:
        v = s.get('visit')
        if not v or v['topCandidate'].get('semanticType') in ('HOME', 'INFERRED_HOME', 'WORK', 'INFERRED_WORK', 'ALIASED_LOCATION'):
            continue
        m = LL.search(v['topCandidate'].get('placeLocation', {}).get('latLng', ''))
        if not m:
            continue
        p = locate(float(m[2]), float(m[1]))
        if not p:
            continue
        n_in += 1
        t0, t1 = dt.datetime.fromisoformat(s['startTime']), dt.datetime.fromisoformat(s['endTime'])
        p['visits'] += 1; p['hours'] += (t1 - t0).total_seconds() / 3600
        p['places'].add(v['topCandidate'].get('placeId'))
        day = t0.date().isoformat()
        p['first'] = min(p['first'] or day, day); p['last'] = max(p['last'] or day, day)

    for fn, tag in ((a.saved, 'saved'), (a.reviews, 'reviewed')):
        if not fn:
            continue
        for f in json.loads(pathlib.Path(fn).read_text(encoding='utf8'))['features']:
            c = (f.get('geometry') or {}).get('coordinates')
            if not c or c == [0, 0]:
                continue
            p = locate(c[0], c[1])
            if p:
                p['saved'].append(dict(name=f['properties'].get('location', {}).get('name', '?'), kind=tag))

    # projection: equirectangular, y flipped
    allx = [x for p in P for o, _ in p['rings'] for x, _ in o]; ally = [y for p in P for o, _ in p['rings'] for _, y in o]
    x0, x1, y0, y1 = min(allx), max(allx), min(ally), max(ally)
    k = math.cos(math.radians((y0 + y1) / 2)); W = 1000; H = round(W * (y1 - y0) / ((x1 - x0) * k))
    def proj(x, y): return ((x - x0) / (x1 - x0) * W, (y1 - y) / (y1 - y0) * H)

    def ring_path(r):
        pts = [proj(*q) for q in r]
        if len(pts) > 1 and pts[0] == pts[-1]:
            pts = pts[:-1]
        pts = rdp(pts, 0.35)                     # keeps every vertex that moves the outline > 0.35 px
        out = [pts[0]] + [q for a, q in zip(pts, pts[1:]) if (round(a[0], 1), round(a[1], 1)) != (round(q[0], 1), round(q[1], 1))]
        return ('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in out) + 'Z') if len(out) >= 3 else ''


    names = json.loads(pathlib.Path(a.names).read_text(encoding='utf8')) if a.names else {}
    data = []
    for p in P:
        path = ' '.join(ring_path(r) for o, hs in p['rings'] for r in [o, *hs])
        if a.public:
            data.append(dict(name=p['name'], borough=p['borough'], path=path, visited=bool(p['visits']),
                             top=names.get(p['name'] + '|' + p['borough'], []) if p['visits'] else []))
            continue
        data.append(dict(name=p['name'], borough=p['borough'], path=path, visits=p['visits'], hours=round(p['hours'], 1),
                         places=len(p['places']), first=p['first'], last=p['last'],
                         saved=sorted(p['saved'], key=lambda s: s['name'])[:40], nsaved=len(p['saved'])))
    html = (PUBLIC if a.public else TEMPLATE).replace('__DATA__', json.dumps(dict(w=W, h=H, hoods=data), ensure_ascii=False, separators=(',', ':')))
    out = pathlib.Path(a.out); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(html, encoding='utf8')
    vis = [p for p in P if p['visits']]
    print(f'{len(P)} neighborhoods; {len(vis)} visited; {n_in} visits placed in NYC; {sum(1 for p in P if p["saved"] and not p["visits"])} saved-only; wrote {out} ({out.stat().st_size//1024} KB)')


PUBLIC = r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>NYC neighborhoods I've explored</title>
<meta name="description" content="A map of the New York City neighborhoods we have explored, with a few favorite spots in each.">
<style>
:root{--bg:#fafaf7;--fg:#1d1d1b;--mut:#6b6b66;--line:#fff;--none:#e4e2dc;--vis:#2f77a8}
@media(prefers-color-scheme:dark){:root{--bg:#161616;--fg:#eee;--mut:#9a9a94;--line:#161616;--none:#2c2b28;--vis:#68a9d1}}
*{box-sizing:border-box}body{margin:0;font:15px/1.45 system-ui,sans-serif;background:var(--bg);color:var(--fg)}
header{padding:16px 20px 4px}h1{margin:0;font-size:20px}.sub{color:var(--mut)}
main{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:16px;padding:8px 20px 24px}
aside{align-self:start;position:sticky;top:8px}
@media(max-width:800px){main{grid-template-columns:1fr}aside{order:-1;top:0;z-index:2;background:var(--bg);padding:6px 0 8px;border-bottom:1px solid var(--none)}aside h2{display:none}.stat{font-size:20px}aside #info{min-height:0;max-height:34vh;overflow:auto}svg{max-height:none}}
svg{display:block;width:100%;height:auto;max-height:calc(100vh - 150px);margin:0 auto}
path{-webkit-tap-highlight-color:transparent;outline:none;stroke:var(--line);stroke-width:.8px;vector-effect:non-scaling-stroke;stroke-linejoin:round;fill-rule:evenodd;cursor:pointer;fill:var(--none)}path.v{fill:var(--vis)}path:hover,path.sel{stroke:var(--fg);stroke-width:2px}
.ctl{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 10px}button{font:inherit;padding:4px 10px;border:1px solid var(--mut);background:transparent;color:var(--fg);border-radius:14px;cursor:pointer}button.on{background:var(--fg);color:var(--bg)}
aside h2{font-size:15px;margin:14px 0 4px}#info{min-height:120px;padding:10px;border:1px solid var(--none);border-radius:8px}
.leg{display:flex;gap:14px;color:var(--mut);font-size:13px;margin:4px 0}.leg i{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:4px;vertical-align:-1px}
ul{margin:4px 0;padding-left:18px}a{color:var(--vis)}.stat{font-size:28px;font-weight:600}
</style></head><body>
<header><h1>NYC neighborhoods we've explored</h1><div class="sub">Tap a neighborhood for a few spots we keep going back to. Place names from OpenStreetMap, linked to Google Maps.</div></header>
<main><div><div class="ctl" id="ctl"></div><svg id="map" role="img" aria-label="Map of NYC neighborhoods; explored ones are shaded"></svg>
<div class="leg"><span><i style="background:var(--vis)"></i>explored</span><span><i style="background:var(--none)"></i>not yet</span></div><div class="sub" style="font-size:12px;margin-top:6px">Boundaries: NYC Open Data, 2020 Neighborhood Tabulation Areas. Places: OpenStreetMap.</div></div>
<aside><div class="stat" id="stat"></div><div class="sub" id="stat2"></div><h2>Selected</h2><div id="info" class="sub">Tap a neighborhood.</div></aside></main>
<script>
const D=__DATA__;const svg=document.getElementById('map');svg.setAttribute('viewBox',`0 0 ${D.w} ${D.h}`);const NS='http://www.w3.org/2000/svg';
let boro='All';const boros=['All',...new Set(D.hoods.map(h=>h.borough).filter(Boolean))].sort((a,b)=>a=='All'?-1:b=='All'?1:a.localeCompare(b));
const gm=t=>`https://www.google.com/maps/search/?api=1&query=${t.lat},${t.lng}&query_place_id=${encodeURIComponent(t.id)}`;
const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
D.hoods.forEach(h=>{const p=document.createElementNS(NS,'path');p.setAttribute('d',h.path);if(h.visited)p.setAttribute('class','v');
 p.onmouseenter=p.onclick=()=>show(h,p);svg.appendChild(p);h.el=p;});
function show(h,p){document.querySelectorAll('path.sel').forEach(e=>e.classList.remove('sel'));p.classList.add('sel');
 document.getElementById('info').innerHTML=`<b>${esc(h.name)}</b> <span class="sub">${esc(h.borough)}</span><br>`+
 (h.visited?(h.top.length?`<ul>${h.top.map(t=>`<li><a href="${gm(t)}" target="_blank" rel="noopener">${esc(t.n)}</a></li>`).join('')}</ul>`:'Explored'):'Not explored yet');}
const c=document.getElementById('ctl');boros.forEach(b=>{const e=document.createElement('button');e.textContent=b;e.className=b==boro?'on':'';
 e.onclick=()=>{boro=b;[...c.children].forEach(x=>x.className=x.textContent==b?'on':'');apply()};c.appendChild(e)});
function apply(){let n=0,v=0;D.hoods.forEach(h=>{const on=boro=='All'||h.borough==boro;h.el.style.opacity=on?1:.12;if(on){n++;if(h.visited)v++}});
 document.getElementById('stat').textContent=`${v} of ${n}`;document.getElementById('stat2').textContent='neighborhoods explored'+(boro=='All'?'':' in '+boro);}
apply();
</script></body></html>'''


TEMPLATE = r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>NYC neighborhoods visited</title>
<style>
:root{--bg:#fafaf7;--fg:#1d1d1b;--mut:#6b6b66;--line:#fff;--none:#e4e2dc;--saved:#f2c14e;--v1:#b7d7e8;--v2:#6fa8cc;--v3:#2f77a8;--v4:#103f66}
@media(prefers-color-scheme:dark){:root{--bg:#161616;--fg:#eee;--mut:#9a9a94;--line:#161616;--none:#2c2b28;--saved:#c99a2e;--v1:#35566b;--v2:#4a85ab;--v3:#68a9d1;--v4:#a9d4ee}}
*{box-sizing:border-box}body{margin:0;font:15px/1.45 system-ui,sans-serif;background:var(--bg);color:var(--fg)}
header{padding:16px 20px 4px}h1{margin:0;font-size:20px}.sub{color:var(--mut)}
main{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:16px;padding:8px 20px 24px}
@media(max-width:800px){main{grid-template-columns:1fr}}
svg{width:100%;height:auto;background:var(--bg)}path{stroke:var(--line);stroke-width:.6;cursor:pointer;fill:var(--none)}path:hover,path.sel{stroke:var(--fg);stroke-width:1.6}
.ctl{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 10px}button{font:inherit;padding:4px 10px;border:1px solid var(--mut);background:transparent;color:var(--fg);border-radius:14px;cursor:pointer}button.on{background:var(--fg);color:var(--bg)}
aside h2{font-size:15px;margin:14px 0 4px}#info{min-height:150px;padding:10px;border:1px solid var(--none);border-radius:8px}
.leg{display:flex;gap:10px;flex-wrap:wrap;color:var(--mut);font-size:13px;margin:4px 0}.leg i{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:4px;vertical-align:-1px}
ul{margin:4px 0;padding-left:18px;color:var(--mut);font-size:13px}.stat{font-size:28px;font-weight:600}
</style></head><body>
<header><h1>NYC neighborhoods I've visited</h1><div class="sub">From Google Maps Timeline visits (home &amp; work excluded) and saved places. Click a neighborhood.</div></header>
<main><div><div class="ctl" id="ctl"></div><svg id="map" role="img" aria-label="Map of NYC neighborhoods shaded by visits"></svg>
<div class="leg"><span><i style="background:var(--none)"></i>no data</span><span><i style="background:var(--saved)"></i>saved, not visited</span>
<span><i style="background:var(--v1)"></i>1-2 visits</span><span><i style="background:var(--v2)"></i>3-9</span><span><i style="background:var(--v3)"></i>10-29</span><span><i style="background:var(--v4)"></i>30+</span></div></div>
<aside><div class="stat" id="stat"></div><div class="sub" id="stat2"></div><h2>Selected</h2><div id="info" class="sub">Hover or tap a neighborhood.</div>
<h2>Saved but not visited yet</h2><ul id="todo"></ul></aside></main>
<script>
const D=__DATA__;const svg=document.getElementById('map');svg.setAttribute('viewBox',`0 0 ${D.w} ${D.h}`);
let boro='All';const boros=['All',...new Set(D.hoods.map(h=>h.borough).filter(Boolean))].sort((a,b)=>a=='All'?-1:b=='All'?1:a.localeCompare(b));
const col=h=>h.visits>=30?'var(--v4)':h.visits>=10?'var(--v3)':h.visits>=3?'var(--v2)':h.visits>=1?'var(--v1)':h.nsaved?'var(--saved)':'var(--none)';
const NS='http://www.w3.org/2000/svg';
D.hoods.forEach((h,i)=>{const p=document.createElementNS(NS,'path');p.setAttribute('d',h.path);p.style.fill=col(h);p.dataset.i=i;
 p.onmouseenter=p.onclick=()=>show(h,p);svg.appendChild(p);h.el=p;});
function show(h,p){document.querySelectorAll('path.sel').forEach(e=>e.classList.remove('sel'));p.classList.add('sel');
 const s=h.saved.slice(0,8).map(x=>`<li>${x.name}${x.kind=='reviewed'?' ★':''}</li>`).join('');
 document.getElementById('info').innerHTML=`<b>${h.name}</b> <span class="sub">${h.borough}</span><br>`+
 (h.visits?`${h.visits} visits · ${h.places} places · ~${h.hours} h<br>${h.first} → ${h.last}`:'No Timeline visits')+
 (h.nsaved?`<br>${h.nsaved} saved/reviewed place${h.nsaved>1?'s':''}<ul>${s}</ul>`:'');}
const c=document.getElementById('ctl');boros.forEach(b=>{const e=document.createElement('button');e.textContent=b;e.className=b==boro?'on':'';
 e.onclick=()=>{boro=b;[...c.children].forEach(x=>x.className=x.textContent==b?'on':'');apply()};c.appendChild(e)});
function apply(){let n=0,v=0;D.hoods.forEach(h=>{const on=boro=='All'||h.borough==boro;h.el.style.opacity=on?1:.12;if(on){n++;if(h.visits)v++}});
 document.getElementById('stat').textContent=`${v} of ${n}`;document.getElementById('stat2').textContent='neighborhoods with a recorded visit'+(boro=='All'?'':' in '+boro);
 document.getElementById('todo').innerHTML=D.hoods.filter(h=>(boro=='All'||h.borough==boro)&&!h.visits&&h.nsaved).sort((a,b)=>b.nsaved-a.nsaved).slice(0,15)
  .map(h=>`<li>${h.name} (${h.nsaved})</li>`).join('')||'<li>none</li>';}
apply();
</script></body></html>'''

if __name__ == '__main__':
    main()
