canales = [
    {"canal": "En línea", "visitantes": 200, "compradores": 30},
    {"canal": "Tienda", "visitantes": 80, "compradores": 20},
    {"canal": "Sin actividad", "visitantes": 0, "compradores": 0},
]

pares_crecimiento = [(1000, 1200), (1000, 800), (1000, 0), (0, 500)]

def calcular_conversion(visitantes, compradores):
    if visitantes == 0 or visitantes is None:
        return None
    return ((compradores / visitantes) * 100)

def calcular_crecimiento(anterior, actual):
    if anterior == 0 or anterior is None:
        return None
    return ((actual - anterior) / anterior * 100)

for canal in canales:
    conversion = calcular_conversion(canal["visitantes"], canal["compradores"])
    print(f"Canal: {canal['canal']}, Visitantes: {canal['visitantes']}, Compradores: {canal['compradores']}")
    if conversion is not None:
        print(f"El canal {canal['canal']} tiene una tasa de conversión del {conversion:.2f}%")
    else:
        print(f"El canal {canal['canal']} no tiene visitantes, por lo que no se puede calcular la tasa de conversión.")

for anterior, actual in pares_crecimiento:
    crecimiento = calcular_crecimiento(anterior, actual)
    if crecimiento is not None:
        print(f"El crecimiento del {crecimiento:.2f}% se observa entre los datos {anterior} y {actual}.")
    else:
        print(f"No se puede calcular el crecimiento para los datos {anterior} y {actual} debido a datos insuficientes.")
