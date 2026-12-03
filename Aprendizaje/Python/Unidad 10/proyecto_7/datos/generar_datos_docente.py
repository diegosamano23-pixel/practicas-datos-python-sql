"""Genera los datos ficticios del Proyecto 7 (preparado por el docente).

Empresa ficticia: Papelería Tres Puntos, con 3 sucursales y venta en línea.
Periodo: 1 de diciembre de 2025 al 30 de noviembre de 2026.
Ejecutar desde esta carpeta: python generar_datos_docente.py
Con la misma semilla produce siempre los mismos archivos.
"""
import csv
import random
from datetime import date, timedelta

random.seed(256)

sucursales = [
    ("S1", "Centro", "2019-03-01"),
    ("S2", "Norte", "2021-08-15"),
    ("S3", "Sur", "2023-01-10"),
]

# producto_id, nombre, categoria, precio, costo
productos = [
    ("P01", "Cuaderno profesional", "Escolar", 45, 27),
    ("P02", "Paquete de lápices", "Escolar", 38, 21),
    ("P03", "Mochila básica", "Escolar", 320, 205),
    ("P04", "Juego de geometría", "Escolar", 55, 30),
    ("P05", "Colores de 24 piezas", "Escolar", 110, 64),
    ("P06", "Resma de papel carta", "Oficina", 115, 88),
    ("P07", "Folders tamaño carta (25)", "Oficina", 95, 60),
    ("P08", "Engrapadora", "Oficina", 140, 82),
    ("P09", "Plumas de gel (6)", "Oficina", 72, 40),
    ("P10", "Cartucho de tinta", "Oficina", 420, 340),
    ("P11", "Lienzo 30x40", "Arte", 130, 70),
    ("P12", "Acrílicos de 12 colores", "Arte", 185, 98),
    ("P13", "Pinceles (set)", "Arte", 90, 45),
    ("P14", "Block de dibujo", "Arte", 75, 38),
    ("P15", "Impresión a color (10 hojas)", "Servicios", 40, 14),
    ("P16", "Engargolado", "Servicios", 35, 10),
    ("P17", "Copias (50 hojas)", "Servicios", 30, 9),
]

# Estacionalidad mensual (regreso a clases en agosto y enero; junio bajo)
estacion = {12: 1.00, 1: 1.25, 2: 0.95, 3: 0.95, 4: 0.90, 5: 0.95,
            6: 0.72, 7: 0.95, 8: 1.55, 9: 1.10, 10: 1.00, 11: 1.05}
peso_categoria_escolar = {1: 2.2, 8: 2.8, 9: 1.6}

base_tickets = {"S1": 9, "S2": 6, "S3": 4}
crecimiento = {"S1": 0.00, "S2": 0.025, "S3": 0.01}   # por mes
en_linea_inicial, en_linea_final = 0.10, 0.24

inicio = date(2025, 12, 1)
fin = date(2026, 11, 30)
dias = (fin - inicio).days + 1

filas = []
ticket = 100000
for d in range(dias):
    dia = inicio + timedelta(days=d)
    meses_transcurridos = (dia.year - inicio.year) * 12 + dia.month - inicio.month
    fraccion = d / (dias - 1)
    p_linea = en_linea_inicial + (en_linea_final - en_linea_inicial) * fraccion
    fin_de_semana = 0.8 if dia.weekday() == 6 else 1.0
    for s_id, _, _ in sucursales:
        media = base_tickets[s_id] * estacion[dia.month] * fin_de_semana * (1 + crecimiento[s_id]) ** meses_transcurridos
        n = max(0, round(random.gauss(media, media ** 0.5)))
        for _ in range(n):
            ticket += 1
            canal = "En línea" if random.random() < p_linea else "Mostrador"
            pesos = []
            for p in productos:
                w = 1.0
                if p[2] == "Escolar":
                    w *= peso_categoria_escolar.get(dia.month, 1.0)
                if p[2] == "Servicios" and canal == "En línea":
                    w *= 0.2
                if p[3] >= 300:
                    w *= 0.35
                pesos.append(w)
            lineas = random.choices([1, 2, 3, 4], weights=[45, 32, 16, 7])[0]
            elegidos = random.sample(range(len(productos)), lineas) if lineas > 1 else [random.choices(range(len(productos)), weights=pesos)[0]]
            for num, idx in enumerate(elegidos, start=1):
                p = productos[idx]
                cantidad = random.choices([1, 2, 3, 5], weights=[60, 25, 10, 5])[0]
                filas.append([ticket, num, dia.isoformat(), s_id, canal, p[0], cantidad, p[3]])

with open("ventas.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["ticket_id", "linea", "fecha", "sucursal_id", "canal", "producto_id", "cantidad", "precio_unitario"])
    w.writerows(filas)

with open("productos.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["producto_id", "producto", "categoria", "precio_lista", "costo_unitario"])
    w.writerows(productos)

with open("sucursales.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sucursal_id", "sucursal", "fecha_apertura"])
    w.writerows(sucursales)

# Calendario (agregado para el 257): una fila por día, sin azar, así que no cambia los demás archivos.
with open("calendario.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["fecha", "anio", "mes_num", "anio_mes"])
    for d in range(dias):
        dia = inicio + timedelta(days=d)
        w.writerow([dia.isoformat(), dia.year, dia.month, f"{dia.year}-{dia.month:02d}"])

print("Lineas de venta:", len(filas), "| tickets:", ticket - 100000, "| dias de calendario:", dias)
