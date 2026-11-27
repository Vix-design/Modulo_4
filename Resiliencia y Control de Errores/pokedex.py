
print("===== POKEDEX =====")
print("Bienvenido a tu buscador de Pokemon")
print("Escribe 'salir' para terminar.\n")

while True:
    try:
        nombre = input("Ingresa el nombre de un Pokemon: ").strip()

        # Validamos que el usuario no deje el espacio vacio
        if not nombre:
            raise ValueError("No puedes dejar el nombre vacio.")

        # Permitimos salir del programa
        if nombre.lower() == "salir":
            print("Gracias por utilizar la Pokedex.")
            break

        # Revisamos si el usuario ingreso un numero
        try:
            float(nombre)
        except ValueError:
            pass
        else:
            print("Error: debes ingresar el nombre de un Pokemon, no un numero.\n")
            continue

        # Revisamos que no existan caracteres no permitidos
        if not all(caracter.isalpha() or caracter in " -'." for caracter in nombre):
            raise ValueError("El nombre contiene caracteres no permitidos.")

        # Mostramos el nombre ingresado
        print(f"Buscando Pokemon: {nombre.title()}")
        print("Busqueda registrada correctamente.\n")

    except ValueError as error:
        print(f"Error de entrada: {error}\n")

    except KeyboardInterrupt:
        print("\nLa busqueda fue interrumpida por el usuario.")
        break

    except Exception as error:
        print(f"Ocurrio un error inesperado: {error}")
