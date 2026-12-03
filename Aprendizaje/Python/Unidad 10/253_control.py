import pandas as pd
import sqlite3

ventas = pd.read_csv("253_ventas_grandes.csv")

conexion = sqlite3.connect(":memory:")

try:
    filas = ventas.to_sql("ventas", conexion, index=False)
    print("Filas cargadas: ", filas)

    consulta = pd.read_sql_query(
        """
        SELECT 
            SUM(importe) AS total_importe,
            COUNT(*) AS filas
        FROM ventas
        WHERE importe > 500
        """,
        conexion
    )

    print("Total de importe: $", consulta["total_importe"].iloc[0])
    print("Filas que cumplen:", consulta["filas"].iloc[0])
finally:
    conexion.close()