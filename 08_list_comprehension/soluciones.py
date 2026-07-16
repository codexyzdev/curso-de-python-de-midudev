###
# soluciones.py
# Soluciones a los ejercicios de List Comprehension
###

from os import system
if system("clear") != 0: system("cls")

# Ejercicio 1: Cuadrados
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cuadrados = [n ** 2 for n in numeros]
print("Ejercicio 1:", cuadrados)

# Ejercicio 2: Palabras con 5 o más letras
palabras = ["sol", "python", "casa", "programar", "ia", "lista", "bucle"]
largas = [p for p in palabras if len(p) >= 5]
print("Ejercicio 2:", largas)

# Ejercicio 3: Temperaturas
celsius = [-10, -5, 0, 5, 10, 15, 20, 25, 30]
fahrenheit = [c * 9/5 + 32 if c >= 0 else None for c in celsius]
print("Ejercicio 3:", fahrenheit)

# Ejercicio 4: Diccionario de cuadrados de pares
cuadrados_pares = {n: n ** 2 for n in range(1, 21) if n % 2 == 0}
print("Ejercicio 4:", cuadrados_pares)

# Ejercicio 5: Aplanar matriz
matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
plana = [num for fila in matriz for num in fila]
print("Ejercicio 5:", plana)

# Ejercicio 6: Vocales únicas
frase = "Python es un lenguaje de programación increíble"
vocales = {c.lower() for c in frase if c.lower() in "aeiou"}
print("Ejercicio 6:", vocales)

# Ejercicio 7: FizzBuzz
fizzbuzz = [
    "FizzBuzz" if n % 15 == 0
    else "Fizz" if n % 3 == 0
    else "Buzz" if n % 5 == 0
    else n
    for n in range(1, 31)
]
print("Ejercicio 7:", fizzbuzz)
