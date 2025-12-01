#EJERCICIO 4
class CuadradoJuan:
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2

david = CuadradoJuan(4)
print("Área:", david.area())



#EJERCICIO 5
class RectanguloMoreno:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

Molina = RectanguloMoreno(5, 3)
print("Perímetro:", Molina.perimetro())



#EJERCICIO 6
class CalculadoraJuan:
    def sumar(self, a, b):
        return a + b

calc_david = CalculadoraJuan()
print(calc_david.sumar(5, 7))
