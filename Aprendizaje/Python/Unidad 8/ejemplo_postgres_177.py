from getpass import getpass

import psycopg


with psycopg.connect(
    host="localhost",
    port=5432,
    dbname="practica_datos",
    user="postgres",
    password=getpass("Contraseña de PostgreSQL: "),
    connect_timeout=5,
    autocommit=True,
) as conexion:
    with conexion.cursor() as cursor:
        with conexion.transaction():
            cursor.execute("SELECT upper(%s::text)", ("norte",))
            fila = cursor.fetchone()
        print(fila[0])
