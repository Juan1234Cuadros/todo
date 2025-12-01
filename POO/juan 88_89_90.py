#ejercicio 88
class CocheDavid:
    def __init__(self, color_juan):
        self.color_juan = color_juan

    def pintar_cuadros(self, nuevo_color):
        print(f"El coche cambia de color {self.color_juan} a {nuevo_color}")
        self.color_juan = nuevo_color

auto_juan = CocheDavid("Rojo")
auto_juan.pintar_cuadros("Negro")
print(f"Color final del coche: {auto_juan.color_juan}")



#ejercicio 89
class RectanguloJuan:
    def __init__(self, ancho_david, alto_cuadros):
        self.ancho_david = ancho_david
        self.alto_cuadros = alto_cuadros

    def calcular_area_molina(self):
        area = self.ancho_david * self.alto_cuadros
        print(f"El área del rectángulo es: {area}")
        return area

rect_juan = RectanguloJuan(10, 5)
rect_juan.calcular_area_molina()


#ejercicio 90
class EstudianteCuadros:
    def __init__(self, nombre_juan, edad_david):
        self.nombre_juan = nombre_juan
        self.edad_david = edad_david

    def mostrar_informacion_molina(self):
        print(f"Nombre del estudiante: {self.nombre_juan}, Edad: {self.edad_david}")

alumno_david = EstudianteCuadros("Juan Cuadros", 22)
alumno_david.mostrar_informacion_molina()




