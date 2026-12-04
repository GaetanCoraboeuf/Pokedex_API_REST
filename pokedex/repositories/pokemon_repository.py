import json

# Renvoie le Pokémon sous forme de dict (format du schéma Pokemon), ou None s'il n'est pas en base
def get_pokemon_by_number(db, number: int):
    row = db.execute("SELECT * FROM pokemon WHERE number = ?", (number,)).fetchone()
    if row is None:
        return None
    pokemon = dict(row)
    # SQLite stocke la liste des types en texte JSON
    pokemon["type"] = json.loads(pokemon.pop("types"))
    return pokemon

# Insère le Pokémon, ou le remplace s'il a déjà été scanné
def save_pokemon(db, pokemon: dict):
    db.execute(
        "INSERT OR REPLACE INTO pokemon (number, name, name_fr, types, image_url, height, weight, evolves_from_number) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (
            pokemon["number"],
            pokemon["name"],
            pokemon["name_fr"],
            json.dumps(pokemon["type"], ensure_ascii=False),
            pokemon["image_url"],
            pokemon["height"],
            pokemon["weight"],
            pokemon["evolves_from_number"],
        ),
        
    )
    db.commit()
    
# Insère le Pokémon, ou le remplace s'il a déjà été scanné
def save_pokemon_traduction(db, pokemon_traduction: dict):
    last_id = db.execute("SELECT MAX(id) FROM pokemon_types").fetchone()[0]
    if last_id is None:
        last_id = 0
    db.execute(
        "INSERT OR REPLACE INTO pokemon_types (id, name, name_fr) VALUES (?, ?, ?)",
        (
            last_id + 1,
            pokemon_traduction["name"],
            pokemon_traduction["name_fr"],
        ),   
    )
    db.commit()

# Renvoie le Pokémon sous forme de dict (format du schéma Pokemon), ou None s'il n'est pas en base
def get_pokemon_traduction(db, type_pokemon_traduction: str):
    row = db.execute("SELECT * FROM pokemon_types WHERE name = ?", (type_pokemon_traduction,)).fetchone()
    if row is None:
        return None
    pokemon_traduction = dict(row)
    return pokemon_traduction

def get_all_pokemons(db):
    pokemons = db.execute("SELECT * FROM pokemon").fetchall()
    return [dict(pokemon) for pokemon in pokemons]
    
    