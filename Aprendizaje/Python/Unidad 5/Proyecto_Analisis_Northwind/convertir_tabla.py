import pandas as pd

input("Copia la tabla de pfAdmin con encabezados y pulsa Enter aquí: ")

tabla = pd.read_clipboard(sep="\t", dtype=str)

print(tabla.to_markdown(index=False, disable_numparse=True))
