"""Build stays.html and its map entry in js/maps-data.js from the STAYS list below.

Edit the REGIONS / S lists, then run:  python3 tools/stays.py
"""
import html, json, pathlib, re
E = html.escape
ROOT = pathlib.Path(__file__).resolve().parent.parent

# region id, title, intro, color, plan fit
REGIONS = [
 ('takayama', 'Takayama', 'The lead plan has 2 nights here. These are in or near town, about 15 minutes from the old streets.', '#b23a0e', 'Alps &amp; Kyoto, Days 3–4'),
 ('okuhida', 'Okuhida hot-spring villages', 'Small family inns about 1 hr by bus from Takayama, below the Northern Alps peaks. One way to use them: swap one Takayama night for a mountain night and ride the Shin-Hotaka Ropeway.', '#9a3412', 'Option for Alps &amp; Kyoto, Day 3 or 4'),
 ('kyoto', 'Kyoto', '4 nights on the lead plan. A whole machiya townhouse keeps the six of us together; the ryokan are one-night splurges.', '#a16207', 'Alps &amp; Kyoto, Days 5–8'),
 ('japansea', 'Miyazu, Amanohashidate &amp; Ine', 'Only if the Miyazu day trip becomes an overnight (see Variations on the lead plan). Ine is about 40 minutes from Amanohashidate by car or bus.', '#0e7490', 'Option for Alps &amp; Kyoto, Day 7'),
 ('niigata', 'Niigata snow country', 'For the Niigata, Alps &amp; Kyoto plan: one night between Tokyo and Takayama. There is no ORIX hotel in Niigata.', '#0f766e', 'Niigata, Alps &amp; Kyoto, Day 3'),
 ('tokyo', 'Tokyo', 'The final nights on any plan.', '#1e40af', 'All plans, last nights'),
 ('nagano', 'Matsumoto, Kiso Valley &amp; Shirahone', 'For the Alps &amp; Kiso villages plan.', '#166534', 'Alps &amp; Kiso villages'),
 ('orix', 'ORIX hotels that fit a route', 'ORIX Hotels &amp; Resorts properties near our stops.', '#6b7280', 'Various'),
]

