
from clases import *

biblioteca = Biblioteca()

while True:

    print("\n--- BIBLIOTECA ---")
    print("1. Agregar libro")
    print("2. Mostrar libros")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        titulo = input("Titulo: ")
        autor = input("Autor: ")
        biblioteca.set_libro(titulo, autor)

    elif opcion == "2":
        biblioteca.get_libros()

    elif opcion == "3":
        titulo = input("Titulo del libro: ")
        biblioteca.prestar_libro(titulo)

    elif opcion == "4":
        titulo = input("Titulo del libro: ")
        biblioteca.devolver_libro(titulo)

    elif opcion == "5":
        break

    else:
        print("Opcion incorrecta.")