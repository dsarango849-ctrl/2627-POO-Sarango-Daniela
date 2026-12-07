# Mi primer modelo orientado a objetos en Python

class Automovil:
    def __init__(self, marca, modelo, color, velocidad=0):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = velocidad

    def mostrar_informacion(self):
        print("\n--- Información del automóvil ---")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Velocidad actual: {self.velocidad} km/h")

    def acelerar(self, incremento):
        if incremento > 0:
            self.velocidad += incremento
            print(f"El {self.marca} {self.modelo} aceleró. Velocidad: {self.velocidad} km/h")
        else:
            print("El incremento debe ser mayor que cero.")

    def frenar(self, reduccion):
        if reduccion > 0:
            self.velocidad = max(0, self.velocidad - reduccion)
            print(f"El {self.marca} {self.modelo} frenó. Velocidad: {self.velocidad} km/h")
        else:
            print("La reducción debe ser mayor que cero.")


# Creación de dos objetos de la clase Automovil
primer_automovil = Automovil("Toyota", "Corolla", "Blanco")
segundo_automovil = Automovil("Chevrolet", "Sail", "Rojo")

# Uso de los métodos del primer automóvil
print("PRIMER AUTOMÓVIL")
primer_automovil.mostrar_informacion()
primer_automovil.acelerar(40)
primer_automovil.frenar(15)

# Uso de los métodos del segundo automóvil
print("\nSEGUNDO AUTOMÓVIL")
segundo_automovil.mostrar_informacion()
segundo_automovil.acelerar(60)
segundo_automovil.frenar(20)

print("\nESTADO FINAL DE LOS AUTOMÓVILES")
primer_automovil.mostrar_informacion()
segundo_automovil.mostrar_informacion()