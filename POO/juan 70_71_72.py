#ejercicio 70
class TextoJuan:
    def contar_palabras(self, texto):
        return len(texto.split())

Cuadros = TextoJuan()
print(Cuadros.contar_palabras("Hola soy Juan Cuadros Molina"))




#ejercicio 71
class NumeroMoreno:
    def convertir(self, numero):
        return str(numero)

david = NumeroMoreno()
print(type(david.convertir(100)))




#ejercicio 72
class MultiplicadorJuan:
    def multiplicar_lista(self, lista):
        resultado = 1
        for n in lista:
            resultado *= n
        return resultado

Molina = MultiplicadorJuan()
print(Molina.multiplicar_lista([2, 3, 4]))
