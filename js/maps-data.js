// Map definitions for each itinerary. Coordinates are approximate and lines roughly follow the rail routes.
window.TRIP_MAPS = {

  // ---------------------------------------------------------------- Alps, Kyoto & the Japan Sea
  'alps-kyoto': {
    pins: [
      { n: '1', name: 'Tokyo', ll: [35.681, 139.767], sub: '2 nights + 2 at the end', days: [1, 2, 9, 10, 11], note: 'Start and finish. Fly in and out of Haneda.' },
      { n: '2', name: 'Takayama', ll: [36.146, 137.252], sub: '2 nights · ryokan', days: [3, 4], note: 'Sake breweries, morning markets, hot-spring ryokan.' },
      { n: '3', name: 'Kyoto', ll: [34.985, 135.758], sub: '4 nights', days: [5, 6, 7, 8], note: 'Fushimi Inari, Kinkaku-ji, Kurama–Kibune hike, day trips to Miyazu and Nara.' }
    ],
    dots: [
      { name: 'Shirakawa-go', ll: [36.257, 136.906], day: 4, note: 'Thatched-roof UNESCO village · bus from Takayama' },
      { name: 'Kurama & Kibune', ll: [35.117, 135.771], day: 6, note: 'Mountain hike between temple and shrine' },
      { name: 'Amanohashidate (Miyazu)', ll: [35.570, 135.190], day: 7, note: 'Viewpoint and biking the sandbar' },
      { name: 'Ine', ll: [35.676, 135.288], day: 7, note: 'Fishing village of boathouses' },
      { name: 'Nara', ll: [34.685, 135.840], day: 8, note: 'Kasuga Taisha, primeval forest, Naramachi' },
      { name: 'Uji', ll: [34.889, 135.808], day: 8, note: 'Byodo-in and matcha, on the way back from Nara' },
      { name: 'Nikko (option)', ll: [36.750, 139.599], kind: 'optional', note: 'Day 10 option: Toshogu Shrine and waterfalls' }
    ],
    lines: [
      { style: 'route', pts: [[35.681, 139.767], [36.701, 137.213], [36.146, 137.252], [35.170, 136.881], [34.985, 135.758]] },
      { style: 'return', pts: [[34.985, 135.758], [35.170, 136.881], [34.975, 138.389], [35.681, 139.767]] },
      { style: 'trip', pts: [[36.146, 137.252], [36.257, 136.906]] },
      { style: 'trip', pts: [[34.985, 135.758], [35.570, 135.190], [35.676, 135.288]] },
      { style: 'trip', pts: [[34.985, 135.758], [35.117, 135.771]] },
      { style: 'trip', pts: [[34.985, 135.758], [34.685, 135.840], [34.889, 135.808], [34.985, 135.758]] }
    ]
  },

  // ---------------------------------------------------------------- Snow Country (Niigata), Alps & Kyoto
  'niigata-kyoto': {
    pins: [
      { n: '1', name: 'Tokyo', ll: [35.681, 139.767], sub: '2 nights + 2 at the end', days: [1, 2, 9, 10, 11], note: 'Start and finish. Fly in and out of Haneda.' },
      { n: '2', name: 'Minami-uonuma (Satoyama Jujo)', ll: [37.135, 138.915], sub: '1 night', days: [3], note: 'Snow-country design hotel, onsen and SANABURI dinner.' },
      { n: '3', name: 'Takayama', ll: [36.146, 137.252], sub: '2 nights · ryokan', days: [4, 5], note: 'Sake breweries, morning markets, festival morning on Day 6.' },
      { n: '4', name: 'Kyoto', ll: [34.985, 135.758], sub: '3 nights', days: [6, 7, 8], note: 'Fushimi Inari, Kurama–Kibune hike, Miyazu day, Nara on the way out.' }
    ],
    dots: [
      { name: 'Kiyotsu Gorge Tunnel', ll: [36.937, 138.672], day: 3, note: 'Mirror-pool art tunnel in a gorge' },
      { name: 'Uonuma no Sato (Hakkaisan)', ll: [37.085, 138.893], day: 3, note: 'Snow-cellar sake, cafeteria lunch' },
      { name: 'Shirakawa-go', ll: [36.257, 136.906], day: 5, note: 'Thatched-roof UNESCO village · bus from Takayama' },
      { name: 'Kurama & Kibune', ll: [35.117, 135.771], day: 7, note: 'Mountain hike between temple and shrine' },
      { name: 'Amanohashidate (Miyazu)', ll: [35.570, 135.190], day: 8, note: 'Viewpoint and biking the sandbar' },
      { name: 'Ine', ll: [35.676, 135.288], day: 8, note: 'Fishing village of boathouses' },
      { name: 'Nara', ll: [34.685, 135.840], day: 9, note: 'Kasuga Taisha and Naramachi, on the way back to Tokyo' },
      { name: 'Nikko (option)', ll: [36.750, 139.599], kind: 'optional', note: 'Day 10 option: Toshogu Shrine and waterfalls' }
    ],
    lines: [
      { style: 'route', pts: [[35.681, 139.767], [36.322, 139.012], [36.936, 138.808], [37.135, 138.915]] },
      { style: 'route', pts: [[37.135, 138.915], [37.168, 138.923], [36.936, 138.808], [36.322, 139.012], [36.643, 138.189], [37.101, 138.249], [36.701, 137.213], [36.146, 137.252], [35.170, 136.881], [34.985, 135.758]] },
      { style: 'return', pts: [[34.985, 135.758], [35.170, 136.881], [34.975, 138.389], [35.681, 139.767]] },
      { style: 'trip', pts: [[36.936, 138.808], [36.937, 138.672], [37.085, 138.893], [37.135, 138.915]] },
      { style: 'trip', pts: [[36.146, 137.252], [36.257, 136.906]] },
      { style: 'trip', pts: [[34.985, 135.758], [35.570, 135.190], [35.676, 135.288]] },
      { style: 'trip', pts: [[34.985, 135.758], [35.117, 135.771]] },
      { style: 'trip', pts: [[34.985, 135.758], [34.685, 135.840]] }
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
      { n: '1', color: '#b23a0e', name: 'Kanazawa', ll: [36.578, 136.648], sub: 'Option 1', note: 'Gardens, teahouses, seafood' },
      { n: '1', color: '#b23a0e', name: 'Gokayama', ll: [36.412, 136.928], sub: 'Option 1', note: 'Quieter thatched villages' },
      { n: '1', color: '#b23a0e', name: 'Hida Furukawa', ll: [36.238, 137.186], sub: 'Option 1', note: 'Canal town with sake breweries' },
      { n: '2', color: '#a16207', name: 'Obuse', ll: [36.697, 138.315], sub: 'Option 2', note: 'Chestnuts and Hokusai' },
      { n: '2', color: '#a16207', name: 'Shibu Onsen', ll: [36.735, 138.430], sub: 'Option 2', note: 'Nine public baths, snow monkeys nearby' },
      { n: '3', color: '#0e7490', name: 'Aizu-Wakamatsu', ll: [37.488, 139.930], sub: 'Option 3', note: 'Tsuruga Castle, sake, ramen' },
      { n: '3', color: '#0e7490', name: 'Ouchi-juku', ll: [37.335, 139.861], sub: 'Option 3', note: 'Thatched Edo post town' },
      { n: '4', color: '#166534', name: 'Sendai & Matsushima', ll: [38.260, 140.882], sub: 'Option 4', note: 'See the Tokyo, Sendai & Yamagata itinerary' },
      { n: '4', color: '#166534', name: 'Ginzan Onsen', ll: [38.570, 140.530], sub: 'Option 4', note: 'Taisho-era ryokan village' }
    ],
    dots: [{ name: 'Tokyo', ll: [35.681, 139.767], note: 'Start and finish (Haneda)' }]
  },

  // ---------------------------------------------------------------- Standout stays (pins colored by region; positions approximate)
  'stays': {
    pins: [{"n": "1", "color": "#b23a0e", "name": "Hanaougi Bettei Iiyama", "ll": [36.14, 137.268], "sub": "Boutique onsen ryokan · 15 rooms · adults only", "note": "<a href=\"#s-iiyama\">Details</a>"}, {"n": "1", "color": "#b23a0e", "name": "Hidatei Hanaougi", "ll": [36.138, 137.265], "sub": "Onsen ryokan · English-speaking staff", "note": "<a href=\"#s-hanaougi\">Details</a>"}, {"n": "1", "color": "#b23a0e", "name": "The Machiya Hotel Takayama", "ll": [36.142, 137.259], "sub": "Restored townhouse hotel · 14 rooms + a private house", "note": "<a href=\"#s-machiyatakayama\">Details</a>"}, {"n": "1", "color": "#b23a0e", "name": "iori ichinomachi (Hida Furukawa)", "ll": [36.238, 137.186], "sub": "Restored townhouses in a canal town", "note": "<a href=\"#s-iori\">Details</a>"}, {"n": "2", "color": "#9a3412", "name": "Yukimurasaki", "ll": [36.276, 137.574], "sub": "14 rooms, each with its own open-air bath", "note": "<a href=\"#s-yukimurasaki\">Details</a>"}, {"n": "2", "color": "#9a3412", "name": "Onyado Hisui (Fukuji Onsen)", "ll": [36.245, 137.537], "sub": "Traditional ryokan with private bathhouses", "note": "<a href=\"#s-hisui\">Details</a>"}, {"n": "2", "color": "#9a3412", "name": "Ryokan Gizan (Shin-Hirayu)", "ll": [36.212, 137.533], "sub": "Small inn · 4 private outdoor baths", "note": "<a href=\"#s-gizan\">Details</a>"}, {"n": "3", "color": "#a16207", "name": "Whole machiya townhouse for 6", "ll": [35.0, 135.762], "sub": "Private rental · 3 bedrooms", "note": "<a href=\"#s-machiyakyoto\">Details</a>"}, {"n": "3", "color": "#a16207", "name": "Hoshinoya Kyoto", "ll": [35.013, 135.667], "sub": "25-room riverside ryokan · arrive by boat", "note": "<a href=\"#s-hoshinoyakyoto\">Details</a>"}, {"n": "3", "color": "#a16207", "name": "Tawaraya or Hiiragiya", "ll": [35.0106, 135.765], "sub": "Historic ryokan, across the street from each other", "note": "<a href=\"#s-tawaraya\">Details</a>"}, {"n": "4", "color": "#0e7490", "name": "Funaya Tatsuki (Ine)", "ll": [35.676, 135.288], "sub": "Whole boathouse over the water · up to 6", "note": "<a href=\"#s-tatsuki\">Details</a>"}, {"n": "4", "color": "#0e7490", "name": "Monjusou", "ll": [35.557, 135.19], "sub": "Onsen inn founded in 1690", "note": "<a href=\"#s-monjusou\">Details</a>"}, {"n": "4", "color": "#0e7490", "name": "Genmyoan", "ll": [35.588, 135.184], "sub": "Hilltop ryokan with sandbar views", "note": "<a href=\"#s-genmyoan\">Details</a>"}, {"n": "6", "color": "#1e40af", "name": "Hoshinoya Tokyo", "ll": [35.687, 139.765], "sub": "Ryokan in a tower · rooftop onsen", "note": "<a href=\"#s-hoshinoyatokyo\">Details</a>"}, {"n": "7", "color": "#166534", "name": "Matsumoto Honbako / Matsumoto Jujo", "ll": [36.258, 137.991], "sub": "Restored 17th-century inn · Asama Onsen", "note": "<a href=\"#s-honbako\">Details</a>"}, {"n": "7", "color": "#166534", "name": "BYAKU Narai", "ll": [35.967, 137.811], "sub": "16 rooms in a 1793 sake brewery · Michelin Key", "note": "<a href=\"#s-byaku\">Details</a>"}, {"n": "7", "color": "#166534", "name": "Awanoyu (Shirahone Onsen)", "ll": [36.142, 137.639], "sub": "Mountain inn from 1912 · milky-white hot spring", "note": "<a href=\"#s-awanoyu\">Details</a>"}, {"n": "5", "color": "#0f766e", "name": "Satoyama Jujo (Minami-uonuma)", "ll": [37.135, 138.915], "sub": "Design hotel in an old snow-country farmhouse · 13 rooms", "note": "<a href=\"#s-satoyamajujo\">Details</a>"}, {"n": "5", "color": "#0f766e", "name": "Koshi no yado Takashimaya (Iwamuro Onsen)", "ll": [37.737, 138.829], "sub": "Historic onsen ryokan near Niigata city", "note": "<a href=\"#s-takashimaya\">Details</a>"}, {"n": "8", "color": "#6b7280", "name": "CROSS Hotel Kyoto (ORIX)", "ll": [35.007, 135.77], "sub": "City hotel", "note": "<a href=\"#s-crosskyoto\">Details</a>"}, {"n": "8", "color": "#6b7280", "name": "Onyado Toho, Aizu Higashiyama Onsen (ORIX)", "ll": [37.477, 139.958], "sub": "Onsen ryokan", "note": "<a href=\"#s-toho\">Details</a>"}, {"n": "8", "color": "#6b7280", "name": "Yamanoha, Unazuki Onsen (ORIX)", "ll": [36.815, 137.585], "sub": "Onsen ryokan in the Kurobe Gorge", "note": "<a href=\"#s-yamanoha\">Details</a>"}]
  },
};
