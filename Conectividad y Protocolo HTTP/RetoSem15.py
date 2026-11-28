import requests

nombre = input("Ingresa el nombre de un Pokemon: ").strip().lower()
url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"

respuesta = requests.get(url, timeout=10)


import requests

print("===== POKEDEX - CONSULTA DE POKEMON =====")

nombre = input("Ingresa el nombre de un Pokemon: ").strip().lower()

# Validamos que el usuario no deje el espacio vacio
if not nombre:
    print("Error: Debes ingresar el nombre de un Pokemon.")

else:
    # Construimos la URL de la API
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"

    try:
        # Realizamos la solicitud HTTP
        respuesta = requests.get(url, timeout=10)

        # Validamos la respuesta del servidor
        if respuesta.status_code == 200:
            pokemon = respuesta.json()

            print("\nPokemon encontrado correctamente.")
            print("------------------------------")
            print(f"Nombre: {pokemon['name'].capitalize()}")
            print(f"Numero: {pokemon['id']}")
            print(f"Altura: {pokemon['height'] / 10} metros")
            print(f"Peso: {pokemon['weight'] / 10} kilogramos")

            # Mostramos los tipos del Pokemon
            tipos = [
                tipo["type"]["name"].capitalize()
                for tipo in pokemon["types"]
            ]

            print(f"Tipo: {', '.join(tipos)}")

        elif respuesta.status_code == 404:
            print("Error: No se encontro ese Pokemon.")

        else:
            print(f"Error del servidor. Codigo: {respuesta.status_code}")

    except requests.exceptions.Timeout:
        print("Error: La solicitud tardo demasiado tiempo.")

    except requests.exceptions.ConnectionError:
        print("Error: No se pudo establecer conexion con la API.")

    except requests.exceptions.RequestException as error:
        print(f"Error al realizar la solicitud: {error}")

print("\nConsulta finalizada.")
