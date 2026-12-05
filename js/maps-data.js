// Map definitions for each itinerary. Coordinates are approximate and lines roughly follow the rail routes.
window.TRIP_MAPS = {

  // ---------------------------------------------------------------- Alps, Kyoto & Islands
  'alps-islands': {
    pins: [
      { n: '1', name: 'Tokyo', ll: [35.681, 139.767], sub: '2 nights + 1 at the end', days: [1, 2, 10, 11], note: 'Start and finish. Fly in and out of Haneda.' },
      { n: '2', name: 'Takayama', ll: [36.146, 137.252], sub: '2 nights · ryokan', days: [3, 4], note: 'Sake breweries, morning markets, hot-spring ryokan.' },
      { n: '3', name: 'Kyoto', ll: [34.985, 135.758], sub: '3 nights', days: [5, 6, 7], note: 'Fushimi Inari, Kinkaku-ji, Kurama–Kibune hike.' },
      { n: '4', name: 'Miyajima', ll: [34.296, 132.320], sub: '1 night · ryokan', days: [8, 9], note: 'Floating torii, Mt Misen hike.' },
      { n: '5', name: 'Osaka', ll: [34.666, 135.501], sub: '1 night', days: [9], note: 'Shinsekai, Ura-Namba, Dotonbori.' }
    ],
    dots: [
      { name: 'Shirakawa-go', ll: [36.257, 136.906], day: 4, note: 'Thatched-roof UNESCO village · bus from Takayama' },
      { name: 'Amanohashidate (Miyazu)', ll: [35.570, 135.190], day: 7, note: 'Viewpoint and biking the sandbar' },
      { name: 'Ine', ll: [35.676, 135.288], day: 7, note: 'Fishing village of boathouses' },
      { name: 'Kurama & Kibune', ll: [35.117, 135.771], day: 6, note: 'Mountain hike between temple and shrine' },
      { name: 'Hiroshima', ll: [34.397, 132.475], day: 8, note: 'Peace Memorial Park & Museum' },
      { name: 'Nikko (optional)', ll: [36.750, 139.599], kind: 'optional', note: 'Optional swap / add-on day trip' }
    ],
    lines: [
      { style: 'route', pts: [[35.681, 139.767], [36.701, 137.213], [36.146, 137.252], [35.170, 136.881], [34.985, 135.758], [34.397, 132.475], [34.296, 132.320], [34.397, 132.475], [34.733, 135.500], [34.666, 135.501]] },
      { style: 'return', pts: [[34.733, 135.500], [35.170, 136.881], [34.975, 138.389], [35.681, 139.767]] },
      { style: 'trip', pts: [[36.146, 137.252], [36.257, 136.906]] },
      { style: 'trip', pts: [[34.985, 135.758], [35.570, 135.190], [35.676, 135.288]] },
      { style: 'trip', pts: [[34.985, 135.758], [35.117, 135.771]] }
    ]
  },

  // ---------------------------------------------------------------- Tokyo, Sendai & Yamagata
  'tokyo-sendai': {
    pins: [
      { n: '1', name: 'Tokyo', ll: [35.681, 139.767], sub: '3 nights + 3 at the end', days: [1, 2, 3, 8, 9, 10], note: 'Old and local neighborhoods; fly in and out of Haneda.' },
      { n: '2', name: 'Sendai', ll: [38.260, 140.882], sub: '2 nights', days: [4, 5], note: 'Gyutan, Zuihoden, Aoba Castle ruins, Kokubuncho.' },
      { n: '3', name: 'Ginzan Onsen', ll: [38.570, 140.530], sub: '1 night · ryokan', days: [6, 7], note: 'Taisho-era hot-spring village.' }
    ],
    dots: [
      { name: 'Matsushima', ll: [38.370, 141.062], day: 5, note: 'Bay cruise, Godaido, Zuiganji, Kanrantei' },
      { name: 'Yamadera', ll: [38.312, 140.437], day: 6, note: 'Mountain temple, 1,015 steps' },
      { name: 'Kawagoe (option)', ll: [35.925, 139.486], kind: 'optional', note: 'Edo-style warehouse town · Day 9 option' }
    ],
    lines: [
      { style: 'route', pts: [[35.681, 139.767], [36.559, 139.898], [37.398, 140.388], [37.754, 140.459], [38.260, 140.882]] },
      { style: 'route', pts: [[38.260, 140.882], [38.312, 140.437], [38.268, 140.354], [38.594, 140.372], [38.570, 140.530]] },
      { style: 'return', pts: [[38.570, 140.530], [38.594, 140.372], [38.248, 140.328], [37.754, 140.459], [37.398, 140.388], [36.559, 139.898], [35.681, 139.767]] },
      { style: 'trip', pts: [[38.260, 140.882], [38.370, 141.062]] }
    ]
  },

  // ---------------------------------------------------------------- Alps & Kiso Valley villages
  'alps-villages': {
    pins: [
      { n: '1', name: 'Tokyo', ll: [35.681, 139.767], sub: '3 nights + 1 near Haneda', days: [1, 2, 3, 9, 10], note: 'Fly in and out of Haneda.' },
      { n: '2', name: 'Matsumoto', ll: [36.238, 137.969], sub: '1 night', days: [4], note: 'Black castle, old town, soba.' },
      { n: '3', name: 'Kamikōchi', ll: [36.251, 137.637], sub: '2 nights', days: [5, 6], note: 'Alpine valley walks under the Hotaka peaks. Opens mid-April.' },
      { n: '4', name: 'Magome', ll: [35.527, 137.566], sub: '1 night', days: [7], note: 'Stone-paved post town on the old Nakasendo road.' },
      { n: '5', name: 'Tsumago', ll: [35.577, 137.594], sub: '1 night · minshuku', days: [8], note: 'Best-preserved Edo-era post town.' }
    ],
    dots: [
      { name: 'Narai-juku (swap)', ll: [35.967, 137.811], kind: 'optional', note: 'Quieter Kiso post town; swap for Magome–Tsumago' },
      { name: 'Takayama (swap)', ll: [36.146, 137.252], kind: 'optional', note: 'Merchant town and sake; swap for Matsumoto' },
      { name: 'Fuji Five Lakes (swap)', ll: [35.501, 138.801], kind: 'optional', note: 'Chureito Pagoda and Fuji; swap for the Alps leg' }
    ],
    lines: [
      { style: 'route', pts: [[35.681, 139.767], [35.667, 138.569], [36.115, 137.953], [36.238, 137.969], [36.200, 137.860], [36.251, 137.637]] },
      { style: 'route', pts: [[36.251, 137.637], [36.200, 137.860], [36.238, 137.969], [36.115, 137.953], [35.489, 137.498], [35.527, 137.566]] },
      { style: 'walk', pts: [[35.527, 137.566], [35.545, 137.580], [35.577, 137.594]] },
      { style: 'return', pts: [[35.577, 137.594], [35.589, 137.612], [35.170, 136.881], [34.975, 138.389], [35.681, 139.767]] }
    ]
  },

  // ---------------------------------------------------------------- Quieter village options (no route, one color per option)
  'village-options': {
    pins: [
      { n: '1', color: '#c2410c', name: 'Kanazawa', ll: [36.578, 136.648], sub: 'Option 1', note: 'Gardens, teahouses, seafood' },
      { n: '1', color: '#c2410c', name: 'Gokayama', ll: [36.412, 136.928], sub: 'Option 1', note: 'Quieter thatched villages' },
      { n: '1', color: '#c2410c', name: 'Hida Furukawa', ll: [36.238, 137.186], sub: 'Option 1', note: 'Canal town with sake breweries' },
      { n: '2', color: '#7c3aed', name: 'Obuse', ll: [36.697, 138.315], sub: 'Option 2', note: 'Chestnuts and Hokusai' },
      { n: '2', color: '#7c3aed', name: 'Shibu Onsen', ll: [36.735, 138.430], sub: 'Option 2', note: 'Nine public baths, snow monkeys nearby' },
      { n: '3', color: '#0e7490', name: 'Aizu-Wakamatsu', ll: [37.488, 139.930], sub: 'Option 3', note: 'Tsuruga Castle, sake, ramen' },
      { n: '3', color: '#0e7490', name: 'Ouchi-juku', ll: [37.335, 139.861], sub: 'Option 3', note: 'Thatched Edo post town' },
      { n: '4', color: '#166534', name: 'Sendai & Matsushima', ll: [38.260, 140.882], sub: 'Option 4', note: 'See the Tokyo, Sendai & Yamagata itinerary' },
      { n: '4', color: '#166534', name: 'Ginzan Onsen', ll: [38.570, 140.530], sub: 'Option 4', note: 'Taisho-era ryokan village' }
    ],
    dots: [{ name: 'Tokyo', ll: [35.681, 139.767], note: 'Start and finish (Haneda)' }]
  }
};
