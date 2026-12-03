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

    consulta_mes = """
    SELECT
        strftime('%Y-%m', v.fecha) AS mes,
        SUM(v.cantidad * v.precio_unitario) AS ventas,
        COUNT(DISTINCT v.ticket_id) AS tickets,
        ROUND(
            SUM(v.cantidad * v.precio_unitario) * 1.0 / COUNT(DISTINCT v.ticket_id),
            2
        ) AS ticket_promedio
    FROM ventas v
    WHERE strftime('%Y-%m', v.fecha) IN ('2026-05', '2026-06')
    GROUP BY strftime('%Y-%m', v.fecha)
    ORDER BY mes;
    """
    df_mes = pd.read_sql_query(consulta_mes, conexion)

    mayo = df_mes[df_mes["mes"] == "2026-05"].iloc[0]
    junio = df_mes[df_mes["mes"] == "2026-06"].iloc[0]

    var_ventas_pct = ((junio["ventas"] - mayo["ventas"]) / mayo["ventas"]) * 100
    var_tickets_pct = ((junio["tickets"] - mayo["tickets"]) / mayo["tickets"]) * 100
    var_ticket_prom_pct = (
        (junio["ticket_promedio"] - mayo["ticket_promedio"]) / mayo["ticket_promedio"]
    ) * 100

    print("=== 1A. MAYO VS JUNIO 2026 (GLOBAL) ===")
    print(f"Ventas mayo:  {mayo['ventas']:,.2f}")
    print(f"Ventas junio: {junio['ventas']:,.2f}  (Var %: {var_ventas_pct:+.2f}%)")
    print(f"Tickets mayo:  {int(mayo['tickets'])}")
    print(f"Tickets junio: {int(junio['tickets'])}  (Var %: {var_tickets_pct:+.2f}%)")
    print(f"Ticket promedio mayo:  {mayo['ticket_promedio']:.2f}")
    print(f"Ticket promedio junio: {junio['ticket_promedio']:.2f}  (Var %: {var_ticket_prom_pct:+.2f}%)")

    # Diferencia en pesos (junio - mayo) por sucursal
    consulta_sucursal = """
    SELECT
        s.sucursal,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-05' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS ventas_mayo,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-06' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS ventas_junio,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-06' THEN v.cantidad * v.precio_unitario ELSE 0 END)
        - SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-05' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS dif_pesos
    FROM ventas v
    JOIN sucursales s ON v.sucursal_id = s.sucursal_id
    WHERE strftime('%Y-%m', v.fecha) IN ('2026-05', '2026-06')
    GROUP BY s.sucursal_id, s.sucursal
    ORDER BY dif_pesos ASC;
    """
    df_suc = pd.read_sql_query(consulta_sucursal, conexion)
    print("\n=== 1B. DIFERENCIA EN PESOS (JUNIO - MAYO) POR SUCURSAL ===")
    for _, r in df_suc.iterrows():
        print(
            f"{r['sucursal']}: Mayo={r['ventas_mayo']:,.2f} | "
            f"Junio={r['ventas_junio']:,.2f} | Dif={r['dif_pesos']:+,.2f}"
        )

    # Diferencia en pesos (junio - mayo) por canal
    consulta_canal = """
    SELECT
        v.canal,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-05' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS ventas_mayo,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-06' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS ventas_junio,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-06' THEN v.cantidad * v.precio_unitario ELSE 0 END)
        - SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-05' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS dif_pesos
    FROM ventas v
    WHERE strftime('%Y-%m', v.fecha) IN ('2026-05', '2026-06')
    GROUP BY v.canal
    ORDER BY dif_pesos ASC;
    """
    df_canal = pd.read_sql_query(consulta_canal, conexion)
    print("\n=== 1C. DIFERENCIA EN PESOS (JUNIO - MAYO) POR CANAL ===")
    for _, r in df_canal.iterrows():
        print(
            f"{r['canal']}: Mayo={r['ventas_mayo']:,.2f} | "
            f"Junio={r['ventas_junio']:,.2f} | Dif={r['dif_pesos']:+,.2f}"
        )

    # Diferencia en pesos (junio - mayo) por categoría
    consulta_categoria_jun_may = """
    SELECT
        p.categoria,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-05' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS ventas_mayo,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-06' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS ventas_junio,
        SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-06' THEN v.cantidad * v.precio_unitario ELSE 0 END)
        - SUM(CASE WHEN strftime('%Y-%m', v.fecha) = '2026-05' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS dif_pesos
    FROM ventas v
    JOIN productos p ON v.producto_id = p.producto_id
    WHERE strftime('%Y-%m', v.fecha) IN ('2026-05', '2026-06')
    GROUP BY p.categoria
    ORDER BY dif_pesos ASC;
    """
    df_cat_diff = pd.read_sql_query(consulta_categoria_jun_may, conexion)
    print("\n=== 1D. DIFERENCIA EN PESOS (JUNIO - MAYO) POR CATEGORÍA ===")
    for _, r in df_cat_diff.iterrows():
        print(
            f"{r['categoria']}: Mayo={r['ventas_mayo']:,.2f} | "
            f"Junio={r['ventas_junio']:,.2f} | Dif={r['dif_pesos']:+,.2f}"
        )

    # =========================================================
    # 2. VENTA EN LÍNEA: DOS TRIMESTRES
    # =========================================================
    consulta_trimestres = """
    SELECT
        CASE
            WHEN strftime('%Y-%m', v.fecha) BETWEEN '2025-12' AND '2026-02' THEN 'dic 2025-feb 2026'
            WHEN strftime('%Y-%m', v.fecha) BETWEEN '2026-09' AND '2026-11' THEN 'sep-nov 2026'
        END AS trimestre,
        SUM(CASE WHEN v.canal = 'En línea' THEN v.cantidad * v.precio_unitario ELSE 0 END) AS ventas_en_linea,
        SUM(v.cantidad * v.precio_unitario) AS ventas_totales,
        ROUND(
            SUM(CASE WHEN v.canal = 'En línea' THEN v.cantidad * v.precio_unitario ELSE 0 END) * 100.0
            / SUM(v.cantidad * v.precio_unitario),
            2
        ) AS participacion_linea_pct
    FROM ventas v
    WHERE strftime('%Y-%m', v.fecha) BETWEEN '2025-12' AND '2026-02'
       OR strftime('%Y-%m', v.fecha) BETWEEN '2026-09' AND '2026-11'
    GROUP BY trimestre
    ORDER BY trimestre;
    """
    df_trim = pd.read_sql_query(consulta_trimestres, conexion)
    print("\n=== 2. VENTA EN LÍNEA POR TRIMESTRE ===")
    for _, r in df_trim.iterrows():
        print(
            f"{r['trimestre']}: Ventas en línea=${r['ventas_en_linea']:,.2f} | "
            f"Participación={r['participacion_linea_pct']:.2f}%"
        )

    # =========================================================
    # 3. CATEGORÍAS, AÑO COMPLETO
    # =========================================================
    consulta_categorias_anio = """
    WITH ventas_cat AS (
        SELECT
            p.categoria,
            SUM(v.cantidad * v.precio_unitario) AS ventas,
            SUM(v.cantidad * p.costo_unitario) AS costo_total
        FROM ventas v
        JOIN productos p ON v.producto_id = p.producto_id
        GROUP BY p.categoria
    ),
    total_anio AS (
        SELECT SUM(ventas) AS ventas_totales FROM ventas_cat
    )
    SELECT
        vc.categoria,
        vc.ventas,
        ROUND(vc.ventas * 100.0 / ta.ventas_totales, 2) AS pct_ventas_totales,
        ROUND((vc.ventas - vc.costo_total) * 100.0 / vc.ventas, 2) AS margen_bruto_pct
    FROM ventas_cat vc
    CROSS JOIN total_anio ta
    ORDER BY vc.ventas DESC;
    """
    df_cat_anio = pd.read_sql_query(consulta_categorias_anio, conexion)
    print("\n=== 3. CATEGORÍAS (AÑO COMPLETO) ===")
    for _, r in df_cat_anio.iterrows():
        print(
            f"{r['categoria']}: Ventas=${r['ventas']:,.2f} | "
            f"% Ventas totales={r['pct_ventas_totales']:.2f}% | "
            f"Margen bruto %={r['margen_bruto_pct']:.2f}%"
        )
finally:
    conexion.close()