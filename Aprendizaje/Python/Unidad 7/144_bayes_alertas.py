import numpy as np

def analizar_alertas(total, tasa_defectos, tasa_deteccion, tasa_falsa_alarma):
    defectuosos = total * tasa_defectos
    sin_defecto = total - defectuosos
    verdaderos_positivos = defectuosos * tasa_deteccion
    falsos_positivos = sin_defecto * tasa_falsa_alarma
    total_alertas = verdaderos_positivos + falsos_positivos
    if total_alertas == 0:
        return {"total_alertas": total_alertas, "defectuosos": defectuosos, "sin_defecto": sin_defecto, "verdaderos_positivos": verdaderos_positivos, "falsos_positivos":falsos_positivos, "prob_defecto_dada_alerta": None}
    prob = verdaderos_positivos/total_alertas
    return {"total_alertas":total_alertas, "defectuosos": defectuosos, "sin_defecto": sin_defecto, "verdaderos_positivos": verdaderos_positivos, "falsos_positivos":falsos_positivos, "prob_defecto_dada_alerta":prob}


total = 10000
tasaDeteccion = 0.90
tasaFalsa = 0.05
tasaDefecto_1 = 0.01
tasaDefecto_20 = 0.20

analisis_1 = analizar_alertas(total, tasaDefecto_1, tasaDeteccion, tasaFalsa)

print(f"Análisis de datos con tasa de defectos del {tasaDefecto_1*100}%")
print(f"Productos defectuosas: {total} x {tasaDefecto_1} = {analisis_1['defectuosos']}")
print(f"Productos sin defecto: {total} - {analisis_1['defectuosos']} = {analisis_1['sin_defecto']}")
print(f"Alertas verdaderas positivas: {analisis_1['defectuosos']} x {tasaDeteccion} = {analisis_1['verdaderos_positivos']}")
print(f"Alertas falsas positivas: {analisis_1['sin_defecto']} x {tasaFalsa} = {analisis_1['falsos_positivos']}")
print(f"Probabilidad de defecto por alerta: {analisis_1['verdaderos_positivos']} / {analisis_1['total_alertas']} = {analisis_1['prob_defecto_dada_alerta']:.4f} ({analisis_1['prob_defecto_dada_alerta'] * 100:.2f}%)")

analisis_2 = analizar_alertas(total, tasaDefecto_20, tasaDeteccion, tasaFalsa)
print(f"\nAnálisis de datos con tasa de defectos del {tasaDefecto_20*100}%")
print(f"Análisis de datos con tasa de defectos del {tasaDefecto_20*100}%")
print(f"Productos defectuosas: {total} x {tasaDefecto_20} = {analisis_2['defectuosos']}")
print(f"Productos sin defecto: {total} - {analisis_2['defectuosos']} = {analisis_2['sin_defecto']}")
print(f"Alertas verdaderas positivas: {analisis_2['defectuosos']} x {tasaDeteccion} = {analisis_2['verdaderos_positivos']}")
print(f"Alertas falsas positivas: {analisis_2['sin_defecto']} x {tasaFalsa} = {analisis_2['falsos_positivos']}")
print(f"Probabilidad de defecto por alerta: {analisis_2['verdaderos_positivos']} / {analisis_2['total_alertas']} = {analisis_2['prob_defecto_dada_alerta']:.4f} ({(analisis_2['prob_defecto_dada_alerta'] * 100):.2f}%)")

tasaDeteccion = 0
tasaFalsa = 0

analisis_nulo = analizar_alertas(total, tasaDefecto_20, tasaDeteccion, tasaFalsa)
if analisis_nulo['prob_defecto_dada_alerta'] is None:
    print("\nTotal de alertas: ", analisis_nulo['total_alertas'])
    print(f"Análisis de datos con tasa de defectos del {tasaDefecto_20*100}%")
    print(f"Productos defectuosas: {total} x {tasaDefecto_20} = {analisis_nulo['defectuosos']}")
    print(f"Productos sin defecto: {total} - {analisis_nulo['defectuosos']} = {analisis_nulo['sin_defecto']}")
    print(f"Alertas verdaderas positivas: {analisis_nulo['defectuosos']} x {tasaDeteccion} = {analisis_nulo['verdaderos_positivos']}")
    print(f"Alertas falsas positivas: {analisis_nulo['sin_defecto']} x {tasaFalsa} = {analisis_nulo['falsos_positivos']}")
    print("Probabilidad de defecto por alerta: No calculable")
