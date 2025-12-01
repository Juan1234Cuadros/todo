#ejercicio 22
class PersonaMoreno:
    def __init__(self):
        self.nombre = "Juan"
        self.edad = 20

    def mostrar(self):
        print(f"{self.nombre} tiene {self.edad} años")

Molina = PersonaMoreno()
Molina.mostrar()



#ejercicio 23
class ListaNombresDavid:
    def __init__(self):
        self.nombres = []

    def agregar_nombre(self, nombre):
        self.nombres.append(nombre)

    def mostrar_nombres(self):
        print("Lista de nombres:", self.nombres)

Juan = ListaNombresDavid()
Juan.agregar_nombre("Cuadros")
Juan.agregar_nombre("Molina")
Juan.mostrar_nombres()



#ejercicio 24
class NotaYeison:
    def evaluar(self, nota):
        if nota >= 3:
            print("Aprobado, Juan!")
        else:
            print("Reprobado, David!")

Cuadros = NotaYeison()
Cuadros.evaluar(4)
