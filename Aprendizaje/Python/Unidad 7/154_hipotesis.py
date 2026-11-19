#\(\mu\) representa el promedio de todas las entregas del proceso estudiado en este programa
#Para detectar cualquier cambio
#\(H_0\) es nulo. El promedio real es igual a 40. Por lo tanto, no hay cambio.
#\(H_1\) El promedio real es diferente a 40, por lo que representa un cambio, ya sea menor o mayor.

#Para detectar una reducción
#\(H_0\) es nulo. El promedio real es igual o mayor a 40. Por lo tanto, no hay reducciones.
#\(H_1\) El promedio real es menor a 40, por lo que representa un cambio, en este caso una reducción.

import numpy as np

media_referencia = 40
muestra = [34, 42, 37, 39, 41, 36, 44, 35]
media_muestral = np.mean(muestra)
diferencia = media_muestral - media_referencia

print(f"La media de la muestra es de: {media_muestral:.4f} minutos")
print(f"La diferencia respecto a la media de {media_referencia} es de : {diferencia:.4f} minutos")

#El siglo en la diferencia representa que el promedio de los tiempos están por debajo (en este caso porque el signo es negativo) del tiempo de referencia. Esto no indica que la media poblacional se comporte igual.
