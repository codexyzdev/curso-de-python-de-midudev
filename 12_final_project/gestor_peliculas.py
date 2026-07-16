##
# Proyecto Final: Gestor de Películas y Series
#
# Combina todo lo aprendido:
#  - Clases y objetos
#  - Herencia y encapsulamiento
#  - Manejo de excepciones (try/except, raise, excepciones custom)
#  - Archivos JSON para persistir los datos
#  - List Comprehension para filtrar y transformar datos
#

import json
from pathlib import Path
from statistics import mean


# ============================================================
# EXCEPCIONES PERSONALIZADAS
# ============================================================

class CatalogoError(Exception):
    """Error base del catálogo."""
    pass

class PeliculaNoEncontradaError(CatalogoError):
    """Se lanza cuando no se encuentra una película por su título."""
    pass

class PeliculaDuplicadaError(CatalogoError):
    """Se lanza cuando se intenta añadir una película que ya existe."""
    pass

class PuntuacionInvalidaError(CatalogoError):
    """Se lanza cuando la puntuación no está entre 0 y 10."""
    pass


# ============================================================
# CLASES
# ============================================================

class Pelicula:
    """Representa una película del catálogo."""

    def __init__(self, titulo, director, anio, genero, puntuacion=None):
        self.titulo = titulo
        self.director = director
        self.anio = anio
        self.genero = genero
        self.puntuacion = puntuacion  # None si no se ha valorado

    def valorar(self, puntuacion):
        """Asigna una puntuación de 0 a 10."""
        if not 0 <= puntuacion <= 10:
            raise PuntuacionInvalidaError(
                f"La puntuación debe estar entre 0 y 10 (recibido: {puntuacion})"
            )
        self.puntuacion = puntuacion

    def to_dict(self):
        """Convierte la película a diccionario (para guardar en JSON)."""
        return {
            "titulo": self.titulo,
            "director": self.director,
            "anio": self.anio,
            "genero": self.genero,
            "puntuacion": self.puntuacion
        }

    @classmethod
    def from_dict(cls, data):
        """Crea una película desde un diccionario (al leer del JSON)."""
        return cls(
            titulo=data["titulo"],
            director=data["director"],
            anio=data["anio"],
            genero=data["genero"],
            puntuacion=data.get("puntuacion")
        )

    def __str__(self):
        puntuacion = f" - {self.puntuacion}/10" if self.puntuacion is not None else " - sin valorar"
        return f"{self.titulo} ({self.anio}) de {self.director} [{self.genero}]{puntuacion}"


class Catalogo:
    """Gestiona una colección de películas con persistencia en JSON."""

    RUTA_ARCHIVO = Path("12_final_project/catalogo.json")

    def __init__(self):
        self.peliculas: list[Pelicula] = []
        self.cargar()

    # --- Persistencia ---

    def cargar(self):
        """Carga las películas desde el archivo JSON."""
        if self.RUTA_ARCHIVO.exists():
            with open(self.RUTA_ARCHIVO, "r", encoding="utf-8") as f:
                datos = json.load(f)
            # List comprehension: convertir cada dict a una Pelicula
            self.peliculas = [Pelicula.from_dict(d) for d in datos]

    def guardar(self):
        """Guarda las películas en el archivo JSON."""
        self.RUTA_ARCHIVO.parent.mkdir(parents=True, exist_ok=True)
        with open(self.RUTA_ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(
                [p.to_dict() for p in self.peliculas],  # list comprehension
                f,
                indent=2,
                ensure_ascii=False
            )

    # --- Operaciones CRUD ---

    def anadir(self, pelicula: Pelicula):
        """Añade una película al catálogo."""
        titulos = [p.titulo.lower() for p in self.peliculas]
        if pelicula.titulo.lower() in titulos:
            raise PeliculaDuplicadaError(f"'{pelicula.titulo}' ya está en el catálogo")
        self.peliculas.append(pelicula)
        self.guardar()

    def eliminar(self, titulo: str):
        """Elimina una película por título."""
        pelicula = self.buscar(titulo)
        self.peliculas.remove(pelicula)
        self.guardar()

    def buscar(self, titulo: str) -> Pelicula:
        """Busca una película por título (case-insensitive)."""
        resultado = [p for p in self.peliculas if p.titulo.lower() == titulo.lower()]
        if not resultado:
            raise PeliculaNoEncontradaError(f"No se encontró '{titulo}'")
        return resultado[0]

    def valorar(self, titulo: str, puntuacion: float):
        """Valora una película existente."""
        pelicula = self.buscar(titulo)
        pelicula.valorar(puntuacion)
        self.guardar()

    # --- Consultas con list comprehension ---

    def listar_todas(self) -> list[Pelicula]:
        return list(self.peliculas)

    def listar_por_genero(self, genero: str) -> list[Pelicula]:
        return [p for p in self.peliculas if p.genero.lower() == genero.lower()]

    def listar_valoradas(self) -> list[Pelicula]:
        return [p for p in self.peliculas if p.puntuacion is not None]

    def listar_top(self, n: int = 5) -> list[Pelicula]:
        return sorted(self.peliculas, key=lambda p: p.puntuacion or 0, reverse=True)[:n]

    def listar_por_director(self, director: str) -> list[Pelicula]:
        return [p for p in self.peliculas if director.lower() in p.director.lower()]

    # --- Estadísticas ---

    def estadisticas(self) -> dict:
        """Calcula estadísticas del catálogo."""
        valoradas = self.listar_valoradas()
        if not valoradas:
            return {"total": len(self.peliculas), "valoradas": 0}

        puntuaciones = [p.puntuacion for p in valoradas]
        return {
            "total": len(self.peliculas),
            "valoradas": len(valoradas),
            "media": round(mean(puntuaciones), 2),
            "maxima": max(puntuaciones),
            "minima": min(puntuaciones)
        }


# ============================================================
# INTERFAZ DE USUARIO (consola)
# ============================================================

def leer_texto(mensaje, obligatorio=True):
    while True:
        valor = input(mensaje).strip()
        if valor or not obligatorio:
            return valor
        print("Este campo es obligatorio")


def leer_entero(mensaje, minimo=None, maximo=None):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"Debe ser mayor o igual a {minimo}")
                continue
            if maximo is not None and valor > maximo:
                print(f"Debe ser menor o igual a {maximo}")
                continue
            return valor
        except ValueError:
            print("Introduce un número entero válido")


