import pandas as pd

try:
    resumen = pd.read_csv('ventas_mensuales.csv')
    resumen['fecha'] = pd.to_datetime(
        resumen['fecha'],
        format='%Y-%m-%d',
        errors='coerce'
    )
    print(resumen)
    resumen['periodo'] = resumen['fecha'].dt.to_period("M")
    resumen_periodo = resumen.groupby(
        'periodo',
        as_index=False
    ).agg(
        importe_total = ('importe', 'sum'),
        pedidos_distintos = ('pedido_id', 'nunique'),
    ).sort_values(
        'periodo', ascending=True
    )
    resumen_periodo.to_csv(
        'resumen_mensual.csv',
        index=False,
        encoding='utf-8'
    )
    print (resumen_periodo)
    print (f'Cantidad de periodos: {resumen_periodo.shape[0]}')
    print (f'Cantidad de pedidos: {resumen_periodo['pedidos_distintos'].sum()}')
    print (f'Total importe del resumen original: {resumen['importe'].sum()}')
    print (f'Total importe del resumen por periodos: {resumen_periodo['importe_total'].sum()}')
except FileNotFoundError:
    print("Archivo no encontrado")
