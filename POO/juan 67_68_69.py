#ejercicio 67
class ImparesYeison:
    def sumar_impares(self, lista):
        return sum([x for x in lista if x % 2 != 0])

david = ImparesYeison()
print(david.sumar_impares([1,2,3,4,5]))




#ejercicio 68
import random

class AleatorioCuadros:
    def generar(self, inicio, fin):
        return random.randint(inicio, fin)

Juan = AleatorioCuadros()
print(Juan.generar(1, 100))




#ejercicio 69
class ListaDavid:
    def eliminar_duplicados(self, lista):
        return list(set(lista))

Molina = ListaDavid()
print(Molina.eliminar_duplicados([1,2,2,3,3,4]))
