###
# exercises.py
# Ejercicios para practicar Clases y Objetos
###

from os import system
if system("clear") != 0: system("cls")

print("\nEjercicio 1: Clase Rectángulo")
print("Crea una clase Rectangulo con base y altura.")
print("Métodos: area(), perimetro(), y un método es_cuadrado() que devuelva True/False.")

### Completa aquí

print("--------------")

print("\nEjercicio 2: Clase Coche")
print("Crea una clase Coche con marca, modelo y km (kilometraje, inicia en 0).")
print("Métodos: conducir(km) que incremente el kilometraje,")
print("y un método __str__ que muestre una descripción legible.")

### Completa aquí

print("--------------")

print("\nEjercicio 3: Jerarquía de Empleados")
print("Crea una clase base Empleado con nombre y salario, y un método mostrar_info().")
print("Crea subclases Gerente (con departamento) y Desarrollador (con lenguaje).")
print("Ambas deben sobrescribir mostrar_info() con su información específica.")

### Completa aquí

print("--------------")

print("\nEjercicio 4: Clase Lista de Compras")
print("Crea una clase ListaCompras que internamente guarde una lista.")
print("Métodos: agregar(producto), eliminar(producto), mostrar() y total_items().")
print("Sobrescribe __len__ para poder hacer len(lista).")

### Completa aquí

print("--------------")

print("\nEjercicio 5: Sistema de figuras geométricas")
print("Crea una clase abstracta Figura con un método area() y perimetro() no implementados.")
print("Crea subclases Circulo (con radio), Cuadrado (con lado) y Triangulo (con base, altura, lado1, lado2, lado3).")
print("Crea una función que reciba una lista de figuras e imprima su área y perímetro.")

### Completa aquí
