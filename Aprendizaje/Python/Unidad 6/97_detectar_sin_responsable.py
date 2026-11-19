import pandas as pd

try:
    resumen = pd.read_csv('resumen_detallado.csv')
    responsables = pd.read_csv('responsables_incompletos.csv')
    try:
        resultado = resumen.merge(
            responsables,
            on = 'categoria_limpia',
            how = 'left',
            validate= 'one_to_one',
            indicator=True
        )
        resultado_sin = resultado[resultado["_merge"] == "left_only"]
        print(resultado)
        print(resultado.shape[0])
        print(resultado['importe_total'].sum())
        print(resultado_sin)
        print(resultado_sin.shape[0])
        resultado_sin.to_csv(
            'categorias_sin_responsable.csv',
            index=False,
            encoding='utf-8'
        )
    except pd.errors.MergeError:
        print("La clave está repetida en alguna tabla.")
except FileNotFoundError:
    print("Archivo no encontrado.")
