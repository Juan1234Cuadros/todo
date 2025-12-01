#ejercicio 98
class PalindromoJuan:
    def __init__(self, palabra_cuadros):
        self.palabra_cuadros = palabra_cuadros.lower()

    def es_palindromo_david(self):
        if self.palabra_cuadros == self.palabra_cuadros[::-1]:
            print(f"La palabra '{self.palabra_cuadros}' es un palíndromo.")
            return True
        else:
            print(f"La palabra '{self.palabra_cuadros}' no es un palíndromo.")
            return False

texto_molina = PalindromoJuan("Reconocer")
texto_molina.es_palindromo_david()


#ejercicio 99
class FactorialDavid:
    def __init__(self, numero_juan):
        self.numero_juan = numero_juan

    def calcular_factorial_cuadros(self):
        factorial_molina = 1
        for i_david in range(1, self.numero_juan + 1):
            factorial_molina *= i_david
        print(f"El factorial de {self.numero_juan} es {factorial_molina}")
        return factorial_molina

num_cuadros = FactorialDavid(5)
num_cuadros.calcular_factorial_cuadros()



#ejercicio 100
class TablaMultiplicarJuan:
    def __init__(self, numero_david):
        self.numero_david = numero_david

    def generar_tabla_cuadros(self):
        print(f"Tabla de multiplicar del {self.numero_david}:")
        for i_molina in range(1, 11):
            resultado_juan = self.numero_david * i_molina
            print(f"{self.numero_david} x {i_molina} = {resultado_juan}")

tabla_cuadros = TablaMultiplicarJuan(7)
tabla_cuadros.generar_tabla_cuadros()
