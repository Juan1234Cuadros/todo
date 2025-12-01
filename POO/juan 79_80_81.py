#ejercicio 79
class TextoNieto:
    def contar_mayusculas(self, texto):
        return sum(1 for l in texto if l.isupper())

david = TextoNieto()
print(david.contar_mayusculas("Juan David Cuadros"))



#ejercicio 80
class PersonaJuan:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

class EstudianteDavid(PersonaJuan):
    def __init__(self, nombre, edad, curso):
        super().__init__(nombre, edad)
        self.curso = curso

    def mostrar(self):
        print(f"{self.nombre} ({self.edad} años) estudia {self.curso}")

Cuadros = EstudianteDavid("Juan David Cuadros Molina", 22, "Programación")
Cuadros.saludar()
Cuadros.mostrar()



#ejercicio 81
# Ejercicio 61 - Creado por Juan David Cuadros Molina
class VehiculoJuan:
    def __init__(self, marca_juan, modelo_david):
        self.marca_juan = marca_juan
        self.modelo_david = modelo_david

auto_cuadros = VehiculoJuan("Yamaha", "2025")
print("Marca:", auto_cuadros.marca_juan)
print("Modelo:", auto_cuadros.modelo_david)
