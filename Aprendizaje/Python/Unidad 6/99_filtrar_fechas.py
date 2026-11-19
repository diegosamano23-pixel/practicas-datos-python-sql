import pandas as pd
try:
    v_fechas_v = pd.read_csv('ventas_fechas_validas.csv')
    v_fechas_v['fecha_convertida'] = pd.to_datetime(
        v_fechas_v['fecha_convertida'],
        format = "%Y-%m-%d",
        errors="coerce"
    )
    inicio = '1996-07-01'
    fin = '1996-08-01'
    mascara = (
        (v_fechas_v['fecha_convertida'] >= inicio)
        & (v_fechas_v['fecha_convertida'] < fin)
    )
    resultado = v_fechas_v[mascara].sort_values(
        ['fecha_convertida'],
        ascending=True
    )
    resultado.to_csv(
        'ventas_julio.csv',
        index=False,
        encoding='utf-8'
    )
    print(resultado)
    print(resultado.shape[0])
    print(resultado['importe'].sum())
except FileNotFoundError:
    print('No se encontró el archivo.')
