#enunciado: Problema 4 - Videoteca Digital
#

# Curso: Fundamentos de Programación - Fase 5 Evaluación Final POA
# Autor: Felipe Camargo
# Universidad Nacional Abierta y a Distancia - UNAD

# Definición de la matriz del catálogo de la videoteca
# Cada fila: [Título, Año de lanzamiento, Calificación (1-10), Género]
catalogo = [
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["The Dark Knight", 2008, 9.0, "Acción"],
    ["Parasite", 2019, 8.5, "Drama"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
    ["The Godfather", 1972, 9.2, "Drama"],
    ["Dune", 2021, 8.0, "Ciencia ficción"],
    ["Everything Everywhere All at Once", 2022, 7.8, "Ciencia ficción"],
    ["Interstellar", 2014, 8.6, "Ciencia ficción"],
    ["The Matrix", 1999, 8.7, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.3, "Drama"]
]

def contar_titulos(matriz, umbral_calificacion, año_limite):
    """
    Cuenta la cantidad de títulos que cumplen simultáneamente:
    - Calificación >= umbral_calificacion
    - Año de lanzamiento >= año_limite
    """
    contador = 0
    for pelicula in matriz:
        calificacion = pelicula[2]
        año = pelicula[1]
        if calificacion >= umbral_calificacion and año >= año_limite:
            contador += 1
    return contador

# Parámetros de ejemplo para la búsqueda
umbral = 8.0
año_minimo = 2010

# Llamada a la función
cantidad = contar_titulos(catalogo, umbral, año_minimo)

# Salida
print("=== Videoteca Digital - Conteo de Títulos ===")
print(f"Criterios: Calificación >= {umbral} y Año >= {año_minimo}")
print(f"Número total de títulos que cumplen ambos criterios: {cantidad}")

# Opcional: mostrar los títulos que cumplen (para demostración)
print("\nTítulos que cumplen:")
for pelicula in catalogo:
    if pelicula[2] >= umbral and pelicula[1] >= año_minimo:
        print(f"- {pelicula[0]} ({pelicula[1]}) - Calificación: {pelicula[2]}")
