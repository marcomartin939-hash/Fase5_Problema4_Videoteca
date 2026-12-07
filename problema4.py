
# PROBLEMA 4: VIDEOTECA DIGITAL

videoteca = [
    ["Avatar", 2009, 8.5, "Ciencia ficcion"],
    ["Interestelar", 2014, 9.0, "Ciencia ficcion"],
    ["Coco", 2017, 8.4, "Animacion"],
    ["Joker", 2019, 8.8, "Drama"],
    ["Dune", 2021, 8.2, "Ciencia ficcion"],
    ["Barbie", 2023, 7.5, "Comedia"],
    ["Oppenheimer", 2023, 9.0, "Drama"]
]

def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion_minima and pelicula[1] >= anio_limite:
            contador += 1

    return contador

calificacion_minima = 8.0
anio_limite = 2015

resultado = contar_titulos(
    videoteca,
    calificacion_minima,
    anio_limite
)

print("VIDEOTECA DIGITAL")
print("Calificacion minima:", calificacion_minima)
print("Anio limite:", anio_limite)
print("Total de titulos que cumplen ambos criterios:", resultado)
