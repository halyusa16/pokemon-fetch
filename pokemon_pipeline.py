import os
import json
import csv
import requests
from datetime import datetime


# fetch data from API 
def fetch_pokemon(pokemon_id: int):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

# store raw JSON
def store_raw(data, pokemon_id):
    os.makedirs("data/raw", exist_ok=True)

    file_path = f"data/raw/pokemon_{pokemon_id}.json"
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

# transform data
def process_pokemon(data):
    pokemon_id = data["id"]
    name = data["name"]
    height = data["height"]
    weight = data["weight"]

    # flatten nested stats
    stats = {stat["stat"]["name"]: stat["base_stat"] for stat in data["stats"]}

    # flatten types
    types = [t["type"]["name"] for t in data["types"]]

    # flatten abilities
    abilities = [a["ability"]["name"] for a in data["abilities"]]

    # get sprite image link
    sprite = data["sprites"]["front_default"]

    # add timestamp
    timestamp = datetime.now().isoformat()
    
    # final transformed row
    return{
        "timestamp": timestamp,
        "id": pokemon_id,
        "name": name,
        "height": height,
        "weight": weight,
        "hp": stats.get("hp"),
        "attack": stats.get("attack"),
        "defense": stats.get("defense"),
        "special_attack": stats.get("special-attack"),
        "special_defense": stats.get("special-defense"),
        "speed": stats.get("speed"),
        "types": ",".join(types),
        "abilities": ",".join(abilities),
        "sprite_url": sprite,
    }

# store processed data
def store_processed(row):
    os.makedirs("data/processed", exist_ok=True)

    file_path = "data/processed/pokemon_processed.csv"
    write_header = not os.path.exists(file_path)

    with open(file_path, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=row.keys())

        if write_header:
            writer.writeheader()

        writer.writerow(row)


# runner
def run_pipeline(pokemon_id):
    raw = fetch_pokemon(pokemon_id)
    store_raw(raw, pokemon_id)

    processed = process_pokemon(raw)
    store_processed(processed)

    print(f"Successfully processed Pokemon #{pokemon_id}: {processed['name']}")

if __name__ == "__main__":
    for pid in range(1,11):
        run_pipeline(pid)