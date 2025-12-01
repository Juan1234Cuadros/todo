#ejercicio 82
class PersonaMolina:
    def __init__(self, nombre_juan, edad_david):
        self.nombre_juan = nombre_juan
        self.edad_david = edad_david

    def saludar_cuadros(self):
        print(f"Hola, soy {self.nombre_juan} y tengo {self.edad_david} años")

p1 = PersonaMolina("Juan", 20)
p1.saludar_cuadros()


#ejercicio 83
class LibroJuan:
    def __init__(self, titulo_david):
        self.titulo_david = titulo_david

    def mostrar_molina(self):
        print(f"El título del libro es {self.titulo_david}")

libro_cuadros = LibroJuan("Python Fácil")
libro_cuadros.mostrar_molina()


#ejercicio 84
class EstudianteDavid:
    def __init__(self, nombre_cuadros, nota_juan):
        self.nombre_cuadros = nombre_cuadros
        self.nota_juan = nota_juan

    def aprobado_molina(self):
        if self.nota_juan >= 3.0:
            print(f"{self.nombre_cuadros} aprobó con nota {self.nota_juan}")
        else:
            print(f"{self.nombre_cuadros} no aprobó, su nota fue {self.nota_juan}")

estu_juan = EstudianteDavid("David", 4.5)
estu_juan.aprobado_molina()
