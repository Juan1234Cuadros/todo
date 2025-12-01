#EJERCICIO 21

numeros_juan = [int(input("Número: ")) for _ in range(5)]
mayor_juan = max(numeros_juan)
print("El mayor es:", mayor_juan)

#EJERCICIO 22

numeros_cuadros = [int(input("Número: ")) for _ in range(5)]
menor_molina = min(numeros_cuadros)
print("El menor es:", menor_molina)



#EJERCICIO 23

numeros_cuadros = [int(input("Número: ")) for _ in range(5)]
menor_molina = min(numeros_cuadros)
print("El menor es:", menor_molina)



#EJERCICIO 24

for juan in range(1, 11):
    print(juan)
    

#EJERCICIO 25
for cuadros in range(1, 11):
    print(cuadros**2)


#EJERCICIO 26
numero_david = int(input("Número: "))
factorial_molina = 1
for i in range(1, numero_david + 1):
    factorial_molina *= i
print("Factorial:", factorial_molina)


#EJERCICIO 27
a_juan, b_david = 0, 1
for _ in range(10):
    print(a_juan)
    a_juan, b_david = b_david, a_juan + b_david



    #EJERCICIO 28
numero_cuadros = input("Número: ")
suma_molina = 0
for digito_juan in numero_cuadros:
    suma_molina += int(digito_juan)
print("Suma de dígitos:", suma_molina)



#EJERCICIO 29
numero_david = input("Número: ")
invertido_juan = numero_david[::-1]
print("Invertido:", invertido_juan)


#EJERCICIO 30
palabra_cuadros = input("Palabra: ").lower()
vocales_molina = 0
for letra_juan in palabra_cuadros:
    if letra_juan in "aeiou":
        vocales_molina += 1
print("Cantidad de vocales:", vocales_molina)
