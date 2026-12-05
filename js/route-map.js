// Route map for the "Alps, Kyoto & Islands" itinerary (Leaflet).
// Usage: <div id="route-map" data-link-base="itineraries/alps-islands-11.html"></div>
(function () {
  var el = document.getElementById('route-map');
  if (!el || !window.L) return;
  var base = el.getAttribute('data-link-base') || '';

  // Overnight stops, in travel order. "days" link to the day cards on the itinerary page.
  var stays = [
    { n: '1', name: 'Tokyo', ll: [35.681, 139.767], nights: '2 nights + 1 at the end', days: [1, 2, 10, 11], note: 'Start and finish. Fly in and out of Haneda.' },
    { n: '2', name: 'Takayama', ll: [36.146, 137.252], nights: '2 nights · ryokan', days: [3, 4], note: 'Sake breweries, morning markets, hot-spring ryokan.' },
    { n: '3', name: 'Kyoto', ll: [34.985, 135.758], nights: '3 nights', days: [5, 6, 7], note: 'Fushimi Inari, Kinkaku-ji, Kurama–Kibune hike.' },
    { n: '4', name: 'Miyajima', ll: [34.296, 132.320], nights: '1 night · ryokan', days: [8, 9], note: 'Floating torii, Mt Misen hike. Hiroshima Peace Park on the way.' },
    { n: '5', name: 'Osaka', ll: [34.666, 135.501], nights: '1 night', days: [9], note: 'Shinsekai, Ura-Namba, Dotonbori.' }
  ];

  // Day trips and stops along the way.
  var trips = [
    { name: 'Shirakawa-go', ll: [36.257, 136.906], day: 4, note: 'Thatched-roof UNESCO village · bus from Takayama' },
    { name: 'Amanohashidate (Miyazu)', ll: [35.570, 135.190], day: 7, note: 'Viewpoint and biking the sandbar · train from Kyoto' },
    { name: 'Ine', ll: [35.676, 135.288], day: 7, note: 'Fishing village of boathouses' },
    { name: 'Kurama & Kibune', ll: [35.117, 135.771], day: 6, note: 'Mountain hike between temple and shrine' },
    { name: 'Hiroshima', ll: [34.397, 132.475], day: 8, note: 'Peace Memorial Park & Museum' }
  ];
  var optional = [
    { name: 'Nikko (optional)', ll: [36.750, 139.599], note: 'Optional swap / add-on day trip' }
  ];

  // Main travel line, roughly following the rail routes.
  var route = [
    [35.681, 139.767],              // Tokyo
    [36.701, 137.213],              // Toyama (Hokuriku Shinkansen)
    [36.146, 137.252],              // Takayama
    [35.170, 136.881],              // Nagoya (Hida limited express)
    [34.985, 135.758],              // Kyoto
    [34.397, 132.475],              // Hiroshima
    [34.296, 132.320],              // Miyajima
    [34.397, 132.475],              // back via Hiroshima
    [34.733, 135.500],              // Shin-Osaka
    [34.666, 135.501]               // Osaka (Namba)
  ];
  var returnLeg = [[34.733, 135.500], [35.170, 136.881], [34.975, 138.389], [35.681, 139.767]]; // Shin-Osaka → Nagoya → Shizuoka → Tokyo

  var map = L.map(el, { scrollWheelZoom: false });
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    maxZoom: 19
  }).addTo(map);

  var accent = '#c2410c';
  L.polyline(route, { color: accent, weight: 4, opacity: 0.85 }).addTo(map);
  L.polyline(returnLeg, { color: '#1e40af', weight: 4, opacity: 0.7, dashArray: '2 8', lineCap: 'round' }).addTo(map);

  function dayLinks(days) {
    return days.map(function (d) { return '<a href="' + base + '#day-' + d + '">Day ' + d + '</a>'; }).join(' · ');
  }

  stays.forEach(function (s) {
    var icon = L.divIcon({ className: 'map-pin', html: '<span>' + s.n + '</span>', iconSize: [30, 30], iconAnchor: [15, 15] });
    L.marker(s.ll, { icon: icon, title: s.name }).addTo(map)
      .bindPopup('<b>' + s.name + '</b><br><small>' + s.nights + '</small><br>' + s.note + '<br>' + dayLinks(s.days));
  });

  trips.forEach(function (t) {
    L.circleMarker(t.ll, { radius: 7, color: '#fff', weight: 2, fillColor: '#166534', fillOpacity: 1 }).addTo(map)
      .bindPopup('<b>' + t.name + '</b><br>' + t.note + '<br>' + dayLinks([t.day]));
  });

  optional.forEach(function (o) {
    L.circleMarker(o.ll, { radius: 7, color: '#6b7280', weight: 2, dashArray: '3 3', fillColor: '#fff', fillOpacity: 1 }).addTo(map)
      .bindPopup('<b>' + o.name + '</b><br>' + o.note);
  });

  // Dashed links from bases to day trips.
  [[[36.146, 137.252], [36.257, 136.906]], [[34.985, 135.758], [35.570, 135.190], [35.676, 135.288]], [[34.985, 135.758], [35.117, 135.771]]]
    .forEach(function (line) { L.polyline(line, { color: '#166534', weight: 2.5, dashArray: '6 6' }).addTo(map); });

  map.fitBounds(L.latLngBounds(route.concat([[35.676, 135.288], [36.75, 139.599]])), { padding: [24, 24] });
})();
