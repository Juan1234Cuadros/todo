#ejercicio 58
class NumeroDavid:
    def mayor(self, lista):
        return max(lista)

Juan = NumeroDavid()
print(Juan.mayor([3, 9, 7, 5]))




#ejercicio 59
class DigitosMoreno:
    def sumar_digitos(self, numero):
        return sum(int(d) for d in str(numero))

Molina = DigitosMoreno()
print(Molina.sumar_digitos(1234))




#ejercicio 60
class ListaJuan:
    def a_diccionario(self, lista):
        return {i: lista[i] for i in range(len(lista))}

david = ListaJuan()
print(david.a_diccionario(["Cuadros", "Molina", "Juan"]))
