import pandas as pd

try:
    tabla = pd.read_csv('productos_texto.csv')
    nombre_limpio = tabla['nombre'].str.strip().str.upper()
    categoria_limpia = tabla['categoria'].str.strip().str.upper()
    tabla['nombre_limpio'] = nombre_limpio
    tabla['categoria_limpia'] = categoria_limpia
    tabla_sin_duplicados = tabla.drop_duplicates(
        subset=['nombre_limpio', 'categoria_limpia', 'cantidad', 'precio', 'producto_id'],
    )
    tabla_sin_duplicados['importe'] = tabla_sin_duplicados['cantidad']*tabla_sin_duplicados['precio']
    resumen = tabla_sin_duplicados.groupby('categoria_limpia', as_index=False).agg(
        productos_distintos = ('producto_id', 'nunique'),
        unidades_totales = ('cantidad', 'sum'),
        importe_total = ('importe', 'sum'),
        precio_promedio = ('precio', 'mean'),
    ).sort_values(['importe_total', 'categoria_limpia'], ascending=[False, True])
    resumen.to_csv(
        'resumen_detallado.csv',
        index = False,
    )
    print(resumen)
    print(f'\n Total de productos distintos: {resumen['productos_distintos'].sum()}')
    print(f'\n Total de unidades: {resumen['unidades_totales'].sum()}')
    print(f'\n Total importe: ${resumen['importe_total'].sum()}')
except FileNotFoundError:
    print('Archivo no encontrado.')
