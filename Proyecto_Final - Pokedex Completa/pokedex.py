import requests
import os
import json

def crear_carpeta():
    """
    Verifica si existe la carpeta llamada 'pokedex'.
    Si no existe, la crea automáticamente
    para almacenar los archivos JSON de los Pokémon.

    Retorna:
        str: La ruta de la carpeta donde se guardarán
        los archivos.
    """
    carpeta = "pokedex"

    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    return carpeta

def consultar_pokemon(nombre):
    """
    Consulta los datos de un Pokémon utilizando la PokéAPI.
    Construye la URL con el nombre recibido y realiza
    una solicitud HTTP GET con un tiempo límite de espera.

    Si la respuesta es exitosa, devuelve los datos en formato JSON.
    Si el Pokémon no existe o ocurre un error de conexión,
    muestra el mensaje correspondiente.

    Parámetros:
        nombre (str): Nombre del Pokémon que se desea consultar.

    Retorna:
        dict: Información del Pokémon en formato diccionario.
        None: Si la consulta no fue exitosa.
    """
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"

    try:
        respuesta = requests.get(url, timeout=10)
        if respuesta.status_code == 200:
            return respuesta.json()
        
        elif respuesta.status_code == 404:
            print("Pokémon no encontrado")

        else:
            print(f"Error del servidor: {respuesta.status_code}")

    except requests.exceptions.Timeout:
        print("La solicitud tardó demasiado tiempo.")

    except requests.exceptions.RequestException:
        print("No fue posible conectar con la API.")

    return None

def mostrar_estadisticas(pokemon):
    """
    Muestra en consola las estadísticas principales del Pokémon.

    Obtiene la información del diccionario recibido desde la API
    y presenta su nombre, número, peso, tamaño, tipos,
    habilidades y movimientos.

    Parámetros:
        pokemon (dict): Datos del Pokémon obtenidos de la PokéAPI.
    """

    print("\n===== INFORMACIÓN DEL POKÉMON =====")

    print(f"Nombre: {pokemon['name'].capitalize()}")
    print(f"Número: {pokemon['id']}")
    print(f"Peso: {pokemon['weight'] / 10} kg")
    print(f"Tamaño: {pokemon['height'] / 10} metros")

    print("\nTipos:")
    for tipo in pokemon["types"]:
        print(f"- {tipo['type']['name']}")

    print("\nHabilidades:")
    for habilidad in pokemon["abilities"]:
        print(f"- {habilidad['ability']['name']}")

    print("\nMovimientos:")
    for movimiento in pokemon["moves"]:
        print(f"- {movimiento['move']['name']}")

def mostrar_imagen(pokemon):
    """
    Obtiene la URL de la imagen frontal del Pokémon desde los datos
    recibidos de la PokéAPI.

    Si existe una imagen disponible, muestra su enlace en consola.
    Si no existe, informa que no hay imagen disponible.

    Parámetros:
        pokemon (dict): Datos del Pokémon obtenidos de la PokéAPI.
    """

    imagen = pokemon["sprites"]["front_default"]

    if imagen:
        print("\nImagen frontal del Pokémon")
        print(imagen)
    else:
        print("\nNo hay imagen disponible para este Pokémon")

def guardar_pokemon(pokemon):
    """
    Guarda los datos del Pokémon en un archivo JSON individual.

    Verifica que exista la carpeta 'pokedex' y obtiene
    el nombre del Pokémon para crear su archivo.

    Si ya existe un archivo con ese nombre, genera
    un nombre diferente para conservar las consultas anteriores.

    Parámetros:
        pokemon (dict): Datos del Pokémon obtenidos de la PokéAPI.
    """

    carpeta = crear_carpeta()
    nombre = pokemon["name"]

    archivo = os.path.join(carpeta, f"{nombre}.json")
    contador = 1

    while os.path.exists(archivo):
        archivo = os.path.join(carpeta, f"{nombre}_{contador}.json")
        contador += 1 

    with open(archivo, "w", encoding="utf-8") as archivo_json:
        json.dump(pokemon,archivo_json, indent=4, ensure_ascii=False)

    print(f"\nPokémon guardado correctamente en: {archivo}")

def main():
    """
    Ejecuta el programa principal de la Pokédex.

    Solicita al usuario el nombre de un Pokémon y permite
    realizar consultas a la PokéAPI.

    Si el usuario escribe 'salir', termina el programa.
    Si se encuentra el Pokémon, muestra sus estadísticas,
    presenta el enlace de su imagen y guarda sus datos
    en un archivo JSON individual.
    """

    print("=====  MI POKEDEX COMPLETA =====")

    while True:
        nombre = input(
            "\nIngresa el nombre de un Pokémon (o escribe salir): "
        ).strip().lower()

        if nombre == "salir":
            print("Gracias por utilizar la Pokédex.")
            break

        if not nombre:
            print("Debes ingresar un nombre.")
            continue

        pokemon = consultar_pokemon(nombre)

        if pokemon:
            mostrar_estadisticas(pokemon)
            mostrar_imagen(pokemon)
            guardar_pokemon(pokemon)

if __name__ == "__main__":
    main()

