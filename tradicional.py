def mascotas():
    nombre = input("ingresa el nombre de la mascota...")
    especie = input("ingresa la especie de la mascota...") 
    edad = int(input("ingresa la edad de la mascota..."))
    return nombre, especie, edad 
def mostrar_mascotas(nombre, especie, edad ):
    print("\n mostrando datos de la mascota...")
    print("\n el nombre de la mascota es:", nombre)
    print("la especie de la mascota es:", especie)
    print("la edad de la mascota es:", edad)

nombre, especie, edad = mascotas()
mostrar_mascotas(nombre, especie, edad)

