###
# exercises.py
# Ejercicios para practicar List Comprehension
###

from os import system
if system("clear") != 0: system("cls")

print("\nEjercicio 1: Cuadrados")
print("Dada la lista [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],")
print("crea una nueva lista con el cuadrado de cada número usando list comprehension.")

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

### Completa aquí

print("--------------")

print("\nEjercicio 2: Filtrar palabras cortas")
print("Dada la lista de palabras, crea una nueva lista SOLO con las que tengan 5 o más letras.")

palabras = ["sol", "python", "casa", "programar", "ia", "lista", "bucle"]

### Completa aquí

print("--------------")

print("\nEjercicio 3: Temperaturas")
print("Tienes estas temperaturas en Celsius. Convierte solo las mayores o iguales a 0 a Fahrenheit")
print("(F = C * 9/5 + 32) usando list comprehension. Las negativas déjalas como None.")

celsius = [-10, -5, 0, 5, 10, 15, 20, 25, 30]

### Completa aquí

print("--------------")

print("\nEjercicio 4: Diccionario de cuadrados")
print("Crea un diccionario donde la clave sea el número y el valor su cuadrado,")
print("solo para los números pares del 1 al 20, usando dict comprehension.")

### Completa aquí

print("--------------")

print("\nEjercicio 5: Aplanar matriz")
print("Aplana la siguiente matriz (de lista de listas a una sola lista) usando list comprehension anidada.")

matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]

### Completa aquí

print("--------------")

print("\nEjercicio 6: Vocales únicas")
print("Dada una frase, obtén el conjunto (set) de las vocales únicas que aparecen en ella.")

frase = "Python es un lenguaje de programación increíble"

### Completa aquí

print("--------------")

print("\nEjercicio 7: FizzBuzz con List Comprehension")
print("Crea una lista del 1 al 30 donde:")
print("- Si el número es múltiplo de 3 y 5 -> 'FizzBuzz'")
print("- Si solo es múltiplo de 3 -> 'Fizz'")
print("- Si solo es múltiplo de 5 -> 'Buzz'")
print("- Si no, el número.")

### Completa aquí
