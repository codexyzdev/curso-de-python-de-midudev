###
# exercises.py
# Ejercicios para practicar Manejo de Excepciones
###

from os import system
if system("clear") != 0: system("cls")

print("\nEjercicio 1: División segura")
print("Pide al usuario dos números e intenta dividirlos.")
print("Maneja los casos: que no introduzca números y que el divisor sea 0.")

### Completa aquí

print("--------------")

print("\nEjercicio 2: Acceso a lista")
print("Dada la lista [10, 20, 30, 40, 50], pide al usuario un índice")
print("e imprime el valor en esa posición. Maneja el caso de índice fuera de rango.")

lista = [10, 20, 30, 40, 50]

### Completa aquí

print("--------------")

print("\nEjercicio 3: Diccionario de usuarios")
print("Tienes un diccionario de usuarios. Pide al usuario un nombre y muestra su email.")
print("Si el usuario no existe, muestra un mensaje de error controlado.")

usuarios = {
    "ana": "ana@gmail.com",
    "luis": "luis@yahoo.com",
    "maria": "maria@hotmail.com"
}

### Completa aquí

print("--------------")

print("\nEjercicio 4: Conversor de edad")
print("Pide al usuario su edad. Si introduce algo que no sea un número entero positivo,")
print("lanza una excepción personalizada con un mensaje claro.")

### Completa aquí

print("--------------")

print("\nEjercicio 5: Cajero automático")
print("Crea una clase Cuenta con métodos depositar y retirar.")
print("Retirar debe lanzar una excepción personalizada si el saldo es insuficiente")
print("o si la cantidad es negativa.")

### Completa aquí
