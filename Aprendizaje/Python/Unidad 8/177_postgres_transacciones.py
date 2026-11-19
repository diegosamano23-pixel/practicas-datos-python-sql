from getpass import getpass
import psycopg

with psycopg.connect(
    host = "localhost",
    port = 5432,
    dbname = "practica_datos",
    user = "postgres",
    password = getpass("Constraseña de PostgreSQL: "),
    connect_timeout = 5,
    autocommit=True,
) as conexion:
    with conexion.cursor() as cursor:
        cursor.execute("CREATE TEMP TABLE pedidos_177 (" \
        "codigo TEXT PRIMARY KEY," \
        "cantidad INTEGER NOT NULL CHECK (cantidad > 0));")
        with conexion.transaction():
            cursor.execute("INSERT INTO pedidos_177 (codigo, cantidad) VALUES (%s, %s)", ("P101", 2))
            cursor.execute("INSERT INTO pedidos_177 (codigo, cantidad) VALUES (%s, %s)", ("P102", 4))
        cursor.execute("SELECT * FROM pedidos_177 ORDER BY codigo ASC")
        filas = cursor.fetchall()
        print(filas)
        try:
            with conexion.transaction():
                cursor.execute("INSERT INTO pedidos_177 (codigo, cantidad) VALUES (%s, %s)", ("P103", 1))
                cursor.execute("INSERT INTO pedidos_177 (codigo, cantidad) VALUES (%s, %s)", ("P104", 0))
        except psycopg.errors.CheckViolation:
            print("La cantidad debe de ser mayor que 0")
        cursor.execute("SELECT * FROM pedidos_177 ORDER BY codigo ASC")
        filas = cursor.fetchall()
        print(filas)
