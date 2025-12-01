#ejercicio 92
producto_david = 1
for cuadros in range(1, 6):
    producto_david *= cuadros
print("Producto:", producto_david)


#ejercicio 93
frase_molina = input("Frase: ")
espacios_juan = 0
for caracter_david in frase_molina:
    if caracter_david == " ":
        espacios_juan += 1
print("Espacios:", espacios_juan)



#ejercicio 94
for cuadros in range(1, 11):
    print(cuadros, cuadros ** 2)

    #ejercicio 95
suma_juan = 0
for i_david in range(5):
    numero_cuadros = int(input("Número: "))
    suma_juan += numero_cuadros
promedio_molina = suma_juan / 5
print("Promedio:", promedio_molina)



#ejercicio 96
numero_juan = input("Número: ")
for cuadros in numero_juan:
    if int(cuadros) % 2 == 0:
        print(cuadros)



#ejercicio 97
suma_david = 0
for molina in range(10, 21):
    suma_david += molina
print("Suma:", suma_david)

#ejercicio 98
palabra_juan = input("Palabra: ").lower()
contador_cuadros = 0
for letra_david in palabra_juan:
    if letra_david == "a":
        contador_cuadros += 1
print("Letras 'a':", contador_cuadros)



#ejercicio 99
for molina in range(2, 13, 2):
    cuadrado_juan = molina ** 2
    print(cuadrado_juan)




#ejercicio 100
for david in range(3):
    for cuadros in range(1, 6):
        print(cuadros, end=" ")
    print()