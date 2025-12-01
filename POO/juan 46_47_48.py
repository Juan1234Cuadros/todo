#ejercicio 46
class ContadorLetrasCuadros:
    def contar(self, texto):
        return len(texto.replace(" ", ""))

Molina = ContadorLetrasCuadros()
print(Molina.contar("David Juan"))



#ejercicio 47
class TrianguloJuan:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return (self.base * self.altura) / 2

david = TrianguloJuan(6, 3)
print("Área:", david.area())



#ejercicio 48
class NombresCuadros:
    def __init__(self):
        self.nombres = set()

    def agregar(self, nombre):
        self.nombres.add(nombre)

    def mostrar(self):
        print(self.nombres)

Juan = NombresCuadros()
Juan.agregar("David")
Juan.agregar("David")
Juan.agregar("Molina")
Juan.mostrar()
