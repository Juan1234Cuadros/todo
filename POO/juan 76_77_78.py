#ejercicio 76
class ListaJuan:
    def indice(self, lista, valor):
        return lista.index(valor) if valor in lista else -1

Cuadros = ListaJuan()
print(Cuadros.indice(["a", "b", "c"], "b"))



#ejercicio 77
class ListaDavid:
    def reemplazar(self, lista, viejo, nuevo):
        return [nuevo if x == viejo else x for x in lista]

Molina = ListaDavid()
print(Molina.reemplazar([1,2,3,2,4], 2, 99))



#ejercicio 78
class CuadradoCuadros:
    def sumar_cuadrados(self, lista):
        return sum(x**2 for x in lista)

Juan = CuadradoCuadros()
print(Juan.sumar_cuadrados([1,2,3,4]))
