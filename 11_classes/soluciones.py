###
# soluciones.py
# Soluciones a los ejercicios de Clases y Objetos
###

import math
from os import system
if system("clear") != 0: system("cls")

# Ejercicio 1: Clase Rectángulo
class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

    def es_cuadrado(self):
        return self.base == self.altura

r = Rectangulo(5, 5)
print(f"Área: {r.area()}, Perímetro: {r.perimetro()}, ¿Es cuadrado? {r.es_cuadrado()}")


# Ejercicio 2: Clase Coche
class Coche:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.km = 0

    def conducir(self, km):
        if km < 0:
            raise ValueError("Los km no pueden ser negativos")
        self.km += km

    def __str__(self):
        return f"{self.marca} {self.modelo} con {self.km} km"

c = Coche("Toyota", "Corolla")
c.conducir(150)
c.conducir(300)
print(c)


# Ejercicio 3: Jerarquía de Empleados
class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def mostrar_info(self):
        return f"{self.nombre} - Salario: {self.salario}€"

class Gerente(Empleado):
    def __init__(self, nombre, salario, departamento):
        super().__init__(nombre, salario)
        self.departamento = departamento

    def mostrar_info(self):
        return f"{super().mostrar_info()} - Departamento: {self.departamento}"

class Desarrollador(Empleado):
    def __init__(self, nombre, salario, lenguaje):
        super().__init__(nombre, salario)
        self.lenguaje = lenguaje

    def mostrar_info(self):
        return f"{super().mostrar_info()} - Lenguaje: {self.lenguaje}"

equipo = [
    Gerente("Ana", 5000, "Ventas"),
    Desarrollador("Luis", 3500, "Python"),
    Desarrollador("María", 3800, "JavaScript")
]
for emp in equipo:
    print(emp.mostrar_info())


# Ejercicio 4: Lista de Compras
class ListaCompras:
    def __init__(self):
        self._items = []

    def agregar(self, producto):
        if producto not in self._items:
            self._items.append(producto)
            print(f"'{producto}' añadido")
        else:
            print(f"'{producto}' ya está en la lista")

    def eliminar(self, producto):
        if producto in self._items:
            self._items.remove(producto)
            print(f"'{producto}' eliminado")
        else:
            print(f"'{producto}' no está en la lista")

    def mostrar(self):
        print("Lista de compras:")
        for i, item in enumerate(self._items, 1):
            print(f"  {i}. {item}")

    def total_items(self):
        return len(self._items)

    def __len__(self):
        return len(self._items)

    def __str__(self):
        return f"Lista con {len(self)} productos"

lista = ListaCompras()
lista.agregar("Manzanas")
lista.agregar("Leche")
lista.agregar("Pan")
lista.mostrar()
print(f"Total: {lista.total_items()}")
print(f"len(lista) = {len(lista)}")
print(lista)


# Ejercicio 5: Sistema de figuras geométricas
class Figura:
    def area(self):
        raise NotImplementedError

    def perimetro(self):
        raise NotImplementedError

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2

    def perimetro(self):
        return 4 * self.lado

class Triangulo(Figura):
    def __init__(self, base, altura, lado1, lado2, lado3):
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3

    def area(self):
        return (self.base * self.altura) / 2

    def perimetro(self):
        return self.lado1 + self.lado2 + self.lado3

def mostrar_figuras(figuras):
    for f in figuras:
        print(f"{type(f).__name__}: área = {f.area():.2f}, perímetro = {f.perimetro():.2f}")

figuras = [
    Circulo(5),
    Cuadrado(4),
    Triangulo(6, 4, 5, 5, 6)
]
mostrar_figuras(figuras)