# key, region, name, ll, type, what, price, watch, links[(label,url)]
S = [
 ('iiyama','takayama','Hanaougi Bettei Iiyama',[36.140,137.268],'Boutique onsen ryokan · 15 rooms · adults only',
  'The more intimate of the two Hanaougi inns. Rooms with private open-air hot-spring baths, and kaiseki in a private dining room where you watch the chef. There is a five-dish Hida beef plan.',
  'From about ¥25,000 per person per night with dinner and breakfast (IKYU shows about ¥49,000 for two). Rooms with an open-air bath roughly ¥35,000–50,000+ per person.',
  'Adults only. Prices on booking sites are inconsistent (per room vs per person), so check on IKYU with dates.',
  [('IKYU (English plans)','https://www.ikyu.com/en-us/00001212/'),('Japan Ryokan Guide','https://www.japanryokanguide.com/en/ryokans/takayama-iiyama'),('Scott Dunn','https://scottdunn.com/japan/hotels/hanaougi-bettei-iiyama')]),
 ('hanaougi','takayama','Hidatei Hanaougi',[36.138,137.265],'Onsen ryokan · English-speaking staff',
  'Bigger sister to Iiyama. Private outdoor bath rooms as well as public baths, and Hida beef kaiseki that reviewers rave about (shabu-shabu especially).',
  'Standard room from about ¥27,000 per person (IKYU shows about ¥54,000 for two). Open-air bath rooms from about ¥43,000 per person (japan-guide). Top Hida beef plans ¥75,000+ per person.',
  'A few reviews call the food average. Prices spike for the April 14–15 festival.',
  [('IKYU (English plans)','https://www.ikyu.com/en-us/00001196/'),('Gifu Onsen guide','https://www.gifu-onsen.jp/en/oyado/hida/hidatakayama/hanaougi'),('Tripadvisor reviews','https://www.tripadvisor.com/Hotel_Review-g298113-d1088636-Reviews-or30-Hidatei_Hanaougi-Takayama_Gifu_Prefecture_Tokai_Chubu.html')]),
 ('machiyatakayama','takayama','The Machiya Hotel Takayama',[36.142,137.259],'Restored townhouse hotel · 14 rooms + a private house',
  'In a renovated merchant house near the old town, with tatami or Western rooms. Also has a separate restored two-storey machiya rented to one group a night, which could be ours.',
  'No reliable price found.',
  'Small and books up fast (guest rating about 9.6). Check how many the private house sleeps. Not an onsen ryokan.',
  [('Official site','https://www.machiya-inn-japan.com/takayama/mh-takayama/'),('The Hotel Guru','https://thehotelguru.com/hotel/the-machiya-hotel-takayama')]),
 ('murayama','takayama','Ryokan Murayama',None,'Value onsen ryokan',
  'A step down in price that still includes free use of a private bath and Hida beef shabu-shabu, with private dining on weekdays.',
  'Lower than the Hanaougi inns; check dates.',
  'Less of a "standout" stay.',
  [('IKYU','https://www.ikyu.com/en-us/00905716/')]),
 ('iori','takayama','iori ichinomachi (Hida Furukawa)',[36.238,137.186],'Restored townhouses in a canal town',
  'Quiet machiya stays in Hida Furukawa, a sake-brewery canal town 15 minutes by train from Takayama and much less touristy.',
  'No reliable price found.',
  'Means a short train ride into Takayama each day.',
  [('Scott Dunn','https://scottdunn.com/japan/hotels/iori-ichinomachi')]),

 ('yukimurasaki','okuhida','Yukimurasaki',[36.276,137.574],'14 rooms, each with its own open-air bath',
  'In the Shin-Hotaka area near the ropeway. Every room has an en-suite open-air bath, and it is probably the nicest of the small Okuhida inns.',
  'No reliable price found.',
  'About 1 hr by bus from Takayama. Check that the ropeway is running on our dates.',
  [('Official site','http://www.yukimurasaki.com/lg_en/')]),
 ('hisui','okuhida','Onyado Hisui (Fukuji Onsen)',[36.245,137.537],'Traditional ryokan with private bathhouses',
  'Separate men\'s and women\'s open-air baths, detached private bathhouses, and Hida beef dinners.',
  'No reliable price found.',
  'Also has a mixed open-air bath; the private bathhouses avoid that.',
  [('Japanese Onsen guide','https://japanese-onsen.com/ryokans/onyado-hisui/')]),
 ('gizan','okuhida','Ryokan Gizan (Shin-Hirayu)',[36.212,137.533],'Small inn · 4 private outdoor baths',
  'Four private open-air baths you can use without booking, open 3 pm to 9 am.',
  'No reliable price found.',
  '',
  [('Official site','https://shinhirayu-gizan.com/en/')]),
 ('nakaodaira','okuhida','Private Bath Inn Nakaodaira',None,'6 rooms · 6 private baths',
  'Tiny: six rooms and six private onsen baths open around the clock. With three rooms we would be half the inn.',
  'No reliable price found.',
  '',
  [('Okuhida ryokan list (IKYU)','https://www.ikyu.com/en-us/onsen/210010/si1d/')]),

 ('machiyakyoto','kyoto','Whole machiya townhouse for 6',[35.000,135.762],'Private rental · 3 bedrooms',
  'A restored wooden townhouse with a small garden, shared by all six of us for 4 nights. Two that fit: Gojo Samurai Machiya (3 bedrooms, walk to Kawaramachi) and Takeya Bekkan (3 bedrooms, 2 baths, hot tub, near Nijo Castle).',
  'Takeya Bekkan was listed from about A$768 a night (April 2026). Kyoto adds an accommodation tax at check-in.',
  'Some listings count floor cushions as beds; check the bed setup. Check the location too.',
  [('Gojo Samurai Machiya','https://www.airbnb.co.uk/rooms/5365947'),('Machiya listings sleeping 6 (Vrbo)','https://www.vrbo.com/en-gb/p20135686')]),
 ('hoshinoyakyoto','kyoto','Hoshinoya Kyoto',[35.013,135.667],'25-room riverside ryokan · arrive by boat',
  'A 15-minute private wooden boat ride up the river from Arashiyama to a secluded inn. A one-night splurge.',
  'Expensive; check dates.',
  'In floods they take you by van instead. Rooms are for 2–3, so 3 rooms.',
  [('Official site','https://hoshinoresorts.com/en/hotels/hoshinoyakyoto/'),('Inside Kyoto review','https://insidekyoto.com/hoshinoya-kyoto-arashiyama')]),
 ('tawaraya','kyoto','Tawaraya or Hiiragiya',[35.0106,135.7650],'Historic ryokan, across the street from each other',
  'Regularly ranked the best ryokan in Kyoto. Tawaraya dates to the early 1700s and is still run by the founding family; its rooms open onto private moss gardens. Hiiragiya (1818) is polished and at home with foreign guests.',
  'Very expensive.',
  'Tiny and hard to get for 3 rooms at once. Best as a single night.',
  [('Inside Kyoto: best high-end ryokan','https://www.insidekyoto.com/best-high-end-ryokan-in-kyoto')]),

 ('tatsuki','japansea','Funaya Tatsuki (Ine)',[35.676,135.288],'Whole boathouse over the water · up to 6',
  'A fishing boathouse rented privately for up to 6 guests, which fits the group exactly. Wake up on Ine Bay.',
  'Check on the booking page.',
  'Remote: about 40 minutes beyond Amanohashidate. Ine\'s inns often book 3 months out.',
  [('Booking page','https://reserve.489ban.net/client/funaya-tatsuki/4/detail/1248845'),('All Ine boathouse inns','https://www.ine-kankou.jp/e_inn/kagiya')]),
 ('monjusou','japansea','Monjusou',[35.557,135.190],'Onsen inn founded in 1690',
  'A 3-minute walk from Amanohashidate Station, next to the sandbar. Some rooms have private open-air baths.',
  'From about ¥33,000 per person per night (booking site).',
  '',
  [('Rakuten Travel','https://travel.rakuten.com/usa/en-us/hotel_info_item/cnt_japan/sub_kyoto/cty_miyazu_city/10123456795760/')]),
 ('genmyoan','japansea','Genmyoan',[35.588,135.184],'Hilltop ryokan with sandbar views',
  'Most rooms look down over Amanohashidate.',
  'Listings range from about ¥20,000 to ¥50,000 per person.',
  'One reviewer found the meals not worth the price.',
  [('Travelocity','https://www.travelocity.com/Miyazu-Hotels-Genmyoan.h4100205.Hotel-Information'),('Wanderlog','https://wanderlog.com/place/details/3064126')]),

 ('hoshinoyatokyo','tokyo','Hoshinoya Tokyo',[35.687,139.765],'Ryokan in a tower · rooftop onsen',
  'A ryokan in Otemachi with a hot-spring bath open to the sky on the roof. Each floor has 6 rooms and a shared lounge, so 3 rooms on one floor would feel like our own inn.',
  'Expensive; check dates.',
  'Rooms hold 1–3 people. Contact the hotel about a group.',
  [('Official site','https://hoshinoresorts.com/en/hotels/hoshinoyatokyo/'),('Afar review','https://www.afar.com/hotels/hoshinoya-tokyo-review')]),

 ('honbako','nagano','Matsumoto Honbako / Matsumoto Jujo',[36.258,137.991],'Restored 17th-century inn · Asama Onsen',
  'Fifteen minutes from Matsumoto. Bookshelves run through the hotel, and every room has its own hot-spring bath and mountain views.',
  'No reliable price found.',
  '',
  [('Matsumoto Jujo (Marriott)','https://www.marriott.com/en-us/hotels/mmjjj-matsumoto-jujo-a-member-of-design-hotels/overview/'),('Matsumoto Honbako','https://www.walkintoluxury.com/accommodation/matsumoto-honbako')]),
 ('byaku','nagano','BYAKU Narai',[35.967,137.811],'16 rooms in a 1793 sake brewery · Michelin Key',
  'On the old Nakasendo road in Narai-juku, with a restaurant, a sake tasting bar and a shared bath. Narai is already a swap option for Magome.',
  'One third-party site lists about $870 a night; unconfirmed.',
  '',
  [('Michelin Guide','https://guide.michelin.com/en/hotels-stays/narai-juku/byaku-narai-13531'),('IKYU','https://www.ikyu.com/en-us/00002911/')]),
 ('awanoyu','nagano','Awanoyu (Shirahone Onsen)',[36.142,137.639],'Mountain inn from 1912 · milky-white hot spring',
  'At 1,400 m between Matsumoto and Kamikōchi, famous for milky sulfur water.',
  'Listed from about $250 per person per night.',
  'Its best-known bath is a large mixed-gender outdoor pool, and guides call it adult-oriented. Check the bath setup before booking with family.',
  [('Japan Ryokan Guide','https://www.japanryokanguide.com/en/ryokans/shirahone-awanoyu')]),

 ('satoyamajujo','niigata','Satoyama Jujo (Minami-uonuma)',[37.135,138.915],'Design hotel in an old snow-country farmhouse · 13 rooms',
  'Folk architecture with Scandinavian touches, an open-air onsen looking at Mount Makihata, and SANABURI, a farm-to-table restaurant of snow-country cooking with a kitchen tour before dinner. Listed by Michelin and The World\'s 50 Best Discovery. About 80 minutes from Tokyo by shinkansen (Urasa).',
  'Rates are on its booking page only; not checked yet.',
  'Only 13 rooms, so 3 rooms for us is a big share: book early. No elevator. Dinner at 5:00 or 7:30; check in by 6:30.',
  [('Official site','https://satoyama-jujo.com/en/'),('Michelin Guide','https://guide.michelin.com/ch/it/hotels-stays/niigata-prefecture/satoyama-jujo-7822'),("World's 50 Best Discovery",'https://www.theworlds50best.com/discovery/Establishments/Japan/Minami-uonuma-shi/Satoyama-Jujo.html')]),
 ('takashimaya','niigata','Koshi no yado Takashimaya (Iwamuro Onsen)',[37.737,138.829],'Historic onsen ryokan near Niigata city',
  'A traditional inn in the Iwamuro hot-spring town, about 40 minutes from Niigata city. Known for its breakfast (its homemade miso-marinated salmon placed in a Rakuten breakfast contest).',
  'Tabelog lists it at about ¥20,000–30,000.',
  'Only fits the Niigata city version of the plan. Guest rating about 9.2, but from few reviews.',
  [('Rakuten Travel','https://travel.rakuten.com/usa/en-us/hotel_info_item/cnt_japan/sub_niigata_prefecture/cty_niigata_city/10123456794901/'),('LIVE JAPAN: Niigata onsen ryokan','https://livejapan.com/en/in-tohoku/in-pref-niigata/in-niigata_sado/article-a3000274')]),

 ('crosskyoto','orix','CROSS Hotel Kyoto (ORIX)',[35.007,135.770],'City hotel',
  'Central Kyoto hotel from ORIX. A nice hotel rather than a standout stay.',
  'Check ORIX site.', '',
  [('ORIX Hotels &amp; Resorts','https://www.orixhotelsandresorts.com/en/')]),
 ('toho','orix','Onyado Toho, Aizu Higashiyama Onsen (ORIX)',[37.477,139.958],'Onsen ryokan',
  'Fits village option 3 (Aizu &amp; Ouchi-juku). Outdoor hot spring with views and a buffet of local dishes.',
  'Check ORIX site.', '',
  [('ORIX Hotels &amp; Resorts','https://www.orixhotelsandresorts.com/en/')]),
 ('yamanoha','orix','Yamanoha, Unazuki Onsen (ORIX)',[36.815,137.585],'Onsen ryokan in the Kurobe Gorge',
  'Could be added to village option 1 (Hokuriku), since Toyama is on the way.',
  'Check ORIX site.', '',
  [('ORIX Hotels &amp; Resorts','https://www.orixhotelsandresorts.com/en/')]),
]

