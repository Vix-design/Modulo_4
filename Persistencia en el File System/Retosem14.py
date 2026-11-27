import os
import json
def guardar_pokemon(datos):
    carpeta = "pokedex"

    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    archivo = os.path.join(carpeta, "pokemon_prueba.json")

    with open(archivo, "w", encoding="utf-8") as archivo_json:
        json.dump(datos, archivo_json, indent=4, ensure_ascii=False)

pokemon_prueba = {
    "nombre": "Pikachu",
    "peso": 6.0,
    "altura": 0.4
}

guardar_pokemon(pokemon_prueba)

print("Pokémon guardado correctamente.")