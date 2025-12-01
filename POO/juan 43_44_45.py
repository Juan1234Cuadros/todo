#ejercicio 43
class TextoDavid:
    def unir(self, t1, t2):
        return t1 + " " + t2

Juan = TextoDavid()
print(Juan.unir("Hola", "Cuadros"))



#ejercicio 44
class CuadradoNieto:
    def generar_cuadrados(self, n):
        return [i**2 for i in range(1, n+1)]

Cuadros = CuadradoNieto()
print(Cuadros.generar_cuadrados(5))



#ejercicio 45
class TextoJuan:
    def separar_palabras(self, texto):
        return texto.split()

david = TextoJuan()
print(david.separar_palabras("Juan Cuadros Molina"))
