import pandas as pd

try:
    resumen = pd.read_csv('resumen_detallado.csv')
    responsables = pd.read_csv('responsables_categorias.csv')
    resultado = resumen.merge(
        responsables,
        on = "categoria_limpia",
        how = "left"
    ).sort_values(['importe_total'], ascending=[False])
    print(resumen)
    print(responsables)
    print(resultado)
    print(resultado['importe_total'].sum())
    print(resultado.shape[0])
    resultado.to_csv(
        'resumen_responsables.csv',
        index=False,
        encoding='utf-8',
    )
except FileNotFoundError:
    print('Archivo no encontrado.')
