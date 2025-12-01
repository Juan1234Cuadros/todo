#ejercicio 40
class PromedioYeison:
    def calcular(self, notas):
        return sum(notas) / len(notas)

Cuadros = PromedioYeison()
print("Promedio:", Cuadros.calcular([3.5, 4.0, 4.5]))



#ejercicio 41
class PalindromoJuan:
    def es_palindromo(self, palabra):
        palabra = palabra.lower().replace(" ", "")
        return palabra == palabra[::-1]

david = PalindromoJuan()
print(david.es_palindromo("anita lava la tina"))



#ejercicio 42
class TiempoMoreno:
    def segundos_a_minutos(self, segundos):
        return segundos / 60

Molina = TiempoMoreno()
print("Minutos:", Molina.segundos_a_minutos(180))
