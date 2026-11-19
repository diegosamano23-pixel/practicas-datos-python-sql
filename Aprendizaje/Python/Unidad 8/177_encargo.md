# Ejercicio 177. Integración con PostgreSQL

En el 176 aislaste las pruebas con archivos temporales. En este ejercicio vas a usar una tabla temporal de PostgreSQL para practicar cómo un pipeline guarda un lote de datos. Una **transacción** agrupa operaciones. Si todas funcionan, PostgreSQL las confirma con `COMMIT`. Si una falla y se revierte la transacción con `ROLLBACK`, se deshacen también los cambios anteriores de ese mismo bloque.

## Entorno

Se verificó que PostgreSQL está iniciado y que el entorno virtual de la carpeta Python puede importar `psycopg`. Desde Unidad 8 comprueba el paquete así.

```powershell
& "..\.venv\Scripts\python.exe" -m pip show psycopg
```

Si falta en ese entorno, instala `psycopg[binary]` con ese mismo Python.

```powershell
& "..\.venv\Scripts\python.exe" -m pip install "psycopg[binary]"
```

## Ejemplo

Guarda este ejemplo como `ejemplo_postgres_177.py`. Usa la configuración del ejercicio 76. Si tu base local de práctica tiene otro nombre, sustituye `practica_datos`. `getpass()` te pide la contraseña sin mostrarla mientras escribes. Usa tu contraseña local.

```python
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
```

- `psycopg.connect()` recibe los datos de conexión. Su bloque `with` cierra la conexión al salir. El cursor envía instrucciones y recupera las filas.
- `execute()` recibe por separado la instrucción SQL y sus valores. `%s` representa un valor. La coma de `("norte",)` forma una tupla de un elemento. `fetchone()` devuelve la primera fila y `fila[0]` toma su primera columna. [Psycopg, parámetros SQL](https://www.psycopg.org/psycopg3/docs/basic/params.html).
- Con `autocommit=True`, las instrucciones fuera de un bloque explícito se ejecutan por separado. `with conexion.transaction():` abre una transacción para agrupar las instrucciones de su bloque. Al salir normalmente confirma los cambios. Si una excepción sale del bloque, revierte los cambios de esa transacción. [Psycopg, bloques de transacción](https://www.psycopg.org/psycopg3/docs/basic/transactions.html#transaction-contexts).

Desde PowerShell en Unidad 8, ejecuta el archivo. Al conectarse correctamente, debe mostrar `NORTE`.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_postgres_177.py
```

## Tu práctica

1. Crea `177_postgres_transacciones.py`. Reutiliza la conexión del ejemplo. Antes de los dos bloques de transacción, crea la tabla temporal con el cursor. Haz todo con la misma conexión. PostgreSQL elimina la tabla al cerrar la sesión. [PostgreSQL, tablas temporales](https://www.postgresql.org/docs/18/sql-createtable.html#SQL-CREATETABLE-TEMPORARY).

   ```sql
   CREATE TEMP TABLE pedidos_177 (
       codigo TEXT PRIMARY KEY,
       cantidad INTEGER NOT NULL CHECK (cantidad > 0)
   );
   ```

2. En un primer `with conexion.transaction():`, inserta `("P101", 2)` y `("P102", 4)` usando `INSERT INTO pedidos_177 (codigo, cantidad) VALUES (%s, %s)` y pasando los valores como segundo argumento de `execute()`. Al salir del bloque, consulta las filas con `SELECT codigo, cantidad FROM pedidos_177 ORDER BY codigo` y muéstralas con `fetchall()`.
3. En un segundo bloque, intenta insertar `("P103", 1)` y luego `("P104", 0)`. La segunda inserción viola el `CHECK`. Coloca el `try` alrededor de todo el `with conexion.transaction():` y captura `psycopg.errors.CheckViolation` en el `except`, fuera del bloque, para mostrar que se revirtió el lote.
4. Vuelve a consultar y mostrar las filas. Antes y después del segundo lote deben aparecer solo `[("P101", 2), ("P102", 4)]`. Ejecuta el programa con el mismo Python del entorno virtual.

```powershell
& "..\.venv\Scripts\python.exe" .\177_postgres_transacciones.py
```

## Preguntas de comprensión

1. ¿Por qué desaparece `P103` si su propia cantidad era válida? ¿Por qué siguen `P101` y `P102`?
2. En `execute()`, ¿qué recibe PostgreSQL como valor cuando un código contiene una comilla, y para qué conviene pasar el valor por separado de la consulta?
