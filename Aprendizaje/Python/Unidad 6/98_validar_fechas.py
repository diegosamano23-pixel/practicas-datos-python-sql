import pandas as pd

try:
    ventas_fecha = pd.read_csv('ventas_fechas.csv')
    ventas_fecha['fecha_convertida'] = pd.to_datetime(
        ventas_fecha['fecha'],
        format = "%Y-%m-%d",
        errors="coerce"
    )
    print(ventas_fecha)
    print(ventas_fecha.dtypes)
    fechas_validas = ventas_fecha['fecha_convertida'].notna()
    fechas_invalidas = ventas_fecha['fecha_convertida'].isna()
    print(ventas_fecha[fechas_validas])
    print(ventas_fecha[fechas_validas].shape[0])
    print(ventas_fecha[fechas_validas]['importe'].sum())
    ventas_fecha[fechas_validas].to_csv(
        'ventas_fechas_validas.csv',
        index = False,
        encoding='utf-8'
    )
    print(ventas_fecha[fechas_invalidas])
    print(ventas_fecha[fechas_invalidas].shape[0])
    ventas_fecha[fechas_invalidas].to_csv(
        'ventas_fechas_pendientes.csv',
        index=False,
        encoding='utf-8'
    )
except FileNotFoundError:
    print("Archivo no encontrado.")
