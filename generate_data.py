import json
import time
import urllib.request
import urllib.parse
from urllib.error import URLError

data = [
    # North America
    {"name": "Pacific Spaceport Complex - Alaska", "description": "Northernmost U.S. orbital launch site", "type": "orbital"},
    {"name": "Launch Site One", "description": "Exclusive use Blue Origin launch site", "type": "suborbital", "search_term": "Corn Ranch, Texas"},
    {"name": "Paso Robles", "description": "Proposed suborbital site", "type": "proposed", "search_term": "Paso Robles Airport, California"},
    {"name": "Vandenberg Space Force Base", "description": "Second most active U.S. launch site, mainly to support polar missions", "type": "orbital"},
    {"name": "Nevada Test and Training Range", "description": "Missile test site", "type": "ballistic"},
    {"name": "Mojave Air and Space Port", "description": "Commercial launch site, at airport, inland, first airborne orbital launch in 2021", "type": "orbital"},
    {"name": "Spaceport America", "description": "Commercial suborbital site, inland, 10+ suborbital launches to date", "type": "suborbital"},
    {"name": "White Sands Missile Range", "description": "U.S. Army missile test site", "type": "ballistic"},
    {"name": "Colorado Air and Space Port", "description": "Commercial suborbital site, at airport, inland, no launches to date", "type": "suborbital"},
    {"name": "Midland International Air and Space Port", "description": "Texas's first suborbital commercial launch site", "type": "suborbital"},
    {"name": "Oklahoma Air and Space Port", "description": "Commercial suborbital site, at airport, inland, no launches to date", "type": "suborbital"},
    {"name": "Starbase", "description": "Exclusive use SpaceX launch site in Boca Chica", "type": "orbital", "search_term": "SpaceX South Texas launch site"},
    {"name": "Houston Spaceport", "description": "Commercial suborbital site, at airport, near NASA Johnson Space Center", "type": "suborbital"},
    {"name": "McGregor Site", "description": "Exclusive use SpaceX test site", "type": "suborbital", "search_term": "SpaceX McGregor, Texas"},
    {"name": "Huntsville International Air and Space Port", "description": "Reentry site for Dream Chaser", "type": "proposed", "search_term": "Huntsville International Airport"},
    {"name": "Homestead ARB", "description": "Proposed site near Miami", "type": "proposed", "search_term": "Homestead Air Reserve Base"},
    {"name": "Spaceport Camden", "description": "Georgia's new launch site", "type": "proposed", "search_term": "Camden County, Georgia"},
    {"name": "Kennedy Space Center", "description": "Main site for U.S. human spaceflight missions", "type": "orbital"},
    {"name": "Cape Canaveral Space Force Station", "description": "Highest number of commercial orbital launches from U.S.", "type": "orbital"},
    {"name": "Cape Canaveral Spaceport", "description": "Space Florida LC-46 and Launch & Landing Facility", "type": "orbital", "search_term": "Cape Canaveral"},
    {"name": "Shiloh Spaceport", "description": "Proposed launch site north of Cape Canaveral", "type": "proposed", "search_term": "Volusia County, Florida"},
    {"name": "Cecil Air and Spaceport", "description": "Commercial suborbital site, at airport", "type": "suborbital", "search_term": "Cecil Spaceport"},
    {"name": "Fly Space Coast", "description": "Florida's newest spaceport", "type": "proposed", "search_term": "Titusville, Florida"},
    {"name": "Oviedo", "description": "Proposed site in Dominican Republic", "type": "proposed", "search_term": "Oviedo, Dominican Republic"},
    {"name": "Mid-Atlantic Regional Spaceport", "description": "Smallsat and ISS cargo launch site co-located with WFF", "type": "orbital"},
    {"name": "Wallops Flight Facility", "description": "Mid-Atlantic launch site supporting sounding rocket campaigns", "type": "suborbital"},
    {"name": "Maine SpacePort Complex", "description": "Proposed orbital launch site", "type": "proposed", "search_term": "Loring Commerce Centre, Maine"},
    {"name": "Spaceport Nova Scotia", "description": "Proposed orbital launch site, Canada's first", "type": "proposed", "search_term": "Canso, Nova Scotia"},

    # South America
    {"name": "Stargate Peru", "description": "Proposed site in Peru, location to be determined", "type": "proposed", "search_term": "Piura, Peru"},
    {"name": "Punta Indio Space Center", "description": "Suborbital launch site", "type": "suborbital", "search_term": "Punta Indio, Argentina"},
    {"name": "Manuel Belgrano Space Center", "description": "Polar launch site for Tronador II (under construction)", "type": "proposed", "search_term": "Baterias, Argentina"},
    {"name": "Malacara Spaceport", "description": "Dedicate site for Adventura I vehicle (under construction)", "type": "proposed", "search_term": "Cali, Colombia"},
    {"name": "Barreira do Inferno Launch Center", "description": "Sounding rocket and launch tracking center", "type": "suborbital", "search_term": "Barreira do Inferno"},
    {"name": "Alcântara Launch Center", "description": "Active suborbital site with proposed orbital capability", "type": "suborbital"},
    {"name": "Guiana Space Center", "description": "Europe's orbital launch site", "type": "orbital", "search_term": "Guiana Space Centre"},

    # Europe
    {"name": "Canary Islands", "description": "Proposed Spanish site", "type": "proposed", "search_term": "El Hierro, Canary Islands"},
    {"name": "Azores (Santa Maria)", "description": "Proposed Portuguese site", "type": "proposed", "search_term": "Santa Maria Island, Azores"},
    {"name": "El Arenosillo", "description": "Suborbital launch site and planned orbital site", "type": "suborbital", "search_term": "El Arenosillo Test Centre"},
    {"name": "Grottaglie Spaceport", "description": "Proposed spaceport located in Puglia Region", "type": "proposed", "search_term": "Taranto-Grottaglie Airport"},
    {"name": "Mura Spaceport", "description": "Proposed orbital and suborbital launch facility", "type": "proposed", "search_term": "Black Sea coast, Romania"}, # Approximated
    {"name": "Esrange", "description": "Sounding rocket site and future orbital site", "type": "suborbital"},
    {"name": "Spaceport Sweden", "description": "Commercial suborbital site", "type": "suborbital", "search_term": "Kiruna, Sweden"},
    {"name": "Andøya Space Center", "description": "Sounding rocket and orbital launch site", "type": "orbital"},
    {"name": "Langønes Peninsula", "description": "Proposed launch site", "type": "proposed", "search_term": "Langønes, Norway"},

    # UK
    {"name": "Spaceport Cornwall", "description": "Spaceport co-located at active airport", "type": "orbital", "search_term": "Cornwall Airport Newquay"},
    {"name": "Snowdonia Spaceport", "description": "Formerly active airport", "type": "proposed", "search_term": "Llanbedr, Wales"},
    {"name": "Campbeltown Spaceport", "description": "Former Machrihanish Airbase", "type": "proposed", "search_term": "Campbeltown Airport"},
    {"name": "Prestwick Spaceport", "description": "Spaceport co-located at airport", "type": "proposed", "search_term": "Glasgow Prestwick Airport"},
    {"name": "Spaceport-1", "description": "Suborbital site in Scolpaig, N. Uist", "type": "suborbital", "search_term": "Scolpaig Basin, North Uist"},
    {"name": "Sutherland Spaceport", "description": "Orbex-managed launch site", "type": "proposed", "search_term": "A Moine, Sutherland, Scotland"},
    {"name": "SaxaVord Spaceport", "description": "Northernmost spaceport", "type": "orbital", "search_term": "Unst, Shetland"},

    # Africa/Middle East
    {"name": "Djibouti Spaceport", "description": "In partnership with China", "type": "proposed", "search_term": "Obock, Djibouti"},
    {"name": "Etlaq Space Launch Complex", "description": "Launch site under development in Oman", "type": "proposed", "search_term": "Duqm, Oman"},
    {"name": "Türkiye Spaceport", "description": "Spaceport under development for government of Türkiye", "type": "proposed", "search_term": "Mogadishu, Somalia"}, # Turkey's planned spaceport is often cited as being in Somalia
    {"name": "Jabal Hamzah Facility", "description": "Missile testing site", "type": "ballistic", "search_term": "Jabal Hamzah, Iran"},
    {"name": "Palmachim Airbase", "description": "Government launch site", "type": "orbital"},
    {"name": "Qom Space Center", "description": "Government multi-use launch site", "type": "orbital", "search_term": "Qom, Iran"},
    {"name": "Semnan Space Center / Imam Khomeini Launch Complex", "description": "Government multi-use launch site", "type": "orbital", "search_term": "Semnan Space Center"},
    {"name": "Chabahar", "description": "Launch site under development", "type": "proposed", "search_term": "Chabahar, Iran"},

    # Asia (Russia, China, India, etc)
    {"name": "Kapustin Yar", "description": "Government multi-use launch site", "type": "orbital"},
    {"name": "Plesetsk Cosmodrome", "description": "Russia's primary launch site for missions to polar orbits", "type": "orbital"},
    {"name": "Dombarovsky Air Base (Yasny)", "description": "Military base and launch site of the Dnepr vehicle", "type": "orbital", "search_term": "Dombarovsky (air base)"},
    {"name": "Sary Shagan Missile Range", "description": "Missile test site", "type": "ballistic", "search_term": "Sary Shagan"},
    {"name": "Baikonur Cosmodrome", "description": "Origin of the Sputnik and Yuri Gagarin missions, Russia's primary launch site", "type": "orbital"},
    {"name": "Taiyuan Satellite Launch Center", "description": "China's primary launch site for polar missions", "type": "orbital"},
    {"name": "Korla Missile Test Complex", "description": "Missile test site", "type": "ballistic", "search_term": "Korla, China"},
    {"name": "Shaanxi", "description": "Proposed commercial spaceport", "type": "proposed", "search_term": "Shaanxi, China"},
    {"name": "Jiuquan Satellite Launch Center", "description": "China's primary launch site for national security and human spaceflight missions", "type": "orbital"},
    {"name": "Vostochny Cosmodrome", "description": "Russia's newest launch site", "type": "orbital"},
    {"name": "Tonghae Satellite Launching Ground", "description": "Missile test site", "type": "ballistic"},
    {"name": "Sohae Satellite Launching Station", "description": "Government multi-use launch site", "type": "orbital"},
    {"name": "Naro Space Center", "description": "South Korea's orbital launch site", "type": "orbital"},
    {"name": "Anheung Missile Range", "description": "Missile test site", "type": "ballistic", "search_term": "Anheung Proving Ground"},
    {"name": "Oita Airport", "description": "Horizontal launch site", "type": "proposed", "search_term": "Oita Airport, Japan"},
    {"name": "Spaceport Kii", "description": "Japan's first private site", "type": "proposed", "search_term": "Kushimoto, Wakayama"},
    {"name": "Hokkaido Spaceport", "description": "Sounding rocket site and proposed orbital site", "type": "suborbital", "search_term": "Taiki, Hokkaido"},
    {"name": "Minamisoma", "description": "Proposed launch site", "type": "proposed", "search_term": "Minamisoma, Fukushima"},
    {"name": "Uchinoura Space Center", "description": "Japan's primary launch site for small launch vehicles", "type": "orbital"},
    {"name": "Tanegashima Space Center", "description": "Japan's busiest orbital launch site", "type": "orbital"},
    {"name": "Shimojishima", "description": "Proposed site on Okinawa", "type": "proposed", "search_term": "Shimojishima Island"},
    {"name": "Jiu Peng Air Base", "description": "Missile test site", "type": "ballistic", "search_term": "Jiu Peng, Taiwan"},
    {"name": "South China Sea", "description": "Site for barges used as launch platforms", "type": "orbital", "search_term": "Hainan, China"}, # Using Hainan area for the sea
    {"name": "Yellow Sea", "description": "Site for barges used as launch platforms", "type": "orbital", "search_term": "Haiyang, China"}, # Area for Yellow sea launches
    {"name": "Yangjiang Satellite Launch Center", "description": "Proposed commercial launch site", "type": "proposed", "search_term": "Yangjiang, Guangdong"},
    {"name": "Wenchang Satellite Launch Center", "description": "China's newest launch site", "type": "orbital"},
    {"name": "Xichang Satellite Launch Center", "description": "China's primary site for GEO missions", "type": "orbital"},
    {"name": "Ningbo (Xiangshan)", "description": "Planned commercial spaceport", "type": "proposed", "search_term": "Xiangshan, Ningbo"},
    {"name": "Tilla Satellite Launch Center", "description": "Missile test site", "type": "ballistic", "search_term": "Tilla Jogian, Pakistan"},
    {"name": "Sonmiani Satellite Launch Center", "description": "Government multi-use launch site", "type": "suborbital", "search_term": "Sonmiani"},
    {"name": "Thumba Equatorial Rocket Launching Station", "description": "Sounding rocket site", "type": "suborbital"},
    {"name": "Kulasekarapattinam", "description": "Proposed non-commercial orbital launch site", "type": "proposed", "search_term": "Kulasekharapatnam"},
    {"name": "Satish Dhawan Space Centre", "description": "India's only orbital launch site, a low-cost, popular option for smallsat operators", "type": "orbital"},

    # Pacific / Oceania
    {"name": "Ronald Reagan Ballistic Missile Defense Test Site", "description": "U.S. Army missile test site", "type": "ballistic", "search_term": "Kwajalein Atoll"},
    {"name": "Spaceport Singapore", "description": "Proposed spaceport for suborbital missions", "type": "proposed", "search_term": "Singapore"},
    {"name": "Stasiun Peluncuran Roket", "description": "Sounding rocket site", "type": "suborbital", "search_term": "Pameungpeuk Spaceport"},
    {"name": "Morotai Island", "description": "Proposed orbital launch site", "type": "proposed", "search_term": "Morotai Island"},
    {"name": "Biak Island", "description": "Proposed orbital launch site", "type": "proposed", "search_term": "Biak Island, Indonesia"},
    {"name": "Arnhem Space Center", "description": "Site for suborbital and small orbital launches", "type": "orbital", "search_term": "Nhulunbuy, Northern Territory"},
    {"name": "Space Center Australia", "description": "Proposed site on Cape York Peninsula", "type": "proposed", "search_term": "Weipa, Queensland"},
    {"name": "Bowen Orbital Spaceport", "description": "New orbital launch site on Australia's east coast", "type": "proposed", "search_term": "Abbot Point, Queensland"},
    {"name": "Toowoomba Wellcamp Airport", "description": "Proposed site for air-launched missions", "type": "proposed", "search_term": "Toowoomba Wellcamp Airport"},
    {"name": "Whalers Way Orbital Launch Complex", "description": "Proposed orbital launch site along Australia's southern coast", "type": "proposed", "search_term": "Whalers Way, South Australia"},
    {"name": "Koonibba Test Range", "description": "Australia's newest active suborbital site", "type": "suborbital", "search_term": "Koonibba, South Australia"},
    {"name": "Western Australia Spaceport", "description": "Proposed orbital launch site along Australia's southwestern coast", "type": "proposed", "search_term": "Albany, Western Australia"},
    {"name": "Woomera Range Complex", "description": "Missile test site", "type": "ballistic", "search_term": "Woomera, South Australia"},
    {"name": "Integrated Test Range Launch Complex IV", "description": "Sounding rocket site", "type": "suborbital", "search_term": "Chandipur, India"}, # Not sure ITR Launch Complex IV is Australia. Ah Abdul Kalam Island/Chandipur in India! Wait, the map shows Integrated Test Range Launch Complex IV point towards eastern India.
    {"name": "Tāwhaki", "description": "Proposed site at Kaitorete Spit", "type": "proposed", "search_term": "Kaitorete Spit, New Zealand"},
    {"name": "Rocket Lab Launch Complex 1 (Mahia)", "description": "U.S.-based Rocket Lab orbital launch site", "type": "orbital", "search_term": "Mahia Peninsula, New Zealand"}
]

def get_coords(name):
    query = urllib.parse.quote(name)
    url = f"https://nominatim.openstreetmap.org/search?q={query}&format=json&limit=1"
    req = urllib.request.Request(url, headers={'User-Agent': 'SpaceportsApp/1.0'})
    try:
        with urllib.request.urlopen(req) as response:
            res = json.loads(response.read().decode())
            if res:
                return float(res[0]['lat']), float(res[0]['lon'])
    except Exception as e:
        print(f"Error for {name}: {e}")
    return None, None

results = []
for item in data:
    search_query = item.get('search_term', item['name'])
    lat, lon = get_coords(search_query)
    if lat is None: # fallback
        lat, lon = 0, 0
        print(f"Failed to find coords for {item['name']}")
    else:
        print(f"Found {item['name']}: {lat}, {lon}")
    
    n_item = {
        "name": item['name'],
        "description": item['description'],
        "type": item['type'],
        "lat": lat,
        "lng": lon
    }
    results.append(n_item)
    time.sleep(1)

with open('src/data/spaceports.json', 'w') as f:
    json.dump(results, f, indent=2)
print("Finished saving.")
