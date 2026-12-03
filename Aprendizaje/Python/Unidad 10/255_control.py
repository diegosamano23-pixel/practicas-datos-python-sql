import pandas as pd
import sqlite3

ventas = pd.read_csv("248_ventas_diarias.csv")
canales = pd.read_csv("255_canales.csv")

conexion = sqlite3.connect(":memory:")

try:
    filas_ventas = ventas.to_sql("ventas", conexion, index=False) 
    print("Filas de ventas cargadas: ", filas_ventas)

    consulta = pd.read_sql_query(
        """
        SELECT 
            canal,
            SUM(importe) AS total_importe,
            COUNT(*) AS filas
        FROM ventas
        GROUP BY canal
        ORDER BY canal
        """,
        conexion
    )
    importe_tienda = consulta["total_importe"].iloc[0]
    importe_web = consulta["total_importe"].iloc[1]
    filas_tienda = consulta["filas"].iloc[0]
    filas_web = consulta["filas"].iloc[1]
    print("El importe total en tienda es: $", importe_tienda)
    print("El importe total en web es: $", importe_web)
    print("Filas en tienda: ", filas_tienda)
    print("Filas en web: ", filas_web)
    print("Total importe: $", importe_tienda + importe_web)
    print("Total filas: ", filas_web + filas_tienda)
finally:
    conexion.close()