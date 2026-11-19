from random import Random

lectores = list(range(101,121))
mezclados = lectores.copy()

generador = Random(42)
generador.shuffle(mezclados)

mitad = len(mezclados) // 2
grupo_a = mezclados[:mitad]
grupo_b = mezclados[mitad:]
print("Grupo A:", grupo_a)
print("Cantidad de repartos: ", len(grupo_a))
print("Grupo B:", grupo_b)
print("Cantidad de repartos: ", len(grupo_b))
# El grupo A y el grupo B tienen pedidos distintos, que es lo que los diferencia.
# La asignación al azar es gracias a que generador tiene una semilla, y al momento de hacer el shuffle hace un reacomodo random (dependiendo de la semilla) a la lista de lectores, que se guarda su copia en mezclados.
# Para hacer la conversión a compra se utiliza como denominador al total de usuarios que fueron asignados a la versión de la página (grupo A o B), y el numerador es el número de usuarios que completaron la compra
"""
1. Variantes y asignación:
   - Variante A: Muestra la página de pago actual.
   - Variante B: Simplifica un paso en el proceso de pago.
   - Unidad de asignación: El usuario identificado. Se guarda su variante asignada
     por ID para asegurar la consistencia si el usuario vuelve a ingresar.

2. Conversión y cierre:
   - Numerador: Cuenta los usuarios únicos que realizan al menos una compra dentro
     de sus primeras 24 horas desde la asignación.
   - Denominador: Cuenta el total de usuarios únicos asignados a dicha variante.
   - Ventana temporal: Se consideran 14 días de incorporación continua de usuarios
     y se espera a que concluya la ventana de 24 horas del último usuario asignado
     antes de realizar el análisis definitivo.
"""
