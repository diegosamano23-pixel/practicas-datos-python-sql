from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "datos"

ventas = pd.read_csv(DATA_DIR / "ventas.csv")
productos = pd.read_csv(DATA_DIR / "productos.csv")
sucursales = pd.read_csv(DATA_DIR / "sucursales.csv")
calendario = pd.read_csv(DATA_DIR / "calendario.csv")

conexion = sqlite3.connect(":memory:")

try:
    ventas.to_sql("ventas", conexion, index=False, if_exists="replace")
    productos.to_sql("productos", conexion, index=False, if_exists="replace")
    sucursales.to_sql("sucursales", conexion, index=False, if_exists="replace")
    calendario.to_sql("calendario", conexion, index=False, if_exists="replace")

    # 1. Margen bruto y margen bruto % por canal (año completo)
    consulta_canal_anio = """
    SELECT
        v.canal,
        SUM(v.cantidad * v.precio_unitario) AS ventas,
        SUM(v.cantidad * p.costo_unitario) AS costo_total,
        SUM(v.cantidad * v.precio_unitario) - SUM(v.cantidad * p.costo_unitario) AS margen_bruto,
        ROUND(
            (SUM(v.cantidad * v.precio_unitario) - SUM(v.cantidad * p.costo_unitario)) * 100.0
            / SUM(v.cantidad * v.precio_unitario),
            2
        ) AS margen_bruto_pct
    FROM ventas v
    JOIN productos p ON v.producto_id = p.producto_id
    GROUP BY v.canal
    ORDER BY v.canal;
    """
    df_anio = pd.read_sql_query(consulta_canal_anio, conexion)

    print("=== MARGEN POR CANAL (AÑO COMPLETO) ===")
    for _, fila in df_anio.iterrows():
        print(
            f"{fila['canal']}: Margen bruto={fila['margen_bruto']:,.2f} | "
            f"Margen bruto %={fila['margen_bruto_pct']:.2f}%"
        )

    # Comprobación global sin filtros
    consulta_total_anio = """
    SELECT
        SUM(v.cantidad * v.precio_unitario) AS ventas_totales,
        SUM(v.cantidad * v.precio_unitario) - SUM(v.cantidad * p.costo_unitario) AS margen_total,
        ROUND(
            (SUM(v.cantidad * v.precio_unitario) - SUM(v.cantidad * p.costo_unitario)) * 100.0
            / SUM(v.cantidad * v.precio_unitario),
            2
        ) AS margen_total_pct
    FROM ventas v
    JOIN productos p ON v.producto_id = p.producto_id;
    """
    df_total = pd.read_sql_query(consulta_total_anio, conexion)
    tot = df_total.iloc[0]
    print(
        f"Total año (suma márgenes canales): {df_anio['margen_bruto'].sum():,.2f} | "
        f"Margen bruto % global: {tot['margen_total_pct']:.2f}%"
    )

    # 2. Margen bruto y margen bruto % por canal (noviembre 2026: 2026-11)
    consulta_canal_nov = """
    SELECT
        v.canal,
        SUM(v.cantidad * v.precio_unitario) AS ventas,
        SUM(v.cantidad * p.costo_unitario) AS costo_total,
        SUM(v.cantidad * v.precio_unitario) - SUM(v.cantidad * p.costo_unitario) AS margen_bruto,
        ROUND(
            (SUM(v.cantidad * v.precio_unitario) - SUM(v.cantidad * p.costo_unitario)) * 100.0
            / SUM(v.cantidad * v.precio_unitario),
            2
        ) AS margen_bruto_pct
    FROM ventas v
    JOIN productos p ON v.producto_id = p.producto_id
    WHERE strftime('%Y-%m', v.fecha) = '2026-11'
    GROUP BY v.canal
    ORDER BY v.canal;
    """
    df_nov = pd.read_sql_query(consulta_canal_nov, conexion)

    print("\n=== MARGEN POR CANAL (NOVIEMBRE 2026 / 2026-11) ===")
    for _, fila in df_nov.iterrows():
        print(
            f"{fila['canal']}: Margen bruto={fila['margen_bruto']:,.2f} | "
            f"Margen bruto %={fila['margen_bruto_pct']:.2f}%"
        )
    print(f"Total noviembre (suma márgenes canales): {df_nov['margen_bruto'].sum():,.2f}")

finally:
    conexion.close()