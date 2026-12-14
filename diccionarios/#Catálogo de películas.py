#Catálogo de películas
catalogo = [
    {"titulo": "Inception", "director": "Christopher Nolan", "anio": 2010, "genero": "Ciencia Ficción", "duracion": 148},
    {"titulo": "Parasite", "director": "Bong Joon-ho", "anio": 2019, "genero": "Drama", "duracion": 132},
    {"titulo": "Interstellar", "director": "Christopher Nolan", "anio": 2014, "genero": "Ciencia Ficción", "duracion": 169},
    {"titulo": "Toy Story", "director": "John Lasseter", "anio": 1995, "genero": "Animación", "duracion": 81},
    {"titulo": "Dune: Parte Dos", "director": "Denis Villeneuve", "anio": 2024, "genero": "Ciencia Ficción", "duracion": 166}
]

def filtrar_por_genero(genero):
    resultado = [p for p in catalogo if p["genero"].lower() == genero.lower()]
    print(f"\n--- Películas del género '{genero}' ---")
    for p in resultado:
        print(f"- {p['titulo']} ({p['anio']}) - {p['duracion']} min")

def filtrar_por_anio(anio_limite):
    resultado = [p for p in catalogo if p["anio"] > anio_limite]
    print(f"\n--- Películas estrenadas después de {anio_limite} ---")
    for p in resultado:
        print(f"- {p['titulo']} ({p['anio']}) - Dir. {p['director']}")

def ordenar_por_duracion(descendente=False):
    ordenadas = sorted(catalogo, key=lambda x: x["duracion"], reverse=descendente)
    orden = "descendente" if descendente else "ascendente"
    print(f"\n--- Catálogo ordenado por duración ({orden}) ---")
    for p in ordenadas:
        print(f"- {p['titulo']}: {p['duracion']} min")

def duracion_promedio():
    promedio = sum(p["duracion"] for p in catalogo) / len(catalogo)
    print(f"\nDuración promedio del catálogo: {promedio:.1f} minutos")

# Pruebas de todas las funciones
filtrar_por_genero("Ciencia Ficción")
filtrar_por_anio(2012)
ordenar_por_duracion(descendente=False)  # Ascendente
ordenar_por_duracion(descendente=True)   # Descendente
duracion_promedio()