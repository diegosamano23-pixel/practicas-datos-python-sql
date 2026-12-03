import sqlite3
import pandas as pd

prestamos = pd.read_csv("248_ej_prestamos_dia.csv")

conexion = sqlite3.connect(":memory:")
try:
    filas = prestamos.to_sql("prestamos", conexion, index=False)
    print("Filas cargadas:", filas)

    febrero = pd.read_sql_query(
        """
        SELECT SUM(prestamos) AS feb_1_10
        FROM prestamos
        WHERE fecha BETWEEN '2026-02-01' AND '2026-02-10'
        """,
        conexion,
    )
    print(febrero)

    enero_completo = pd.read_sql_query(
        """
        SELECT SUM(prestamos) AS enero
        FROM prestamos
        WHERE fecha BETWEEN '2026-01-01' AND '2026-01-31'
        """,
        conexion,
    )
    print(enero_completo)
finally:
    conexion.close()