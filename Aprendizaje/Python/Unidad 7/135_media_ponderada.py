import statistics

productos = [
    {"nombre": "Pluma", "cantidad": 10, "precio": 12.50},
    {"nombre": "Cuaderno", "cantidad": 2, "precio": 35.00},
    {"nombre": "Borrador", "cantidad": 8, "precio": 7.00},
]

def resumir_precios(productos):
    importe_total = 0
    unidades_totales = 0
    precios_media = 0
    for indice, producto in enumerate(productos, start=1):
        importe_total += producto['cantidad'] * producto['precio']
        unidades_totales += producto['cantidad']
        precios_media += producto['precio']
    media_simple = precios_media / indice
    if unidades_totales == 0:
        return {'importe_total': importe_total, 'unidades_totales':unidades_totales, 'media_simple': media_simple, 'media_ponderada': None}

    media_ponderada = importe_total/unidades_totales

    return {'importe_total': importe_total, 'unidades_totales':unidades_totales, 'media_simple': media_simple, 'media_ponderada':media_ponderada}

resumen_productos = resumir_precios(productos)

print(productos)
print(f"Importe total: {resumen_productos['importe_total']} MXN")
print(f"Unidades totales: {resumen_productos['unidades_totales']} piezas")
print(f"Precios medios (Simple): {resumen_productos['media_simple']:.2f} MXN/pieza")
if resumen_productos['media_ponderada'] is None:
    print("Media ponderada no calculable.")
else:
    print(f"Precios medios (Ponderados): {resumen_productos['media_ponderada']:.2f} MXN/pieza")

sin_ventas = [
    {"nombre": "Regla", "cantidad": 0, "precio": 15.00},
]

resumen_productos2 = resumir_precios(sin_ventas)
print(sin_ventas)
print(f"Importe total: {resumen_productos2['importe_total']} MXN")
print(f"Unidades totales: {resumen_productos2['unidades_totales']} piezas")
print(f"Precios medios (Simple): {resumen_productos2['media_simple']:.2f} MXN/pieza")
if resumen_productos2['media_ponderada'] is None:
    print("Media ponderada no calculable.")
else:
    print(f"Precios medios (Ponderados): {resumen_productos2['media_ponderada']:.2f} MXN/pieza")

#Utilizaría la media ponderada para informar el ingreso por unidad vendida, porque la media ponderada utiliza la cantidad total de unidades vendidas y el precio.
#Esto sirve a la perfección para la pregunta "¿Cuál es el ingreso medio por unidad vendida?"
