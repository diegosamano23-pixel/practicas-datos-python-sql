import pandas as pd
import sqlite3

ventas = pd.read_csv("248_ventas_diarias.csv")

conexion = sqlite3.connect(":memory:")

try:
    filas = ventas.to_sql("ventas", conexion, index=False)
    print("Filas cargadas: ", filas)

    total_noviembre = pd.read_sql_query(
        """
        SELECT 
            SUM(importe) AS importe_total
        FROM ventas
        WHERE
            fecha BETWEEN '2026-11-01' AND '2026-11-20'
        """,
        conexion
    )
    total_octubre = pd.read_sql_query(
        """
        SELECT 
            SUM(importe) AS importe_total
        FROM ventas
        WHERE
            fecha BETWEEN '2026-10-01' AND '2026-10-20'
        """,
        conexion
    )
    ventas_canal_nov = pd.read_sql_query(
        """
        SELECT 
            canal,
            SUM(importe) AS importe_canal
        FROM ventas
        WHERE
            fecha BETWEEN '2026-11-01' AND '2026-11-20'
        GROUP BY canal
        """,
        conexion
    )
    ventas_canal_oct = pd.read_sql_query(
        """
        SELECT 
            canal,
            SUM(importe) AS importe_canal
        FROM ventas
        WHERE
            fecha BETWEEN '2026-10-01' AND '2026-10-20'
        GROUP BY canal
        """,
        conexion
    )
    dia8_noviembre = pd.read_sql_query(
        """
        SELECT 
            SUM(importe) AS importe_8
        FROM ventas
        WHERE
            fecha = '2026-11-08'
        """,
        conexion
    )
    dia8_octubre = pd.read_sql_query(
        """
        SELECT 
            SUM(importe) AS importe_8
        FROM ventas
        WHERE
            fecha = '2026-10-08'
        """,
        conexion
    )
    filas_noviembre = pd.read_sql_query(
        """
        SELECT 
            COUNT(*) AS filas_total
        FROM ventas
        WHERE
            fecha BETWEEN '2026-11-01' AND '2026-11-20'
        """,
        conexion
    )
    filas_octubre = pd.read_sql_query(
        """
        SELECT 
            COUNT(*) AS filas_total
        FROM ventas
        WHERE
            fecha BETWEEN '2026-10-01' AND '2026-10-20'
        """,
        conexion
    )

    octubre_completo = pd.read_sql_query(
        """
        SELECT COALESCE(SUM(importe), 0) AS importe_oct_completo
        FROM ventas
        WHERE fecha BETWEEN '2026-10-01' AND '2026-10-31'
        """,
        conexion
    )

    val_nov = total_noviembre["importe_total"].iloc[0]
    val_oct = total_octubre["importe_total"].iloc[0]

    map_nov = dict(zip(ventas_canal_nov["canal"], ventas_canal_nov["importe_canal"]))
    map_oct = dict(zip(ventas_canal_oct["canal"], ventas_canal_oct["importe_canal"]))

    val_tienda_nov = map_nov.get("tienda", 0)
    val_web_nov = map_nov.get("web", 0)
    val_tienda_oct = map_oct.get("tienda", 0)
    val_web_oct = map_oct.get("web", 0)

    val_dia8_nov = dia8_noviembre["importe_8"].iloc[0]
    val_dia8_oct = dia8_octubre["importe_8"].iloc[0]

    n_filas_nov = filas_noviembre["filas_total"].iloc[0]
    n_filas_oct = filas_octubre["filas_total"].iloc[0]

    val_oct_completo = octubre_completo["importe_oct_completo"].iloc[0]

    variacion = val_nov - val_oct
    variacion_pct = round(((val_nov - val_oct) / val_oct) * 100, 2) if val_oct != 0 else None
    if variacion_pct is None:
        print("La variación porcentual no es posible calcularse.")
    else:
        diferencia_oct_completo = val_oct_completo - val_oct

    print("\n--- RESULTADOS DE CONTROL ---")
    print(f"Ventas (nov 1-20): {val_nov} | Filas: {n_filas_nov}")
    print(f"Ventas mes anterior (oct 1-20): {val_oct} | Filas: {n_filas_oct}")
    print(f"Variación: {variacion} | Variación %: {variacion_pct}%")
    print(f"Tienda -> Nov: {val_tienda_nov} | Oct: {val_tienda_oct}")
    print(f"Web    -> Nov: {val_web_nov} | Oct: {val_web_oct}")
    print(f"Día 8  -> Nov: {val_dia8_nov} | Oct: {val_dia8_oct}")
    print(f"Octubre completo (1-31): {val_oct_completo} | Diferencia vs oct 1-20 ({val_oct}): {diferencia_oct_completo}")
finally:
    conexion.close()