from scipy.stats import mannwhitneyu, rankdata

# H₀: Las distribuciones de los tiempos de revisión en las estaciones A y B son iguales (no hay diferencia entre ambas distribuciones).
# H₁: Las distribuciones de los tiempos de revisión en las estaciones A y B son diferentes (hay una diferencia en cualquier dirección).


A = [21, 24, 25, 30, 42, 95]
B = [12, 15, 18, 20, 23, 29]
nivel_significancia = 0.05

rangos = rankdata(A + B)
print(rangos[:len(A)])
print(rangos[len(A):])

resultado = mannwhitneyu(A, B, alternative="two-sided", method="exact")
print("Resultado U: ", resultado.statistic)
print("p - valor: ", resultado.pvalue)
if resultado.pvalue > 0.05:
    print("No se rechaza la hiótesis H₀")
    print("No hay suficiente evidencia para afirmar que existan diferencias entre las distribuciones de tiempos.")
else:
    print("Se rechaza la hiótesis H₀")
    print("Existe evidencia estadísticamente significativa de que las distribuciones de tiempos entre la estación A y la estación B son diferentes.")
