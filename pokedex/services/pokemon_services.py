from repositories.pokemon_repository import get_pokemon_by_number, save_pokemon, save_pokemon_traduction, get_pokemon_traduction
from clients.pokeapi import get_pokemon_from_api, _type_fr
def services_metier(db,number: int):
    try:
        # Vérifie si le Pokémon est déjà en base
        pokemon = get_pokemon_by_number(db, number)
        if pokemon is None:
            pokemon_save = get_pokemon_from_api(number)
            if pokemon_save != 0:
                #traduire les types du Pokémon
                for type_pokemon in pokemon_save["type"]:
                    services_metier_traduction(db, type_pokemon)
                #enregistre le Pokémon dans la base de données
                save_pokemon(db, pokemon_save)
                pokemon = pokemon_save
    except :
        return 0
    finally:
        db.close()
    return pokemon


def services_metier_traduction(db, type_pokemon_traduction: str):
    try:
        # Vérifie si le Pokémon est déjà en base
        pokemon_traduction = get_pokemon_traduction(db, type_pokemon_traduction)
        if pokemon_traduction is None:
            pokemon_traduction_save = _type_fr(type_pokemon_traduction)
            if pokemon_traduction_save != 0:
                save_pokemon_traduction(db, {"name": type_pokemon_traduction,"name_fr": pokemon_traduction_save})
    finally:
        db.close()
    return 1