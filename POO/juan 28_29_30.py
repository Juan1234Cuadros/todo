#ejercicio 28
class ContadorNieto:
    def __init__(self):
        self.contador = 0

    def incrementar(self):
        self.contador += 1
        print("Contador:", self.contador)

david = ContadorNieto()
for i in range(3):
    david.incrementar()



#ejercicio 29
class MultiplicadorJuan:
    def multiplicar(self, a, b):
        return a * b

Cuadros = MultiplicadorJuan()
print(Cuadros.multiplicar(6, 7))



#ejercicio 30
class EstudianteDavid:
    def __init__(self, nombre):
        self.nombre = nombre

class CursoYeison:
    def __init__(self):
        self.estudiantes = []

    def agregar_estudiante(self, estudiante):
        self.estudiantes.append(estudiante)

curso_cuadros = CursoYeison()
curso_cuadros.agregar_estudiante(EstudianteDavid("Molina"))
print(curso_cuadros.estudiantes[0].nombre)
