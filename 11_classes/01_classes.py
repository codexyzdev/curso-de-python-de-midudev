##
# 01 - Clases y Objetos
#

""" La Programación Orientada a Objetos (POO) es un paradigma que organiza
    el código en "objetos" que tienen datos (atributos) y comportamientos (métodos).
    Una clase es como un plano/plantilla, y un objeto es una instancia de esa clase. """


# --- Clase más básica ---
class Perro:
    pass

mi_perro = Perro()
print(type(mi_perro))  # <class '__main__.Perro'>


# --- Clase con atributos y métodos ---
# __init__ es el constructor: se ejecuta al crear el objeto
# self es la referencia al propio objeto

class Perro:
    def __init__(self, nombre, raza, edad):
        self.nombre = nombre
        self.raza = raza
        self.edad = edad

    def ladrar(self):
        return f"{self.nombre} dice: ¡Guau!"

    def cumpleanios(self):
        self.edad += 1
        return f"{self.nombre} ahora tiene {self.edad} años"

    def descripcion(self):
        return f"{self.nombre} es un {self.raza} de {self.edad} años"

# Crear objetos (instancias)
firulais = Perro("Firulais", "Labrador", 3)
rex = Perro("Rex", "Pastor Alemán", 5)

print(firulais.descripcion())
print(rex.ladrar())
print(firulais.cumpleanios())


# --- Atributos de clase vs de instancia ---
class Coche:
    # Atributo de clase: compartido por TODAS las instancias
    ruedas = 4
    contador = 0

    def __init__(self, marca, modelo):
        # Atributos de instancia: únicos para cada objeto
        self.marca = marca
        self.modelo = modelo
        Coche.contador += 1

c1 = Coche("Toyota", "Corolla")
c2 = Coche("Honda", "Civic")
print(f"{c1.marca} tiene {c1.ruedas} ruedas")  # 4
print(f"{c2.marca} tiene {Coche.ruedas} ruedas")  # 4 (también por la clase)
print(f"Se han creado {Coche.contador} coches")  # 2


# --- Métodos especiales (dunder methods) ---
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector(x={self.x}, y={self.y})"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

v1 = Vector(2, 3)
v2 = Vector(5, 7)
v3 = v1 + v2
print(v1)  # Vector(2, 3)
print(v3)  # Vector(7, 10)
print(v1 == Vector(2, 3))  # True


# --- Herencia ---
# Una clase hereda atributos y métodos de otra

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        raise NotImplementedError("Las subclases deben implementar este método")

    def descripcion(self):
        return f"Soy {self.nombre}"

class Gato(Animal):
    def hablar(self):
        return f"{self.nombre} dice: ¡Miau!"

class Perro2(Animal):
    def hablar(self):
        return f"{self.nombre} dice: ¡Guau!"

# Polimorfismo: mismo método, distinto comportamiento
animales = [Gato("Michi"), Perro2("Rex"), Gato("Bigotes")]
for animal in animales:
    print(animal.hablar())


# --- Herencia múltiple ---
class Volador:
    def volar(self):
        return "Estoy volando"

class Nadador:
    def nadar(self):
        return "Estoy nadando"

class Pato(Volador, Nadador):
    pass

donald = Pato()
print(donald.volar())
print(donald.nadar())


# --- Encapsulamiento: atributos privados con __ ---
# Convención: _atributo (protegido), __atributo (privado)
class CuentaBancaria:
    def __init__(self, saldo):
        self.__saldo = saldo  # Privado: no se accede directamente

    @property
    def saldo(self):
        return self.__saldo

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            return cantidad
        raise ValueError("Cantidad inválida o saldo insuficiente")

cuenta = CuentaBancaria(1000)
print(cuenta.saldo)  # 1000 (usando el property)
cuenta.depositar(500)
print(cuenta.saldo)  # 1500
# print(cuenta.__saldo)  # AttributeError: es privado


# --- Métodos estáticos y de clase ---
class Matematica:
    PI = 3.14159

    @staticmethod
    def sumar(a, b):
        # No usa self ni cls
        return a + b

    @classmethod
    def area_circulo(cls, radio):
        # Recibe la clase como primer argumento
        return cls.PI * radio ** 2

print(Matematica.sumar(3, 5))  # 8
print(Matematica.area_circulo(10))  # 314.159