regcolor = {r[0]: r[3] for r in REGIONS}
regnum = {r[0]: str(i+1) for i, r in enumerate(REGIONS)}

out = []
for rid, title, intro, color, fit in REGIONS:
    out.append(f'  <div class="section-city" id="{rid}"><h2><span class="lg-pin" style="background:{color}">{regnum[rid]}</span> {title}</h2><span class="stay">{fit}</span></div>')
    out.append(f'  <p>{intro}</p>')
    out.append('  <div class="grid">')
    for k, r, name, ll, typ, what, price, watch, links in S:
        if r != rid: continue
        L = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{l}</a>' for l, u in links)
        out.append(f'''    <article class="card stay-card" id="s-{k}">
      <label class="shortlist"><input type="checkbox" id="sl-{k}"> Shortlist</label>
      <h3>{E(name)}</h3>
      <div class="meta">{typ}</div>
      <p>{what}</p>
      <p class="price"><b>Price:</b> {price}</p>''' + (f'\n      <p class="watch"><b>Watch out:</b> {watch}</p>' if watch else '') + f'''
      <p class="links">{L}</p>
    </article>''')
    out.append('  </div>')

pins = [{'n': regnum[r], 'color': regcolor[r], 'name': name, 'll': ll, 'sub': typ.replace('&amp;','&'), 'note': f'<a href="#s-{k}">Details</a>'} for k, r, name, ll, typ, *_ in S if ll]
mapjs = "\n  // ---------------------------------------------------------------- Standout stays (pins colored by region; positions approximate)\n  'stays': {\n    pins: " + json.dumps(pins, ensure_ascii=False) + "\n  },\n"

