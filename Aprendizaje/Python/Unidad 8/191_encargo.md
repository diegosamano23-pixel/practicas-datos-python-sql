# Ejercicio 191. Upsert por clave

En el 190 la huella permitía reconocer un archivo repetido. Aquí PostgreSQL decide qué hacer con cada fila usando su clave. Un **upsert** inserta la fila si la clave es nueva y la actualiza si ya existe. En PostgreSQL se escribe con `INSERT ... ON CONFLICT ... DO UPDATE`. [PostgreSQL, INSERT](https://www.postgresql.org/docs/18/sql-insert.html#SQL-ON-CONFLICT).

## Ejemplo en pgAdmin

Abre Query Tool en tu base de práctica. Pega y ejecuta este bloque completo en una pestaña nueva. La tabla temporal existe durante la sesión. Haz las comprobaciones en la misma pestaña.

```sql
CREATE TEMP TABLE clientes_demo_191 (
    cliente_id TEXT PRIMARY KEY,
    ciudad TEXT NOT NULL
);

INSERT INTO clientes_demo_191 (cliente_id, ciudad)
VALUES ('C1', 'Culiacán');

INSERT INTO clientes_demo_191 (cliente_id, ciudad)
VALUES ('C1', 'Mazatlán'), ('C2', 'Los Mochis')
ON CONFLICT (cliente_id) DO UPDATE
SET ciudad = EXCLUDED.ciudad;

SELECT cliente_id, ciudad
FROM clientes_demo_191
ORDER BY cliente_id;
```

- `PRIMARY KEY` establece que cada `cliente_id` sea único.
- `ON CONFLICT (cliente_id)` indica la clave que PostgreSQL revisa al intentar insertar.
- `EXCLUDED.ciudad` toma la ciudad que venía en el nuevo `INSERT`. Para `C1`, PostgreSQL escribe `Mazatlán`. Para `C2`, inserta una fila con `Los Mochis`.

La consulta final debe mostrar dos filas, `C1 / Mazatlán` y `C2 / Los Mochis`. [PostgreSQL, tablas temporales](https://www.postgresql.org/docs/18/sql-createtable.html).

## Tu práctica

Guarda el SQL como `191_upsert.sql` en Unidad 8. La entrada es un lote con la cantidad actual de dos productos. La salida es una tabla con una fila por producto.

### Paso 1. Crea la tabla y confirma el dato inicial

En una pestaña de Query Tool, ejecuta este bloque una vez. El resultado debe mostrar `A1 / 2`.

```sql
CREATE TEMP TABLE inventario_191 (
    producto_id TEXT PRIMARY KEY,
    cantidad INTEGER NOT NULL
);

INSERT INTO inventario_191 (producto_id, cantidad)
VALUES ('A1', 2);

SELECT producto_id, cantidad
FROM inventario_191
ORDER BY producto_id;
```

### Paso 2. Escribe un upsert para el lote nuevo

Debajo del primer bloque, escribe una sola instrucción que reciba `('A1', 5)` y `('B2', 1)`. Usa el `INSERT` de clientes como referencia. Cambia la tabla a `inventario_191`, usa `producto_id` en `ON CONFLICT` y toma la cantidad entrante con `EXCLUDED.cantidad`. Ejecuta solo ese `INSERT`, luego vuelve a ejecutar el `SELECT` del paso 1.

| producto_id | cantidad |
| --- | --- |
| A1 | 5 |
| B2 | 1 |

### Paso 3. Repite el lote

Selecciona y ejecuta otra vez el mismo `INSERT` del paso 2 en la misma pestaña. Al volver a consultar, deben seguir apareciendo esas dos filas con cantidades 5 y 1.

## Preguntas de comprensión

1. ¿Por qué `A1` termina con 5 unidades y qué valor representa `EXCLUDED.cantidad` en ese caso?
2. ¿Qué regla de la tabla impide que aparezca una segunda fila de `A1`?
