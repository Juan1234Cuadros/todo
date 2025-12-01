# Ejercicio 74
class InversorTextoCuadros:
    def __init__(self, texto_juan):
        self.texto_juan = texto_juan

    def invertir_david(self):
        texto_invertido_molina = self.texto_juan[::-1]
        print(f"Texto original: {self.texto_juan}")
        print(f"Texto invertido: {texto_invertido_molina}")
        return texto_invertido_molina

texto_cuadros = InversorTextoCuadros("Juan David")
texto_cuadros.invertir_david()



# Ejercicio 75
class NumeroPrimoJuan:
    def __init__(self, numero_cuadros):
        self.numero_cuadros = numero_cuadros

    def es_primo_david(self):
        if self.numero_cuadros < 2:
            print(f"El número {self.numero_cuadros} no es primo.")
            return False
        for i_molina in range(2, int(self.numero_cuadros ** 0.5) + 1):
            if self.numero_cuadros % i_molina == 0:
                print(f"El número {self.numero_cuadros} no es primo.")
                return False
        print(f"El número {self.numero_cuadros} es primo.")
        return True

num_juan = NumeroPrimoJuan(17)
num_juan.es_primo_david()



# Ejercicio 96
class ContadorParesCuadros:
    def __init__(self, lista_juan):
        self.lista_juan = lista_juan

    def contar_pares_david(self):
        contador_molina = 0
        for numero_cuadros in self.lista_juan:
            if numero_cuadros % 2 == 0:
                contador_molina += 1
        print(f"En la lista {self.lista_juan} hay {contador_molina} números pares.")
        return contador_molina

numeros_juan = ContadorParesCuadros([1, 2, 3, 4, 5, 6, 8, 9])
numeros_juan.contar_pares_david()
