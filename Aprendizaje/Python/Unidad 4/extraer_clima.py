
def obtener_datos(dato):
    temperatura = f"{dato["current"]["temperature_2m"]} {dato["current_units"]["temperature_2m"]}"
    intervalo = f"{dato["current"]["interval"]} {dato["current_units"]["interval"]}"
    fecha = dato["current"]["time"]
    return temperatura, intervalo, fecha

def obtener_temperatura(datos):
    temperatura = datos["current"]["temperature_2m"]
    unidad= datos["current_units"]["temperature_2m"]
    return temperatura, unidad
