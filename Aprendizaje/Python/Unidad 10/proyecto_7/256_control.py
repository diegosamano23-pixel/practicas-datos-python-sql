from pathlib import Path
import pandas as pd
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "datos"

ventas = pd.read_csv(DATA_DIR / "ventas.csv")
productos = pd.read_csv(DATA_DIR / "productos.csv")
sucursales = pd.read_csv(DATA_DIR / "sucursales.csv")

conexion = sqlite3.connect(":memory:")

print("-------- FILAS DE CADA ARCHIVO --------")
print(f"Archivo ventas tiene: {len(ventas)} filas")
print(f"Archivo productos tiene: {len(productos)} filas")
print(f"Archivo sucursales tiene: {len(sucursales)} filas")

print("\n-------- FECHAS MÍNIMAS Y MÁXIMAS EN VENTAS --------")
print("Fecha mínima: ", min(ventas["fecha"]))
print("Fecha máxima: ", max(ventas["fecha"]))

print("\n-------- VALORES NULOS --------")
print(f"Nulos en ventas: {int(ventas.isna().sum().sum())}")
print(f"Nulos en productos: {int(productos.isna().sum().sum())}")
print(f"Nulos en sucursales: {int(sucursales.isna().sum().sum())}")

print("\n-------- VALORES DISTINTOS --------")
print("Canales:", sorted(ventas["canal"].dropna().unique().tolist()))
print("Categorías:", sorted(productos["categoria"].dropna().unique().tolist()))
try:
    ventas.to_sql("ventas", conexion, index=False)
    productos.to_sql("productos", conexion, index=False)
    sucursales.to_sql("sucursales", conexion, index=False)

    consulta = pd.read_sql_query(
        """
        SELECT
            SUM(v.cantidad * v.precio_unitario) AS ventas,
            SUM(v.cantidad * p.costo_unitario) AS costo_total,
            COUNT(DISTINCT v.ticket_id) AS tickets,
            SUM(
                CASE
                    WHEN v.canal = 'En línea' THEN v.cantidad * v.precio_unitario
                    ELSE 0
                END
            ) AS ventas_en_linea
        FROM ventas v
        JOIN productos p
            ON v.producto_id = p.producto_id
        WHERE v.fecha >= '2026-11-01'
        AND v.fecha <= '2026-11-30'
        """,
        conexion
    )

    ventas_nov = float(consulta["ventas"].iloc[0])
    costo_nov = float(consulta["costo_total"].iloc[0])
    tickets_nov = int(consulta["tickets"].iloc[0])
    ventas_linea_nov = float(consulta["ventas_en_linea"].iloc[0])

    margen_bruto_pct = ((ventas_nov - costo_nov) / ventas_nov) * 100
    ticket_promedio = ventas_nov / tickets_nov
    participacion_linea_pct = (ventas_linea_nov / ventas_nov) * 100

    print("\n=== VALORES DE CONTROL (NOVIEMBRE 2026) ===")
    print(f"Ventas: {ventas_nov:,.2f}")
    print(f"Margen bruto %: {margen_bruto_pct:.2f} %")
    print(f"Tickets distintos: {tickets_nov}")
    print(f"Ticket promedio: {ticket_promedio:.2f}")
    print(f"Participación en línea %: {participacion_linea_pct:.2f} %")   
finally:
    conexion.close()