legend = ''.join(f'<span><i class="lg-pin" style="background:{c}"></i>{regnum[r]} · {t}</span>' for r, t, _, c, _ in REGIONS)
toc = ' · '.join(f'<a href="#{r}">{t}</a>' for r, t, *_ in REGIONS)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Newsreader:opsz,wght@6..72,400;6..72,500&display=swap">
  <title>Standout stays · Japan 2027</title>
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
<header class="site">
  <div class="wrap">
    <a class="brand" href="./">Japan <span>2027</span></a>
    <nav class="main">
      <a href="./">Overview</a>
      <a class="lead" href="itineraries/alps-kyoto-11.html" title="Lead plan">Alps &amp; Kyoto</a>
      <a href="itineraries/niigata-alps-kyoto-11.html">Niigata, Alps &amp; Kyoto</a>
      <a href="itineraries/tokyo-sendai-10.html">Tokyo &amp; Sendai</a>
      <a href="itineraries/alps-villages-10.html">Alps &amp; Kiso villages</a>
      <a href="village-options.html">Village options</a>
      <a href="stays.html" aria-current="page">Stays</a>
      <a href="planning.html">Planning</a>
    </nav>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <div class="eyebrow">Research · nothing booked</div>
    <h1>Standout stays</h1>
    <p class="lede">Ryokan, townhouses and small inns worth a look for each stop, with what we found on price and the catches. Tick <b>Shortlist</b> on the ones you like; ticks are saved in your own browser only.</p>
    <p style="color:var(--muted);font-size:.9rem;margin:6px 0 0">Prices are rough, from booking sites in December 2026, and often unclear about per person vs per room. Ryokan usually price <b>per person, with dinner and breakfast</b>, and onsen towns add a bathing tax of about ¥150 per person per night. Check real rates with our dates on IKYU or each inn's own site. Rough conversion: ¥150 ≈ $1.</p>
    <p style="margin:12px 0 0">{toc}</p>
  </section>

  <div class="map-box">
    <div data-map="stays" role="img" aria-label="Map of the stays, colored by region"></div>
    <div class="map-legend">{legend}</div>
  </div>
  <p style="color:var(--muted);font-size:.85rem;margin:4px 0 0">Pin positions are approximate. Click a pin to jump to its details.</p>

  <div class="shortlist-box note" id="my-shortlist" hidden>
    <strong>My shortlist</strong>
    <ul></ul>
  </div>

{chr(10).join(out)}
</main>

<footer class="site">
  <div class="wrap">Research notes, not recommendations from the inns. Confirm prices, rooms for 6 and dates before booking. · <a href="planning.html">Booking timeline →</a></div>
</footer>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>
<script src="js/maps-data.js"></script>
<script src="js/route-map.js"></script>
<script src="js/shortlist.js"></script>
</body>
</html>
'''
(ROOT / 'stays.html').write_text(page)
m = (ROOT / 'js/maps-data.js').read_text()
m = re.sub(r",?\s*\n  // -+ Standout stays.*?\n  },\n", '', m, flags=re.S)
i = m.rstrip().rfind('};')
m = m[:i].rstrip() + ',\n' + mapjs + '};\n'
(ROOT / 'js/maps-data.js').write_text(m)
print(len(S), 'stays')
