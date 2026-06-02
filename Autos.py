class Auto:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año

    def mostrar_informacion(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Año: {self.año} \n")

auto1 = Auto("Volkswagen", "Beetle", 1967)
auto1.mostrar_informacion()
auto2 = Auto("Chevrolet", "Bel Air", 1957)
auto2.mostrar_informacion()
auto3 = Auto("Ford", "Mustang", 1965)
auto3.mostrar_informacion()