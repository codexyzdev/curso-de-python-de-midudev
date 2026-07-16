##
# 01 - Manejo de Archivos
#

""" Python permite leer y escribir archivos de forma sencilla.
    Se usa la función open() con un modo (lectura, escritura, append...).
    Es IMPORTANTÍSIMO cerrar el archivo después de usarlo. """


# --- Forma moderna: with (recomendada) ---
# Cierra el archivo automáticamente al salir del bloque

# Escribir en un archivo
with open("10_files/saludo.txt", "w", encoding="utf-8") as f:
    f.write("Hola, mundo!\n")
    f.write("Esta es la segunda línea\n")
    f.write("Y esta es la tercera\n")

# Leer todo el contenido
with open("10_files/saludo.txt", "r", encoding="utf-8") as f:
    contenido = f.read()
print("--- read() ---")
print(contenido)

# Leer línea por línea con readlines()
with open("10_files/saludo.txt", "r", encoding="utf-8") as f:
    lineas = f.readlines()
print("--- readlines() ---")
print(lineas)

# Leer línea por línea iterando (más eficiente para archivos grandes)
print("--- iterando ---")
with open("10_files/saludo.txt", "r", encoding="utf-8") as f:
    for i, linea in enumerate(f, start=1):
        print(f"Línea {i}: {linea.rstrip()}")


# --- Modos de apertura ---
# "r" -> lectura (por defecto). Falla si el archivo no existe
# "w" -> escritura. CREA el archivo o LO SOBREESCRIBE si existe
# "a" -> append. Añade al final, conserva lo anterior
# "x" -> crear. Falla si el archivo ya existe
# "r+" -> lectura y escritura
# "b" -> modo binario (para imágenes, pdfs, etc.)


# --- Modo append (añadir al final) ---
with open("10_files/saludo.txt", "a", encoding="utf-8") as f:
    f.write("Línea añadida con append\n")


# --- Forma clásica (no recomendada) ---
# Si olvidas close(), el archivo queda abierto y puedes perder datos
f = open("10_files/saludo.txt", "r", encoding="utf-8")
contenido = f.read()
print(contenido)
f.close()  # IMPORTANTE cerrar manualmente


# --- Manejo de errores con archivos ---
try:
    with open("archivo_inexistente.txt", "r", encoding="utf-8") as f:
        contenido = f.read()
except FileNotFoundError:
    print("El archivo no existe")


# --- Trabajar con JSON ---
import json

# Escribir un diccionario a JSON
data = {
    "nombre": "Ana",
    "edad": 30,
    "lenguajes": ["Python", "JavaScript", "Go"],
    "activo": True
}

with open("10_files/usuario.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Leer JSON desde archivo
with open("10_files/usuario.json", "r", encoding="utf-8") as f:
    usuario = json.load(f)
print(usuario)
print(f"Nombre: {usuario['nombre']}, lenguajes: {usuario['lenguajes']}")


# --- Trabajar con CSV ---
import csv

# Escribir CSV
productos = [
    ["nombre", "precio", "stock"],
    ["Manzana", 1.20, 50],
    ["Pera", 0.95, 30],
    ["Naranja", 1.50, 25]
]

with open("10_files/productos.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(productos)

# Leer CSV como diccionarios
with open("10_files/productos.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"{row['nombre']}: {row['precio']}€ (stock: {row['stock']})")


# --- Pathlib: forma moderna y orientada a objetos ---
from pathlib import Path

ruta = Path("10_files/saludo.txt")
print(f"¿Existe? {ruta.exists()}")
print(f"Es archivo: {ruta.is_file()}")
print(f"Nombre: {ruta.name}")
print(f"Extensión: {ruta.suffix}")
print(f"Directorio padre: {ruta.parent}")

# Leer con pathlib
contenido = ruta.read_text(encoding="utf-8")
print(contenido)

# Escribir con pathlib
ruta.write_text("Sobreescrito con pathlib\n", encoding="utf-8")

# Listar archivos de un directorio
print("\nArchivos en 10_files:")
for archivo in Path("10_files").iterdir():
    if archivo.is_file():
        print(f"  - {archivo.name}")
