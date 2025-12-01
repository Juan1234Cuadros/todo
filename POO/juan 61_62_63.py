#ejercicio 61
class MatrizJuan:
    def sumar_elementos(self, matriz):
        total = 0
        for fila in matriz:
            total += sum(fila)
        return total

david = MatrizJuan()
print(david.sumar_elementos([[1,2,3],[4,5,6]]))



#ejercicio 62
class PromedioCuadros:
    def calcular(self, numeros):
        return sum(numeros) / len(numeros)

Juan = PromedioCuadros()
print("Promedio:", Juan.calcular([2, 4, 6, 8]))



#ejercicio 63
class NumeroNieto:
    def menor(self, lista):
        return min(lista)

david = NumeroNieto()
print(david.menor([10, 2, 5, 8]))
