class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
#el metodo mostrar_mascotas se encarga de mostrar los datos de la mascota, 
    def mostrar_mascotas(self):
        print("\n mostrando datos de las mascotas....")
        print(f"\n el nombre da la mascota es {self.nombre}")
        print(f"\n la especie da la mascota es {self.especie}")
        print(f"\n la edad da la mascota es {self.edad}")
        #el metodo hacer_sonido se encarga de mostrar el sonido que hace la mascota
    def hacer_sonido(self): 
        print("la mascota esta haciendo el sonido de ....")


