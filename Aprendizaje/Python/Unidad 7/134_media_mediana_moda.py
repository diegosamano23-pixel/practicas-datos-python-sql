import statistics

tiempos = [20, 22, 22, 24, 26]  # minutos por envío
lista = [10, 10, 20, 20, 30]

def resumir_tiempos(tiempos):
    media = statistics.mean(tiempos)
    mediana = statistics.median(tiempos)
    moda = statistics.multimode(tiempos)
    diccionario = {"media (min)": media, "mediana (min)": mediana, "moda (min)": moda}
    return diccionario

tiempos_copia = tiempos.copy()
tiempos_copia[-1] = 120
res = resumir_tiempos(tiempos)
res2 = resumir_tiempos(tiempos_copia)
res3 = resumir_tiempos(lista)
print(tiempos)
print(f"Media: {res['media (min)']:.2f} \nMediana: {res['mediana (min)']:.2f} \nModa: {res['moda (min)']}")
print(tiempos_copia)
print(f"Media: {res2['media (min)']:.2f} \nMediana: {res2['mediana (min)']:.2f} \nModa: {res2['moda (min)']}")
print(lista)
print(f"Media: {res3['media (min)']:.2f} \nMediana: {res3['mediana (min)']:.2f} \nModa: {res3['moda (min)']}")
#La mediana representa mejor el tiempo habitual de estos casos porque si hay cambios abruptos, como en tiempos_copia, la mediana se mantiene igual para el grupo de datos, mientras que la media cambia a casi el doble.
