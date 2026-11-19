import psycopg
from getpass import getpass

clave = getpass("Contraseña de PostgreSQL: ")

try:
    with psycopg.connect(
        host = "localhost",
        port = 5432,
        dbname = 'practica_datos',
        user = "postgres",
        password = clave,
        connect_timeout = 5

    ) as conexion:
        try:
            with conexion.cursor() as cursor:
                while True:
                    producto_id = input("ID de producto a consultar: ")
                    try:
                        producto_id = int(producto_id)
                        break
                    except ValueError:
                        print('Ingrese un id - Entero positivo')
                cursor.execute(
                    "SELECT id, nombre, cantidad, precio FROM productos WHERE id = %s",
                    (producto_id,),
                )
                fila = cursor.fetchone()
                if fila == None:
                    print(f"No existe el producto con el id: {producto_id}")
                else:
                    print("---------------------------")
                    print(f"ID de producto: {fila[0]}")
                    print(f"Nombre: {fila[1]}")
                    print(f"Cantidad: {fila[2]}")
                    print(f"Precio: ${fila[3]}")
                    importe = fila[2] * fila[3]
                    print(f"El importe total de este producto es de: ${importe}")
        except psycopg.Error:
            print("Falló la consulta")
except psycopg.Error:
    print("Falló la conexión")
