#####################################
#           Pokedex API             #
# Projet créé par Gaëtan et Embroaz #
#####################################

# depandances
import requests
import json
from fastapi import FastAPI, HTTPException
from schemas.pokemon import Pokemon
from db.database import get_connection
from repositories.pokemon_repository import get_pokemon_by_number, save_pokemon, save_pokemon_traduction, get_pokemon_traduction, get_all_pokemons
from clients.pokeapi import get_pokemon_from_api
from services.pokemon_services import services_metier
# depends:db  

# fast API start
app = FastAPI()

# help
def main():
    print("Bienvenue dans le Pokedex API !")
    print("Pour lancer le serveur, utilisez la commande : fastapi dev main.py")


# Route GET pour vérifier que l'API fonctionne
@app.get("/health")
def health_check():
    return {"status": "ok"}

# Route GET pour récupérer tout les noms des Pokémons dans la base de données
@app.get("/pokemons/")
def get_all_db_pokemons():
    db = get_connection()
    all_pokemons = get_all_pokemons(db)
    return all_pokemons

# Route GET pour récupérer les informations d'un Pokémon par son numéro
@app.get("/pokemons/{number}", response_model=Pokemon)
def get_pokemon(number: int):
    get_pokemon = get_pokemon_by_number(get_connection(), number)
    if get_pokemon != None:
        return get_pokemon
    else:
        raise HTTPException(status_code=404, detail="Pokémon non trouvé")

# Route GET pour récupérer les informations d'un Pokémon par son numéro
@app.get("/pokemons/{number}/scan")
def get_pokemon_import(number: int):
    db = get_connection()
    # donnees_pokemon = get_pokemon_from_api(number)
    # if donnees_pokemon != 0:
    #     db = get_connection()
    #     save_pokemon(db, donnees_pokemon)
    #     db.close()
    services = services_metier(db,number)
    if services != 0 :
        return {"message": "Pokémon importé avec succès : " + str(services)}
    else:
        raise HTTPException(status_code=404, detail="Pokémon non trouvé")
    