from statistics import mean, stdev
from scipy.stats import ttest_ind

actual = [31, 28, 35, 30, 32, 27, 34, 29, 33, 31]
nuevo = [27, 25, 28, 24, 30, 26, 23, 29, 27, 25]

media_actual = mean(actual)
desv_actual = stdev(actual)
media_nuevo = mean(nuevo)
desv_nuevo = stdev(nuevo)

nivel_significancia = 0.05

print("Grupo Actual, tamaño: ", len(actual))
print(f"Media {media_actual:.2f} minutos")
print(f"Desviación {desv_actual:.2f} minutos")

print("\nGrupo Nuevo, tamaño: ", len(nuevo))
print(f"Media {media_nuevo:.2f} minutos")
print(f"Desviación {desv_nuevo:.2f} minutos")

diferencia = media_nuevo - media_actual
resultado = ttest_ind(nuevo, actual, equal_var=False, alternative = "two-sided")
intervalo = resultado.confidence_interval(confidence_level=0.95)
p_valor = resultado.pvalue
print(f"\nDiferencia nuevo - actual: {diferencia:.2f} minutos")
print(f"IC del 95 %: [{intervalo.low:.2f}, {intervalo.high:.2f}] minutos")
print(f"p-valor : {p_valor:.4f}")

if p_valor > nivel_significancia:
    print("No se rechaza H₀. La evidencia es insuficiente para concluir que las medias poblacionales difieren")
else:
    print("Se rechaza H₀, ya que el método nuevo muestra una diferencia de medias a comparación del método actual.")
if intervalo.high <= -4:
    print("El intervalo respalda un ahorro promedio de al menos 4 minutos.")
elif intervalo.low > -4:
    print("El intervalo queda por debajo de la meta de ahorro promedio.")
else:
    print("El intervalo incluye ahorros promedio por debajo y por encima de 4 minutos.")
    print("La evidencia es insuficiente para confirmar la meta.")
