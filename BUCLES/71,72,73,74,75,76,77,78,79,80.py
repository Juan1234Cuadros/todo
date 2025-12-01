#EJERCICIO 71
frase_david = input("Frase: ")
palabras_juan = frase_david.split()
print("Cantidad de palabras:", len(palabras_juan))



#EJERCICIO 72
notas_cuadros = [3.5, 4.0, 2.8, 4.5]
suma_juan = 0
for nota_molina in notas_cuadros:
    suma_juan += nota_molina
promedio_david = suma_juan / len(notas_cuadros)
print("Promedio:", promedio_david)


#EJERCICIO 73
for juan in range(1, 11):
    doble_cuadros = juan * 2
    print(doble_cuadros)


    #EJERCICIO 74
for david in range(1, 101):
    if david % 9 == 0:
        print(david)



#EJERCICIO 75
for cuadros in range(1, 6):
    cubo_juan = cuadros ** 3
    print(cubo_juan)



#EJERCICIO 76
numeros_molina = [1, 2, 3, 4, 5, 6]
pares_david = 0
for juan in numeros_molina:
    if juan % 2 == 0:
        pares_david += 1
print("Cantidad de pares:", pares_david)

#EJERCICIO 77
frase_cuadros = input("Frase: ")
contador_juan = 0
for letra_david in frase_cuadros:
    contador_juan += 1
print("Caracteres:", contador_juan)



#EJERCICIO 78
numero_molina = int(input("Número: "))
for juan in range(1, numero_molina + 1):
    if numero_molina % juan == 0:
        print(juan)



#EJERCICIO 79
suma_david = 0
for cuadros in range(1, 101):
    suma_david += cuadros
print("Suma total:", suma_david)