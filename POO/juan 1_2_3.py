#EJERCICIO 1
class PersonaJuan:
    def saludar(self):
        print("Hola, soy una persona llamada Juan.")

p1 = PersonaJuan()
p1.saludar()



#EJERCICIO 2
class PersonaDavid:
    def __init__(self, nombre):
        self.nombre = nombre

    def saludar(self):
        print(f"Hola, soy {self.nombre}")

Cuadros = PersonaDavid("Juan David")
Cuadros.saludar()



#EJERCICIO 3
class MotoCuadros:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_info(self):
        print(f"Moto {self.marca} modelo {self.modelo}")

moto_molina = MotoCuadros("Voge", "300DS")
moto_molina.mostrar_info()
