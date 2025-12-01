#ejercicio 19}
class TextoMoreno:
    def contar_caracteres(self, texto):
        return len(texto)

t = TextoMoreno()
print("Cantidad:", t.contar_caracteres("Juan"))



#ejercicio 20
class PalabraYeison:
    def invertir(self, palabra):
        return palabra[::-1]

david = PalabraYeison()
print(david.invertir("Cuadros"))



#ejercicio 21
class CalculadoraJuan:
    def doble(self, numero):
        return numero * 2

david = CalculadoraJuan()
print(david.doble(10))
