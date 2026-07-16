###
# soluciones.py
# Soluciones a los ejercicios de Manejo de Archivos
###

import json
import csv
import shutil
from pathlib import Path
from os import system
if system("clear") != 0: system("cls")

# Ejercicio 1: Diario personal
def diario_personal():
    entrada = input("Escribe tu entrada del diario: ")
    with open("10_files/diario.txt", "a", encoding="utf-8") as f:
        f.write(entrada + "\n")
    print("\n--- Contenido del diario ---")
    with open("10_files/diario.txt", "r", encoding="utf-8") as f:
        print(f.read())

# diario_personal()  # Descomenta para probar


# Ejercicio 2: Contador de palabras
def contador_palabras():
    # Primero creamos un archivo de ejemplo
    Path("10_files/ejemplo.txt").write_text(
        "Python es un lenguaje de programación.\n"
        "Es muy popular y versátil.\n"
        "Se usa para muchas cosas: web, datos, IA.",
        encoding="utf-8"
    )

    archivo = Path("10_files/ejemplo.txt")
    contenido = archivo.read_text(encoding="utf-8")

    num_lineas = len(contenido.splitlines())
    num_palabras = len(contenido.split())
    num_caracteres = len(contenido)

    print(f"Líneas: {num_lineas}")
    print(f"Palabras: {num_palabras}")
    print(f"Caracteres: {num_caracteres}")

contador_palabras()


# Ejercicio 3: Lista de tareas en JSON
ARCHIVO_TAREAS = "10_files/tareas.json"

def cargar_tareas():
    if Path(ARCHIVO_TAREAS).exists():
        with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_tareas(tareas):
    with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as f:
        json.dump(tareas, f, indent=2, ensure_ascii=False)

def menu_tareas():
    while True:
        print("\n--- Lista de tareas ---")
        print("1. Añadir tarea")
        print("2. Marcar como completada")
        print("3. Ver todas las tareas")
        print("4. Salir")
        opcion = input("Opción: ")

        tareas = cargar_tareas()

        if opcion == "1":
            desc = input("Descripción de la tarea: ")
            tareas.append({"descripcion": desc, "completada": False})
            guardar_tareas(tareas)
            print("Tarea añadida")
        elif opcion == "2":
            for i, t in enumerate(tareas):
                estado = "✓" if t["completada"] else " "
                print(f"{i + 1}. [{estado}] {t['descripcion']}")
            idx = int(input("Número de tarea a completar: ")) - 1
            if 0 <= idx < len(tareas):
                tareas[idx]["completada"] = True
                guardar_tareas(tareas)
                print("Tarea completada")
        elif opcion == "3":
            for i, t in enumerate(tareas):
                estado = "✓" if t["completada"] else " "
                print(f"{i + 1}. [{estado}] {t['descripcion']}")
        elif opcion == "4":
            break

# menu_tareas()  # Descomenta para probar


# Ejercicio 4: Agenda de contactos en CSV
ARCHIVO_AGENDA = "10_files/agenda.csv"

def cargar_agenda():
    if not Path(ARCHIVO_AGENDA).exists():
        return []
    with open(ARCHIVO_AGENDA, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def guardar_agenda(contactos):
    with open(ARCHIVO_AGENDA, "w", encoding="utf-8", newline="") as f:
        campos = ["nombre", "telefono", "email"]
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(contactos)

def menu_agenda():
    while True:
        print("\n--- Agenda ---")
        print("1. Añadir contacto")
        print("2. Buscar por nombre")
        print("3. Listar todos")
        print("4. Eliminar contacto")
        print("5. Salir")
        opcion = input("Opción: ")

        contactos = cargar_agenda()

        if opcion == "1":
            contactos.append({
                "nombre": input("Nombre: "),
                "telefono": input("Teléfono: "),
                "email": input("Email: ")
            })
            guardar_agenda(contactos)
        elif opcion == "2":
            nombre = input("Nombre a buscar: ").lower()
            for c in contactos:
                if nombre in c["nombre"].lower():
                    print(c)
        elif opcion == "3":
            for c in contactos:
                print(f"{c['nombre']} - {c['telefono']} - {c['email']}")
        elif opcion == "4":
            nombre = input("Nombre a eliminar: ").lower()
            contactos = [c for c in contactos if nombre not in c["nombre"].lower()]
            guardar_agenda(contactos)
        elif opcion == "5":
            break

# menu_agenda()  # Descomenta para probar


# Ejercicio 5: Copia de seguridad
def copiar_archivo(origen, destino):
    try:
        shutil.copy(origen, destino)
        print(f"Archivo copiado de {origen} a {destino}")
    except FileNotFoundError:
        print(f"Error: el archivo {origen} no existe")

# copiar_archivo("10_files/ejemplo.txt", "10_files/ejemplo_copia.txt")
