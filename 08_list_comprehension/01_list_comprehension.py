##
# 01 - List Comprehension
#

""" List Comprehension es una forma concisa de crear listas en Python.
    Permite transformar o filtrar elementos de una lista (o cualquier iterable)
    en una sola línea de código, en lugar de usar un bucle for tradicional. """

# --- Sin List Comprehension (forma tradicional) ---
numbers = [1, 2, 3, 4, 5]
squared = []
for n in numbers:
    squared.append(n ** 2)
print(squared)  # [1, 4, 9, 16, 25]

# --- Con List Comprehension ---
# Sintaxis: [expresion for item in iterable]
numbers = [1, 2, 3, 4, 5]
squared = [n ** 2 for n in numbers]
print(squared)  # [1, 4, 9, 16, 25]

# Más ejemplos básicos
# Convertir una lista de strings a mayúsculas
fruits = ["manzana", "pera", "naranja"]
upper_fruits = [fruit.upper() for fruit in fruits]
print(upper_fruits)  # ['MANZANA', 'PERA', 'NARANJA']

# Obtener la longitud de cada palabra
words = ["Python", "es", "genial"]
lengths = [len(word) for word in words]
print(lengths)  # [6, 2, 6]


# --- List Comprehension con condición (filtro) ---
# Sintaxis: [expresion for item in iterable if condicion]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Solo los números pares
evens = [n for n in numbers if n % 2 == 0]
print(evens)  # [2, 4, 6, 8, 10]

# Solo los números mayores que 5
greater_than_five = [n for n in numbers if n > 5]
print(greater_than_five)  # [6, 7, 8, 9, 10]

# Convertir a mayúscula SOLO las palabras que tengan más de 3 letras
words = ["hola", "Python", "es", "increíble", "yo"]
long_words = [w.upper() for w in words if len(w) > 3]
print(long_words)  # ['PYTHON', 'INCREÍBLE']


# --- List Comprehension con if-else (transformar y filtrar a la vez) ---
# Sintaxis: [expresion_if if condicion else expresion_else for item in iterable]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Marcar los pares como "par" y los impares como "impar"
labels = ["par" if n % 2 == 0 else "impar" for n in numbers]
print(labels)
# ['impar', 'par', 'impar', 'par', 'impar', 'par', 'impar', 'par', 'impar', 'par']


# --- List Comprehension anidada (matrices) ---
# Crear una matriz 3x3 con ceros
matrix = [[0 for _ in range(3)] for _ in range(3)]
print(matrix)  # [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# Aplanar una matriz (de 2D a 1D)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(flat)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]


# --- Comprensión de Diccionarios y Sets (bonus) ---
# Dict comprehension: {clave: valor for item in iterable}
fruits = ["manzana", "pera", "naranja"]
fruit_lengths = {fruit: len(fruit) for fruit in fruits}
print(fruit_lengths)  # {'manzana': 7, 'pera': 4, 'naranja': 7}

# Set comprehension: {expresion for item in iterable}
numbers = [1, 2, 2, 3, 3, 3, 4]
unique_squares = {n ** 2 for n in numbers}
print(unique_squares)  # {1, 4, 9, 16}


# --- Cuándo NO usar List Comprehension ---
# Si la lógica es muy compleja, es mejor usar un bucle for normal
# Ejemplo: no abuses de la comprensión, la legibilidad importa

# MAL (difícil de leer):
# result = [x**2 if x % 2 == 0 and x > 0 else -x if x < 0 else 0 for x in range(-10, 11) if x != 5]

# BIEN (usar for normal cuando se complica):
result = []
for x in range(-10, 11):
    if x == 5:
        continue
    if x < 0:
        result.append(-x)
    elif x % 2 == 0 and x > 0:
        result.append(x ** 2)
    else:
        result.append(0)
print(result)
