import pandas as pd

try:
    ventas = pd.read_csv('ventas_categorias.csv')
    ventas['fecha'] = pd.to_datetime(
        ventas['fecha'],
        format="%Y-%m-%d",
        errors="coerce"
    )
    ventas['periodo'] = ventas['fecha'].dt.to_period("M")
    ventas_m = ventas.groupby('periodo', as_index=False).agg(
        importe_total = ('importe', 'sum'),
    )
    print(ventas_m)
    dinamica = ventas.pivot_table(
        index = "categoria",
        columns = "periodo",
        values="importe",
        aggfunc="sum"
    )
    print(dinamica)
    print(dinamica.sum())
    print(f"Total de importe con tabla dinamica: ${dinamica.sum().sum()}")
    print(f"Total de importe con tabla original: ${ventas['importe'].sum()}")
    dinamica.to_csv('tabla_ventas_categoria.csv', index=True, encoding='utf-8')
except FileNotFoundError:
    print("Archivo no encontrado")
