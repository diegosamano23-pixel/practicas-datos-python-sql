import pandas as pd

def cargar_ventas(ruta):
    return pd.read_csv(ruta)

def preparar_ventas(tabla):
    datos = tabla.copy()

    datos["fecha_validada"] = pd.to_datetime(
        datos["fecha"],
        format = "%Y-%m-%d",
        errors="coerce"
    )
    datos["importe_validado"] = pd.to_numeric(
        datos["importe_revisado"],
        errors="coerce"
    )
    condicion = (datos["fecha_validada"].notna()) & (datos["importe_validado"].notna()) & (datos["importe_validado"] > 0)
    return datos[condicion], datos[~condicion]

def resumir_ventas(aceptadas):
    if len(aceptadas) == 0:
        registros = 0
        importe_total = 0
        media  = None
        mediana = None
        return {"registros": registros, "importe_total": importe_total, "media": media, "mediana": mediana }
    else:
        registros = aceptadas['pedido_id'].count()
        importe_total = aceptadas['importe_validado'].sum()
        media = aceptadas['importe_validado'].mean()
        mediana = aceptadas['importe_validado'].median()
        return {"registros": registros, "importe_total": importe_total, "media": media, "mediana": mediana }

def main():
    try:
        ruta = "121_ventas_revisadas.csv"
        tabla = cargar_ventas(ruta)
        tabla_aceptada, tabla_rechazada = preparar_ventas(tabla)
        print(resumir_ventas(tabla_aceptada))
    except FileNotFoundError:
        print("No se encontró el archivo")

if __name__ == "__main__":
    main()
