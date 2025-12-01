#ejercicion 64
class ListaJuan:
    def unir_listas(self, l1, l2):
        return l1 + l2

Cuadros = ListaJuan()
print(Cuadros.unir_listas([1,2], [3,4]))



#ejercicio 65
class PalabraDavid:
    def longitud(self, palabra):
        return len(palabra)

Juan = PalabraDavid()
print(Juan.longitud("Cuadros"))



#ejercicio 66
class TextoNieto:
    def a_lista(self, texto):
        return list(texto)

Cuadros = TextoNieto()
print(Cuadros.a_lista("Juan"))
