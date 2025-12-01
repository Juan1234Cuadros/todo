#EJERCICIO 31
palabra_david = input("Palabra: ").lower()
consonantes_cuadros = 0
for letra_juan in palabra_david:
    if letra_juan.isalpha() and letra_juan not in "aeiou":
        consonantes_cuadros += 1
print("Consonantes:", consonantes_cuadros)



#EJERCICIO 32
for juan in range(1, 101):
    if juan % 3 == 0:
        print("Fizz")
    else:
        print(juan)



#EJERCICIO 33
for cuadros in range(1, 101):
    if cuadros % 5 == 0:
        print("Buzz")
    else:
        print(cuadros)



        #EJERCICIO 34
for molina in range(1, 101):
    if molina % 3 == 0 and molina % 5 == 0:
        print("FizzBuzz")
    elif molina % 3 == 0:
        print("Fizz")
    elif molina % 5 == 0:
        print("Buzz")
    else:
        print(molina)



#EJERCICIO 35
suma_juan = 0
numero_david = int(input("Número: "))
while numero_david != 0:
    suma_juan += numero_david
    numero_david = int(input("Número: "))
print("Suma total:", suma_juan)



#EJERCICIO 36
palabra_cuadros = input("Palabra: ")
invertida_juan = palabra_cuadros[::-1]
print("Invertida:", invertida_juan)


#EJERCICIO 37
numeros_david = [3, 4, 7, 8, 10]
for juan in numeros_david:
    if juan % 2 == 0:
        print(juan)



#EJERCICIO 38
numeros_cuadros = [3, 4, 7, 8, 10]
for david in numeros_cuadros:
    if david % 2 != 0:
        print(david)



#EJERCICIO 39
numero_juan = int(input("Número: "))
for cuadros in range(1, numero_juan + 1):
    if numero_juan % cuadros == 0:
        print(cuadros)

        #EJERCICIO 40
numero_david = int(input("Número: "))
es_primo_molina = True
for juan in range(2, numero_david):
    if numero_david % juan == 0:
        es_primo_molina = False
        break
print("Primo" if es_primo_molina else "No primo")
