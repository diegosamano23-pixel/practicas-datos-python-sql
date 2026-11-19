import numpy as np

visitantes_A = 400
visitantes_B = 450
compradores_A = 72
compradores_B = 99

p_A = compradores_A / visitantes_A
p_B = compradores_B / visitantes_B

tasa_A = p_A*100
tasa_B = p_B*100
diferencia = tasa_B - tasa_A
cambio_rel = diferencia/tasa_A*100

print(f"Tasa de compras para A: {tasa_A}%")
print(f"Tasa de compras para B: {tasa_B}%")
print(f"Diferencia de tasas (B-A) : {diferencia} puntos porcentuales")
print(f"Cambio relativo respecto a A: {cambio_rel:.2f}%")

no_compradores_A = visitantes_A - compradores_A
no_compradores_B = visitantes_B - compradores_B
condicion_A = (compradores_A >= 10) and (no_compradores_A >=10)
condicion_B = (compradores_B >= 10) and (no_compradores_B >=10)
if condicion_A and condicion_B:
    print("Validación exitosa: Ambos grupos tienen al menos 10 compradores y 10 no compradores.")

    error_estandar = np.sqrt(p_A*(1-p_A) / visitantes_A + p_B*(1-p_B) / visitantes_B)
    margen_error = error_estandar * 1.96
    limite_inf_prop = diferencia/100 - margen_error
    limite_sup_prop = diferencia/100 + margen_error

    l_inf_pp = limite_inf_prop * 100
    l_sup_pp = limite_sup_prop * 100

    print(f"Error estándar: {error_estandar:.4f}")
    print(f"Intervalo del 95% para la diferencia: [{l_inf_pp:.2f}pp, {l_sup_pp:.2f}pp]")

    contiene_cero = (limite_inf_prop <= 0) and (limite_sup_prop >= 0)
    print(f"¿El intervalo contiene el cero?: {contiene_cero}")
else:
    print("Error: No se cumple la condición mínima de 10 compradores/no compradores en algún grupo.")
