import pandas as pd

try:
    resumen = pd.read_csv('resumen_diario.csv')
    resumen['fecha'] = pd.to_datetime(
        resumen['fecha'],
        format="%Y-%m-%d",
        errors="coerce"
    )
    res_ordenado = resumen.sort_values('fecha', ascending= True)
    res_ordenado['importe_acumulado'] = res_ordenado['importe'].cumsum()
    print(res_ordenado)
    print(resumen['importe'].sum())
    print(res_ordenado['importe_acumulado'].iloc[-1])
    res_ordenado.to_csv(
        'resumen_diario_acumulado.csv',
        index=False,
        encoding='utf-8'
    )
except FileNotFoundError:
    print("No se encontró el archivo")
