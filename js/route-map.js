// Draws route maps with Leaflet. Every element with data-map="<name>" gets the map
// defined in window.TRIP_MAPS[<name>] (see js/maps-data.js).
//
// Map definition:
//   pins:  numbered overnight stops  {n, name, ll:[lat,lng], sub, note, days:[1,2], color?}
//   dots:  day trips / options       {name, ll, note, day?, kind:'trip'|'optional'}
//   lines: polylines                 {pts:[[lat,lng],...], style:'route'|'return'|'trip'|'walk'}
//   extra: extra points to include when fitting the view
(function () {
  if (!window.L || !window.TRIP_MAPS) return;

  var STYLES = {
    route:  { color: '#c2410c', weight: 4, opacity: 0.85 },
    return: { color: '#1e40af', weight: 4, opacity: 0.7, dashArray: '2 8', lineCap: 'round' },
    trip:   { color: '#166534', weight: 2.5, dashArray: '6 6' },
    walk:   { color: '#166534', weight: 4, dashArray: '1 7', lineCap: 'round' }
  };

  document.querySelectorAll('[data-map]').forEach(function (el) {
    var def = window.TRIP_MAPS[el.getAttribute('data-map')];
    if (!def) return;
    var base = el.getAttribute('data-link-base') || '';
    var map = L.map(el, { scrollWheelZoom: false });
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
      maxZoom: 19
    }).addTo(map);

    var bounds = [];
    function dayLinks(days) {
      if (!days || !days.length) return '';
      return '<br>' + days.map(function (d) { return '<a href="' + base + '#day-' + d + '">Day ' + d + '</a>'; }).join(' · ');
    }

    (def.lines || []).forEach(function (l) {
      L.polyline(l.pts, STYLES[l.style] || STYLES.route).addTo(map);
      bounds = bounds.concat(l.pts);
    });

    (def.dots || []).forEach(function (d) {
      var opt = d.kind === 'optional';
      L.circleMarker(d.ll, opt
        ? { radius: 7, color: '#6b7280', weight: 2, dashArray: '3 3', fillColor: '#fff', fillOpacity: 1 }
        : { radius: 7, color: '#fff', weight: 2, fillColor: '#166534', fillOpacity: 1 }
      ).addTo(map).bindPopup('<b>' + d.name + '</b><br>' + (d.note || '') + dayLinks(d.day ? [d.day] : d.days));
      bounds.push(d.ll);
    });

    (def.pins || []).forEach(function (p) {
      var style = p.color ? ' style="background:' + p.color + '"' : '';
      var icon = L.divIcon({ className: 'map-pin', html: '<span' + style + '>' + p.n + '</span>', iconSize: [30, 30], iconAnchor: [15, 15] });
      L.marker(p.ll, { icon: icon, title: p.name }).addTo(map)
        .bindPopup('<b>' + p.name + '</b>' + (p.sub ? '<br><small>' + p.sub + '</small>' : '') + (p.note ? '<br>' + p.note : '') + dayLinks(p.days));
      bounds.push(p.ll);
    });

    map.fitBounds(L.latLngBounds(bounds.concat(def.extra || [])), { padding: [24, 24] });
  });
})();
