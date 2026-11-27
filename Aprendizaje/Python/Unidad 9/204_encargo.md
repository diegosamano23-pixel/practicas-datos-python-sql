# Ejercicio 204. OLTP y OLAP

La unidad 9 comienza con dos formas de trabajar con datos. **OLTP** atiende las operaciones del día, como registrar una venta o buscar un pedido por su identificador. **OLAP** resume muchos registros para responder preguntas de análisis, como cuánto vendió cada sucursal en un periodo.

No se distinguen solo por una palabra de SQL. Una consulta `SELECT` puede buscar una operación individual o resumir miles de filas; el propósito y el tipo de carga son distintos.

## Ejemplo ejecutable

Abre Query Tool en pgAdmin y ejecuta este bloque completo en una misma pestaña. `CREATE TEMP TABLE` crea una tabla temporal que dura mientras siga abierta esa conexión. No requiere instalar nada adicional.

```sql
CREATE TEMP TABLE ventas_demo_204 (
    venta_id INTEGER PRIMARY KEY,
    sucursal TEXT NOT NULL,
    importe NUMERIC(10, 2) NOT NULL
);

INSERT INTO ventas_demo_204 (venta_id, sucursal, importe)
VALUES (1, 'Norte', 45.00), (2, 'Sur', 70.00);

-- Buscar una operación individual
SELECT venta_id, sucursal, importe
FROM ventas_demo_204
WHERE venta_id = 2;

-- Resumir los importes por sucursal
SELECT sucursal, SUM(importe) AS importe_total
FROM ventas_demo_204
GROUP BY sucursal;
```

La primera consulta devuelve una venta específica. La segunda combina filas y devuelve un total por sucursal. Ejecuta cada consulta después de crear la tabla y cargar los datos.

## Tu práctica

Guarda el script como `204_oltp_olap.sql` en la carpeta `Unidad 9`. Trabaja en una pestaña nueva de Query Tool, en la misma conexión donde correrás todo el bloque.

### Paso 1. Prepara una tabla de ventas

Crea una tabla temporal `ventas_204` con estas columnas:

- `venta_id`, entero y clave primaria.
- `fecha`, tipo `DATE` y obligatoria.
- `sucursal`, texto y obligatoria.
- `importe`, `NUMERIC(10, 2)` y obligatorio.

Inserta estas cinco ventas:

| venta_id | fecha | sucursal | importe |
| ---: | --- | --- | ---: |
| 1 | 2026-10-03 | Norte | 120.00 |
| 2 | 2026-10-03 | Norte | 80.00 |
| 3 | 2026-10-04 | Sur | 150.00 |
| 4 | 2026-11-02 | Norte | 70.00 |
| 5 | 2026-11-03 | Sur | 200.00 |

### Paso 2. Consulta una operación

Escribe una consulta que busque únicamente la venta con `venta_id = 3` y muestre su identificador, fecha, sucursal e importe. Esta consulta representa una necesidad operativa: encontrar una transacción concreta.

Después registra una nueva venta para la sucursal Sur, de importe 50.00 y fecha 2026-11-04. Usa `BEGIN`, `INSERT` y `COMMIT` para que el registro se confirme como una transacción. Vuelve a consultarla por su `venta_id`.

### Paso 3. Analiza muchas operaciones juntas

Escribe una consulta que use `SUM(importe)` y `GROUP BY sucursal` para mostrar el importe total de cada sucursal. Después de insertar la sexta venta, los resultados deben ser Norte con 270.00 y Sur con 400.00.

Esta consulta es analítica porque resume varias ventas para comparar el desempeño de las sucursales.

## Preguntas de comprensión

1. ¿Cuál consulta corresponde a OLTP y cuál a OLAP? Explica usando la cantidad de filas que necesita revisar y el objetivo de cada una.
2. ¿La consulta con `SUM` serviría para registrar una nueva venta? ¿Por qué?
3. ¿Por qué el hecho de que ambas consultas usen `SELECT` no significa que tengan el mismo propósito?
