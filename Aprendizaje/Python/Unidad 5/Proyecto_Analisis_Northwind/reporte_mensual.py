import psycopg
from getpass import getpass

def obtener_resumen(clave, inicio, fin):
    with psycopg.connect(
        host = "localhost",
        port = 5432,
        dbname = 'northwind',
        user = "postgres",
        password = clave,
        connect_timeout = 5
    ) as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT COUNT(*) AS cantidad_pedidos FROM orders WHERE order_date >= %s AND order_date < %s",
                (inicio, fin),
            )
            reporte_1 = cursor.fetchone()[0]
            cursor.execute(
                "SELECT COUNT(DISTINCT(order_details.order_id)) AS cantidad_pedidos, "
                "COUNT(order_details.order_id) AS cantidad_lineas, "
                "COALESCE(SUM(order_details.quantity),0) AS unidades_totales, "
                "COALESCE(SUM(order_details.quantity * CAST(order_details.unit_price AS NUMERIC(10,2))),0) AS importe_total "
                "FROM order_details "
                "INNER JOIN orders "
                "ON order_details.order_id = orders.order_id "
                "WHERE order_date >= %s "
                "AND order_date < %s;",
                (inicio, fin),
            )
            reporte_2 = cursor.fetchone()
    return reporte_1, reporte_2

if __name__ == '__main__':
    print("TRABAJANDO CON LA BASE DE DATOS: NORTHWIND \n")

    clave = getpass("Contraseña de PostgreSQL: ")
    inicio = input("Ingrese la fecha de inicio (AÑO-MES-DIA): ")
    fin = input("Ingrese la fecha final (AÑO-MES-DIA): ")
    try:
        r1, r2 = obtener_resumen(clave, inicio, fin)
        pedidos, lineas, unidades, importe = r2
        if r1 == pedidos:
            print("El conteo de pedidos coincide: está verificado")
            print("------------------------------")
            print(f"Cantidad de pedidos: {pedidos}")
            print(f"Cantidad de líneas: {lineas}")
            print(f"Unidades vendidas: {unidades}")
            print(f"Importe antes de descuentos y sin envío: ${importe:.2f}")
        else:
            print("Hay una variación entre las consultas")
    except psycopg.Error as error:
        print("Error al conectar o consultar PostgreSQL: \n", error)
