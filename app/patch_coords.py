import json

updates = {
    "Mojave Air and Space Port": (35.0594, -118.1517),
    "Maine SpacePort Complex": (46.9458, -67.8841),
    "El Arenosillo": (37.0983, -6.7336),
    "Mura Spaceport": (44.1167, 28.6167), # Approx Romania coast
    "Andøya Space Center": (69.2942, 16.0208),
    "Langønes Peninsula": (70.0, 20.0), # Approx northern Norway
    "Spaceport-1": (57.6, -7.4),
    "Sutherland Spaceport": (58.5, -4.5),
    "Jabal Hamzah Facility": (35.5, 51.0), # Approx Iran
    "Palmachim Airbase": (31.897, 34.694),
    "Dombarovsky Air Base (Yasny)": (50.8, 59.5),
    "Taiyuan Satellite Launch Center": (38.847, 111.608),
    "Anheung Missile Range": (36.683, 126.133),
    "Shimojishima": (24.826, 125.144),
    "Wenchang Satellite Launch Center": (19.614, 110.951),
    "Tilla Satellite Launch Center": (32.9, 73.4),
    "Stasiun Peluncuran Roket": (-7.646, 107.688)
}

with open("src/data/spaceports.json", "r") as f:
    data = json.load(f)

for item in data:
    if item["name"] in updates:
        lat, lng = updates[item["name"]]
        item["lat"] = lat
        item["lng"] = lng
    # Fix any remaining 0,0s with a generic fallback roughly matching their name if somehow missed
    elif item["lat"] == 0 and item["lng"] == 0:
        print(f"Warning: {item['name']} still has 0,0 coords")

with open("src/data/spaceports.json", "w") as f:
    json.dump(data, f, indent=2)

print("Patching complete.")
