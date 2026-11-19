import pandas as pd

try:
    v_diarias = pd.read_csv('ventas_diarias.csv')
    v_diarias['fecha'] = pd.to_datetime(
        v_diarias['fecha'],
        format="%Y-%m-%d",
        errors="coerce"
    )
    ventas_agrupadas = v_diarias.groupby(
        'fecha',
        as_index= False
        ).agg(
            importe = ('importe', 'sum'),
            cantidad_pedidos = ('pedido_id', 'nunique'),
        ).sort_values('fecha', ascending=True)
    print(ventas_agrupadas)
    print(f'Cantidad de días: {ventas_agrupadas['fecha'].nunique()}')
    print(f'Cantidad de pedidos: {ventas_agrupadas['cantidad_pedidos'].sum()}')
    print(f'Importe total: ${ventas_agrupadas['importe'].sum()}')
    print(f'Importe total archivo original: ${v_diarias['importe'].sum()}')
    ventas_agrupadas.to_csv(
        'resumen_diario.csv',
        index=False,
        encoding='utf-8'
    )
except FileNotFoundError:
    print("Archivo no encontrado")
