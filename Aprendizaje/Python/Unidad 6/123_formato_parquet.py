import pandas as pd
from pathlib import Path

try:
    ventas = pd.read_csv('121_ventas_revisadas.csv')
    print(ventas.dtypes)
    ventas['fecha'] = pd.to_datetime(ventas['fecha'], format= "%Y-%m-%d", errors="coerce")
    ventas.to_parquet("123_ventas_revisadas.parquet", engine="pyarrow", index=False)
    recuperado = pd.read_parquet("123_ventas_revisadas.parquet", engine="pyarrow")
    print(recuperado)
    print(recuperado.dtypes)
    print("Datos conservados: ", ventas.equals(recuperado))
    print("Registros en archivo .parquet: ", recuperado['pedido_id'].count())
    print("Importe total revisado en archivo .parquet: $", recuperado['importe_revisado'].sum())
    print("Tamañno en disco (.csv): ", Path("121_ventas_revisadas.csv").stat().st_size)
    print("Tamañno en disco (.parquet): ", Path("123_ventas_revisadas.parquet").stat().st_size)
except FileNotFoundError:
    print("No se encontró el archivo.")
