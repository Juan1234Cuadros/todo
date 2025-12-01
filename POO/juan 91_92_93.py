#ejercicio 91
class NotasJuan:
    def __init__(self, nota1_david, nota2_cuadros, nota3_molina):
        self.nota1_david = nota1_david
        self.nota2_cuadros = nota2_cuadros
        self.nota3_molina = nota3_molina

    def calcular_promedio_juan(self):
        promedio = (self.nota1_david + self.nota2_cuadros + self.nota3_molina) / 3
        print(f"El promedio de Juan David Cuadros Molina es: {promedio:.2f}")
        return promedio

notas_alumno = NotasJuan(4.0, 3.5, 4.5)
notas_alumno.calcular_promedio_juan()


#ejercicio 92
class TemperaturaDavid:
    def __init__(self, celsius_juan):
        self.celsius_juan = celsius_juan

    def convertir_a_fahrenheit_cuadros(self):
        fahrenheit_molina = (self.celsius_juan * 9/5) + 32
        print(f"{self.celsius_juan}°C equivalen a {fahrenheit_molina}°F")
        return fahrenheit_molina

temp_juan = TemperaturaDavid(25)
temp_juan.convertir_a_fahrenheit_cuadros()



#ejercicio 93
class ContadorVocalesJuan:
    def __init__(self, palabra_david):
        self.palabra_david = palabra_david.lower()

    def contar_vocales_cuadros(self):
        contador_molina = 0
        for letra_juan in self.palabra_david:
            if letra_juan in "aeiou":
                contador_molina += 1
        print(f"La palabra '{self.palabra_david}' tiene {contador_molina} vocales.")
        return contador_molina

palabra_juan = ContadorVocalesJuan("Programacion")
palabra_juan.contar_vocales_cuadros()
