import pandas as pd

try:
    resumen = pd.read_csv('resumen_detallado.csv')
    responsables = pd.read_csv('responsables_repetidos.csv')
    try:
        resultado = resumen.merge(
            responsables,
            on = "categoria_limpia",
            how  = "left",
            validate="one_to_one"
        )
        print(resultado)
    except pd.errors.MergeError:
        print("La clave está repetida en alguna tabla.")
except FileNotFoundError:
    print("Archivo no encontrado.")
