#EJERCICIO 11
for n in range(1, 11):
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")
    print()


#EJERCICIO 12
cont = 0
for i in range(1, 51):
    if i % 3 == 0:
        cont += 1
print(cont)

#EJERCICIO 13
n = int(input("Ingresa un número: "))
while n >= 0:
    print(n)
    n -= 1


#EJERCICIO 14
palabra = input("Palabra: ")
for letra in palabra:
    print(letra)


#EJERCICIO 15
palabra = input("Palabra: ")
contador = 0
for letra in palabra:
    contador += 1
print(contador)

#EJERCICIO 16
lista = [10, 20, 30, 40]
for num in lista:
    print(num)


#EJERCICIO 17
lista = [5, 8, 12, 20]
suma = 0
for num in lista:
    suma += num
print(suma)


#EJERCICIO 18
lista = [3, -1, 5, -6, 2]
positivos = 0
for num in lista:
    if num > 0:
        positivos += 1
print(positivos)

#EJERCICIO 19
lista = [3, -1, 5, -6, 2]
negativos = 0
for num in lista:
    if num < 0:
        negativos += 1
print(negativos)



#EJERCICIO 20
lista = [3, 5, 7, 9]
prom = sum(lista) / len(lista)
print(prom)