def leer_float(mensaje, minimo=None, maximo=None):
    while True:
        try:
            valor = float(input(mensaje).replace(",", "."))
            if minimo is not None and valor < minimo:
                print(f"Debe ser mayor o igual a {minimo}")
                continue
            if maximo is not None and valor > maximo:
                print(f"Debe ser menor o igual a {maximo}")
                continue
            return valor
        except ValueError:
            print("Introduce un número válido")


def mostrar_peliculas(peliculas):
    if not peliculas:
        print("  (sin resultados)")
        return
    for i, p in enumerate(peliculas, 1):
        print(f"  {i}. {p}")


def menu():
    catalogo = Catalogo()

    # Datos de ejemplo si está vacío
    if not catalogo.listar_todas():
        ejemplos = [
            Pelicula("El Padrino", "Francis Ford Coppola", 1972, "Drama", 9.2),
            Pelicula("Pulp Fiction", "Quentin Tarantino", 1994, "Crimen", 8.9),
            Pelicula("Interestelar", "Christopher Nolan", 2014, "Ciencia ficción", 8.6),
            Pelicula("Parásitos", "Bong Joon-ho", 2019, "Thriller", 8.5),
            Pelicula("El viaje de Chihiro", "Hayao Miyazaki", 2001, "Animación", 8.6),
        ]
        for p in ejemplos:
            try:
                catalogo.anadir(p)
            except PeliculaDuplicadaError:
                pass

    opciones = {
        "1": ("Añadir película", accion_anadir),
        "2": ("Eliminar película", accion_eliminar),
        "3": ("Buscar por título", accion_buscar),
        "4": ("Valorar película", accion_valorar),
        "5": ("Listar todas", accion_listar_todas),
        "6": ("Filtrar por género", accion_filtrar_genero),
        "7": ("Filtrar por director", accion_filtrar_director),
        "8": ("Top mejor valoradas", accion_top),
        "9": ("Ver estadísticas", accion_estadisticas),
        "0": ("Salir", None)
    }

    while True:
        print("\n" + "=" * 50)
        print(" GESTOR DE PELÍCULAS ".center(50, "="))
        print("=" * 50)
        for clave, (texto, _) in opciones.items():
            print(f"  {clave}. {texto}")

        opcion = input("\nElige una opción: ").strip()

        if opcion == "0":
            print("¡Hasta pronto!")
            break

        if opcion in opciones and opciones[opcion][1]:
            try:
                opciones[opcion][1](catalogo)
            except CatalogoError as e:
                print(f"Error: {e}")
            except KeyboardInterrupt:
                print("\nOperación cancelada")
            except Exception as e:
                print(f"Error inesperado: {e}")
        else:
            print("Opción no válida")


# --- Acciones del menú ---

def accion_anadir(catalogo):
    titulo = leer_texto("Título: ")
    director = leer_texto("Director: ")
    anio = leer_entero("Año: ", 1888, 2100)
    genero = leer_texto("Género: ")
    pelicula = Pelicula(titulo, director, anio, genero)
    catalogo.anadir(pelicula)
    print(f"'{titulo}' añadida al catálogo")


def accion_eliminar(catalogo):
    titulo = leer_texto("Título a eliminar: ")
    catalogo.eliminar(titulo)
    print(f"'{titulo}' eliminada")


def accion_buscar(catalogo):
    titulo = leer_texto("Título a buscar: ")
    pelicula = catalogo.buscar(titulo)
    print(f"Encontrada: {pelicula}")


def accion_valorar(catalogo):
    titulo = leer_texto("Título a valorar: ")
    puntuacion = leer_float("Puntuación (0-10): ", 0, 10)
    catalogo.valorar(titulo, puntuacion)
    print(f"'{titulo}' valorada con {puntuacion}/10")


def accion_listar_todas(catalogo):
    print("\n--- Todas las películas ---")
    mostrar_peliculas(catalogo.listar_todas())


def accion_filtrar_genero(catalogo):
    genero = leer_texto("Género: ")
    print(f"\n--- Películas de género '{genero}' ---")
    mostrar_peliculas(catalogo.listar_por_genero(genero))


def accion_filtrar_director(catalogo):
    director = leer_texto("Director: ")
    print(f"\n--- Películas de '{director}' ---")
    mostrar_peliculas(catalogo.listar_por_director(director))


def accion_top(catalogo):
    n = leer_entero("¿Cuántas quieres ver? (1-20): ", 1, 20)
    print(f"\n--- Top {n} mejor valoradas ---")
    mostrar_peliculas(catalogo.listar_top(n))


def accion_estadisticas(catalogo):
    stats = catalogo.estadisticas()
    print("\n--- Estadísticas del catálogo ---")
    for clave, valor in stats.items():
        print(f"  {clave.capitalize()}: {valor}")


# ============================================================
# PUNTO DE ENTRADA
# ============================================================

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\n\nPrograma terminado por el usuario")
