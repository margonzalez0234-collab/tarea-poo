class motocicleta:
    def __init__(self, marca, modelo, cilindraje):
        self.marca = marca
        self.modelo = modelo
        self.cilindraje = cilindraje

    def encender(self):
        print(f"La motocicleta {self.marca} {self.modelo} ha sido encendida.")

    def mostrar_info(self):
        print("Informacion de la motocicleta:")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Cilindraje: {self.cilindraje} cc")

moto1 = motocicleta("Shineray", "10D", 150)
moto2 = motocicleta("Yamaha", "FZ", 250)

moto1.encender()
moto1.mostrar_info()

print("-------------")

moto2.encender()
moto2.mostrar_info()
    
