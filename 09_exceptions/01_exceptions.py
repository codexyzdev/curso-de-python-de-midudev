##
# 01 - Manejo de Excepciones
#

""" Una excepción es un error que ocurre DURANTE la ejecución del programa.
    Si no se maneja, el programa se detiene y muestra un traceback (error).
    Con try/except podemos capturar esos errores y responder de forma controlada. """


# --- Sin manejo de excepciones: el programa se rompe ---
# print(10 / 0)  # ZeroDivisionError: division by zero


# --- Estructura básica try / except ---

try:
    resultado = 10 / 0
    print(resultado)
except ZeroDivisionError:
    print("Error: no puedes dividir entre cero")

# El programa continúa ejecutándose después del bloque
print("El programa sigue vivo")


# --- Capturando el error para inspeccionarlo ---

try:
    numero = int("hola")
except ValueError as e:
    print(f"Error de valor: {e}")

# 'e' contiene el mensaje original del error


# --- Múltiples excepciones ---

try:
    valor = int(input("Introduce un número: "))
    resultado = 100 / valor
    print(f"100 / {valor} = {resultado}")
except ValueError:
    print("Debes introducir un número válido")
except ZeroDivisionError:
    print("No puedes dividir entre cero")


# --- Excepción genérica (captura cualquier error) ---
# Ojo: úsala con cuidado, mejor capturar excepciones específicas

try:
    lista = [1, 2, 3]
    print(lista[10])
except Exception as e:
    print(f"Algo salió mal: {e}")


# --- try / except / else / finally ---

# else: se ejecuta SOLO si NO ocurrió ninguna excepción
# finally: se ejecuta SIEMPRE, haya error o no

try:
    numero = int(input("Introduce un número: "))
except ValueError:
    print("Eso no es un número")
else:
    print(f"Has introducido el {numero}, ¡gracias!")
finally:
    print("Esto se ejecuta siempre (útil para cerrar archivos o conexiones)")


# --- Lanzar nuestras propias excepciones con raise ---

def validar_edad(edad):
    if edad < 0:
        raise ValueError("La edad no puede ser negativa")
    if edad > 120:
        raise ValueError("La edad no puede ser mayor a 120")
    return edad

try:
    validar_edad(-5)
except ValueError as e:
    print(f"Error de validación: {e}")


# --- Crear excepciones personalizadas ---

class SaldoInsuficienteError(Exception):
    """Excepción lanzada cuando no hay saldo suficiente."""
    def __init__(self, saldo, cantidad):
        self.saldo = saldo
        self.cantidad = cantidad
        super().__init__(f"No tienes saldo suficiente. Saldo: {saldo}, intentas sacar: {cantidad}")

class CuentaBancaria:
    def __init__(self, saldo_inicial=0):
        self.saldo = saldo_inicial

    def retirar(self, cantidad):
        if cantidad > self.saldo:
            raise SaldoInsuficienteError(self.saldo, cantidad)
        self.saldo -= cantidad
        return self.saldo

cuenta = CuentaBancaria(100)
try:
    cuenta.retirar(200)
except SaldoInsuficienteError as e:
    print(f"Operación rechazada: {e}")


# --- Excepciones comunes en Python ---
# SyntaxError      -> error de sintaxis (no se puede capturar, ocurre antes de ejecutar)
# TypeError        -> operación con tipo incorrecto ("a" + 1)
# ValueError       -> valor apropiado pero incorrecto (int("hola"))
# IndexError       -> índice fuera de rango
# KeyError         -> clave inexistente en un dict
# AttributeError   -> atributo/método inexistente
# ZeroDivisionError-> división entre cero
# FileNotFoundError-> archivo no encontrado
