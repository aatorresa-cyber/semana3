def mostrar_mascota(nombre, especie, edad):
    print("\nInformación de la mascota")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad)

    nombre = input("Nombre: ")
    especie = input("Especie: ")
    edad = input("Edad: ")
    mostrar_mascota(nombre, especie, edad)