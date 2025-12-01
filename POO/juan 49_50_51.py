#ejercicio 49
class ListaJuan:
    def unir(self, lista):
        return " ".join(lista)

Cuadros = ListaJuan()
print(Cuadros.unir(["Hola", "David", "Cuadros"]))



#ejercicio 50
class SumaNieto:
    def sumar_hasta(self, n):
        return sum(range(1, n+1))

david = SumaNieto()
print(david.sumar_hasta(10))




#ejercicio 51
class CuentaAtrasJuan:
    def contar(self, inicio):
        for i in range(inicio, 0, -1):
            print(i)

Cuadros = CuentaAtrasJuan()
Cuadros.contar(5)
