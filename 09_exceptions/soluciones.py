###
# soluciones.py
# Soluciones a los ejercicios de Manejo de Excepciones
###

from os import system
if system("clear") != 0: system("cls")

# Ejercicio 1: División segura
def division_segura():
    try:
        a = float(input("Introduce el dividendo: "))
        b = float(input("Introduce el divisor: "))
        print(f"Resultado: {a / b}")
    except ValueError:
        print("Error: debes introducir números válidos")
    except ZeroDivisionError:
        print("Error: no puedes dividir entre cero")
    except Exception as e:
        print(f"Error inesperado: {e}")

# division_segura()  # Descomenta para probar

# Ejercicio 2: Acceso a lista
def acceso_lista():
    lista = [10, 20, 30, 40, 50]
    try:
        indice = int(input("Introduce un índice (0-4): "))
        print(f"Valor en posición {indice}: {lista[indice]}")
    except ValueError:
        print("Error: introduce un número entero")
    except IndexError:
        print(f"Error: el índice debe estar entre 0 y {len(lista) - 1}")

# acceso_lista()  # Descomenta para probar

# Ejercicio 3: Diccionario de usuarios
def buscar_usuario():
    usuarios = {
        "ana": "ana@gmail.com",
        "luis": "luis@yahoo.com",
        "maria": "maria@hotmail.com"
    }
    try:
        nombre = input("Introduce un nombre: ").lower()
        email = usuarios[nombre]
        print(f"El email de {nombre} es {email}")
    except KeyError:
        print(f"Error: el usuario '{nombre}' no existe")

# buscar_usuario()  # Descomenta para probar

# Ejercicio 4: Conversor de edad
class EdadInvalidaError(Exception):
    pass

def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise EdadInvalidaError(f"La edad {edad} no es válida (debe estar entre 0 y 120)")
        print(f"Tienes {edad} años")
    except ValueError:
        print("Error: debes introducir un número entero")
    except EdadInvalidaError as e:
        print(f"Error: {e}")

# pedir_edad()  # Descomenta para probar

# Ejercicio 5: Cajero automático
class SaldoInsuficienteError(Exception):
    pass

class CantidadInvalidaError(Exception):
    pass

class Cuenta:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def depositar(self, cantidad):
        if cantidad <= 0:
            raise CantidadInvalidaError("La cantidad a depositar debe ser positiva")
        self.saldo += cantidad
        print(f"Depósito realizado. Saldo actual: {self.saldo}")

    def retirar(self, cantidad):
        if cantidad <= 0:
            raise CantidadInvalidaError("La cantidad a retirar debe ser positiva")
        if cantidad > self.saldo:
            raise SaldoInsuficienteError(
                f"Saldo insuficiente. Tienes {self.saldo} y quieres sacar {cantidad}"
            )
        self.saldo -= cantidad
        print(f"Retiro realizado. Saldo actual: {self.saldo}")

# cuenta = Cuenta(100)
# try:
#     cuenta.retirar(50)
#     cuenta.retirar(200)
# except (SaldoInsuficienteError, CantidadInvalidaError) as e:
#     print(f"Operación rechazada: {e}")
