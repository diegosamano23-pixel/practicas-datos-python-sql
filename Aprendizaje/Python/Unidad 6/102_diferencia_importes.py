import pandas as pd

try:
    resumen = pd.read_csv('resumen_diario_acumulado.csv')
    resumen['fecha'] = pd.to_datetime(
        resumen['fecha'],
        format="%Y-%m-%d",
        errors="coerce"
    )
    res_ordenado = resumen.sort_values('fecha', ascending= True)
    res_ordenado['diferencia_importe'] = res_ordenado['importe'].diff()
    print(res_ordenado)
    res_ordenado.to_csv(
        'resumen_diario_diferencias.csv',
        index=False,
        encoding='utf-8'
    )
except FileNotFoundError:
    print("No se encontró el archivo")
