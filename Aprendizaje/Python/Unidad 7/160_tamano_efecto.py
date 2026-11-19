from statistics import mean
from scipy.stats import ttest_ind

m_actual = [19, 22, 23, 25, 24, 20, 21, 26]
m_nuevo = [16, 19, 20, 21, 17, 23, 18]

diferencia = mean(m_nuevo) - mean(m_actual)
resultado = ttest_ind(m_nuevo, m_actual, equal_var=False, alternative="two-sided")
intervalo = resultado.confidence_interval(confidence_level=0.95)

print(f"Diferencia: {diferencia:.2f} minutos")
print(f"IC del 95 %: [{intervalo.low:.2f}, {intervalo.high:.2f}] minutos")
print(f"p-valor: {resultado.pvalue:.4f}")
