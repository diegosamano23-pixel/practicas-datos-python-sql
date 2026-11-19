from scipy.stats import ttest_rel
from statistics import mean

actual = [29, 31, 28, 36, 34, 27, 33, 30]
nuevo = [23, 26, 25, 30, 28, 23, 27, 25]

prueba = ttest_rel(nuevo, actual, alternative="two-sided")
intervalo = prueba.confidence_interval(confidence_level = 0.95)


media_actual = mean(actual)
media_nuevo = mean(nuevo)
diferencia = media_nuevo - media_actual
print(f"\nDiferencia nuevo - actual: {diferencia:.2f} minutos")
print(f"P-valor: {prueba.pvalue:.6f}")
print(f"Intervalo de confianza (95%): [{intervalo.low:.2f}, {intervalo.high:.2f}]")
print(f"Media Actual: {media_actual:.2f} minutos , Media Nuevo: {media_nuevo:.2f} minutos")
