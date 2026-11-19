import pandas as pd

try:
    ventas = pd.read_parquet("123_ventas_revisadas.parquet")
    registros = ventas['pedido_id'].count()
    importe_total = ventas['importe_revisado'].sum()
    media = ventas['importe_revisado'].mean()
    mediana = ventas['importe_revisado'].median()

    datos = pd.DataFrame([{"registros": registros, "importe_total": importe_total, "media": media, "mediana": mediana }])
    with pd.ExcelWriter("124_reporte_ventas.xlsx", engine="openpyxl") as escritor:
        ventas.to_excel(escritor, sheet_name="Detalle", index=False)
        datos.to_excel(escritor, sheet_name="Resumen", index=False)

    lectura = pd.read_excel(
        "124_reporte_ventas.xlsx",
        sheet_name=["Detalle", "Resumen"],
        engine="openpyxl"
    )
    print(lectura["Detalle"])
    print(lectura["Resumen"])
    print(datos)
    print("Datos recuperados (Detalle): ", ventas.equals(lectura["Detalle"]))
    print("Datos recuperados (Resumen): ", datos.equals(lectura["Resumen"]))
except FileNotFoundError:
    print("Archivo no encontrado. ")
