#ejercicio 7
class ContadorMoreno:
    def contar(self, limite):
        for i in range(1, limite + 1):
            print(i)

Molina = ContadorMoreno()
Molina.contar(5)



#ejercicio 8
class ListaDavid:
    def __init__(self):
        self.elementos = []

    def agregar(self, elemento):
        self.elementos.append(elemento)

    def mostrar(self):
        print(self.elementos)

Juan = ListaDavid()
Juan.agregar("Python")
Juan.agregar("POO")
Juan.mostrar()



#ejercicio 9
class CuentaMoreno:
    def __init__(self, saldo):
        self.__saldo = saldo

    def mostrar_saldo(self):
        print("Saldo:", self.__saldo)

cuenta_molina = CuentaMoreno(5000)
cuenta_molina.mostrar_saldo()
