#ejercicio 85
class AnimalJuan:
    def sonido(self):
        print("Sonido genérico de animal")

class PerroDavid(AnimalJuan):
    def sonido(self):
        print("Guau Guau, soy un perro llamado Juan")

perro_molina = PerroDavid()
perro_molina.sonido()



#ejercicio 86
class CalculadoraCuadros:
    def sumar_juan(self, a, b):
        resultado = a + b
        print(f"{a} + {b} = {resultado}")
        return resultado

    def restar_david(self, a, b):
        resultado = a - b
        print(f"{a} - {b} = {resultado}")
        return resultado

calc_molina = CalculadoraCuadros()
calc_molina.sumar_juan(10, 5)
calc_molina.restar_david(10, 5)



#ejercicio 87}
class CuentaBancariaJuan:
    def __init__(self, titular_cuadros, saldo_david=0):
        self.titular_cuadros = titular_cuadros
        self.saldo_david = saldo_david

    def depositar_juan(self, monto):
        self.saldo_david += monto
        print(f"Depósito de {monto} realizado. Nuevo saldo: {self.saldo_david}")

    def retirar_molina(self, monto):
        if monto <= self.saldo_david:
            self.saldo_david -= monto
            print(f"Retiro de {monto} realizado. Saldo restante: {self.saldo_david}")
        else:
            print("Fondos insuficientes")

    def mostrar_saldo(self):
        print(f"Saldo actual de {self.titular_cuadros}: {self.saldo_david}")

cuenta_molina = CuentaBancariaJuan("Juan", 1000)
cuenta_molina.depositar_juan(500)
cuenta_molina.retirar_molina(300)
cuenta_molina.mostrar_saldo()




