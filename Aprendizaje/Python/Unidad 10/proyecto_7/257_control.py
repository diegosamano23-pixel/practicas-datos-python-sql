from pathlib import Path
import pandas as pd
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "datos"

ventas = pd.read_csv(DATA_DIR / "ventas.csv")
productos = pd.read_csv(DATA_DIR / "productos.csv")
sucursales = pd.read_csv(DATA_DIR / "sucursales.csv")

conexion = sqlite3.connect(":memory:")

try:
    ventas.to_sql("ventas", conexion, index=False, if_exists="replace")
    productos.to_sql("productos", conexion, index=False, if_exists="replace")
    sucursales.to_sql("sucursales", conexion, index=False, if_exists="replace")

    q_ventas_mes = """
    SELECT
        strftime('%Y-%m', v.fecha) AS mes,
        SUM(v.cantidad * v.precio_unitario) AS ventas
    FROM ventas v
    GROUP BY strftime('%Y-%m', v.fecha)
    ORDER BY mes;
    """
    df_ventas_mes = pd.read_sql_query(q_ventas_mes, conexion)

    print("=== VENTAS POR MES ===")
    for _, fila in df_ventas_mes.iterrows():
        print(f"{fila['mes']}: {fila['ventas']:,.2f}")

    q_margen_sucursal_nov = """
    SELECT
        s.sucursal,
        SUM(v.cantidad * v.precio_unitario) AS ventas,
        SUM(v.cantidad * p.costo_unitario) AS costo,
        SUM(v.cantidad * v.precio_unitario) - SUM(v.cantidad * p.costo_unitario) AS margen_bruto_pesos
    FROM ventas v
    JOIN productos p ON v.producto_id = p.producto_id
    JOIN sucursales s ON v.sucursal_id = s.sucursal_id
    WHERE strftime('%Y-%m', v.fecha) = '2026-11'
    GROUP BY s.sucursal_id, s.sucursal
    ORDER BY s.sucursal;
    """
    df_margen_suc = pd.read_sql_query(q_margen_sucursal_nov, conexion)

    print("\n=== MARGEN BRUTO ($) POR SUCURSAL EN NOVIEMBRE 2026 ===")
    for _, row in df_margen_suc.iterrows():
        print(f"{row['sucursal']}: {row['margen_bruto_pesos']:,.2f}")

    # 3. Variación % de noviembre contra octubre y de junio contra mayo
    df_ventas_mes["ventas_mes_anterior"] = df_ventas_mes["ventas"].shift(1)
    df_ventas_mes["var_pct_mes_anterior"] = (
        (df_ventas_mes["ventas"] - df_ventas_mes["ventas_mes_anterior"])
        / df_ventas_mes["ventas_mes_anterior"]
        * 100
    )

    print("\n=== VARIACIÓN % MES ANTERIOR (2026-11 Y 2026-06) ===")
    for mes_objetivo in ["2026-11", "2026-06"]:
        fila = df_ventas_mes[df_ventas_mes["mes"] == mes_objetivo].iloc[0]
        print(
            f"{mes_objetivo}: actual={fila['ventas']:,.2f} | "
            f"anterior={fila['ventas_mes_anterior']:,.2f} | "
            f"var={fila['var_pct_mes_anterior']:.2f}%"
        )  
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