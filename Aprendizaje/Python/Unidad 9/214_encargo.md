# Ejercicio 214. Hechos de saldo o fotografía

## La idea (una sola)

Una venta registra un **movimiento**: cuántas unidades se vendieron. El inventario registra un **saldo**: cuántas unidades había en un momento específico. Son hechos distintos y cada fila responde una pregunta distinta.

Un saldo se puede sumar entre productos en una misma fecha para obtener el inventario total de ese día. Pero no conviene sumarlo entre fechas: el mismo inventario se vuelve a contar en cada fotografía.

| Fecha de la fotografía | Producto | Unidades disponibles |
| --- | --- | ---: |
| 2026-09-01 | P01 | 10 |
| 2026-09-01 | P02 | 5 |
| 2026-09-02 | P01 | 8 |
| 2026-09-02 | P02 | 9 |

El inventario total fue **15** el primer día y **17** el segundo. Si sumas todas las filas obtienes 32, pero no significa que hubiera 32 unidades distintas ni que se vendieran 32: son dos fotografías de días distintos. El saldo más reciente es 17.

En cambio, las unidades vendidas son movimientos. Si el primer día se vendieron 3 unidades de P01 y 2 de P02, y el segundo día 2 de P01 y 1 de P02, el total vendido en los dos días sí es 8.

La diferencia entre dos saldos tampoco basta para conocer las ventas. El inventario puede cambiar por compras recibidas, devoluciones, ajustes o mermas, además de las ventas.

## Sintaxis nueva

Una fotografía suele tener una fila por fecha y producto. La clave primaria compuesta evita guardar dos saldos para el mismo producto en la misma fecha:

```sql
PRIMARY KEY (fecha, producto_id)
```

Para obtener el saldo total de cada fecha, se suman los productos **dentro de cada día**:

```sql
SELECT fecha, SUM(unidades_disponibles) AS inventario_total
FROM inventario
GROUP BY fecha
ORDER BY fecha;
```

## Ejemplo ejecutable

Una tienda toma una fotografía de su inventario al cierre de cada día. Ejecútalo en una pestaña nueva de pgAdmin:

```sql
CREATE TEMP TABLE inventario_demo (
    fecha DATE NOT NULL,
    producto_id TEXT NOT NULL,
    unidades_disponibles INTEGER NOT NULL CHECK (unidades_disponibles >= 0),
    PRIMARY KEY (fecha, producto_id)
);

INSERT INTO inventario_demo (fecha, producto_id, unidades_disponibles)
VALUES
    (DATE '2026-09-01', 'P01', 10),
    (DATE '2026-09-01', 'P02', 5),
    (DATE '2026-09-02', 'P01', 8),
    (DATE '2026-09-02', 'P02', 9);

SELECT fecha, SUM(unidades_disponibles) AS inventario_total
FROM inventario_demo
GROUP BY fecha
ORDER BY fecha;
```

Resultado: el inventario total es **15** el 1 de septiembre y **17** el 2 de septiembre. Cada saldo diario puede sumarse entre productos; los saldos de días diferentes no se suman para representar un inventario único.

## Tu práctica (4 pasos)

Guarda el script como `214_hechos_saldo.sql` en la carpeta `Unidad 9`.

**Paso 1. Ventas como movimientos.** Crea `ventas_214` con `venta_id` como clave primaria, `fecha`, `producto_id` y `unidades_vendidas`. Inserta estas filas:

| venta_id | fecha | producto_id | unidades_vendidas |
| ---: | --- | --- | ---: |
| 1 | 2026-09-01 | P01 | 3 |
| 2 | 2026-09-01 | P02 | 2 |
| 3 | 2026-09-02 | P01 | 2 |
| 4 | 2026-09-02 | P02 | 1 |

**Paso 2. Inventario como fotografía.** Crea `inventario_214` con `fecha`, `producto_id` y `unidades_disponibles`. Usa una clave primaria compuesta por fecha y producto. Carga las cuatro filas de la tabla del ejemplo: P01 tiene 10 y luego 8 unidades; P02 tiene 5 y luego 9.

**Paso 3. Resume cada hecho por separado.** Calcula las unidades vendidas por fecha y el saldo de inventario por fecha. Debes obtener:

| Fecha | Unidades vendidas | Inventario total al cierre |
| --- | ---: | ---: |
| 2026-09-01 | 5 | 15 |
| 2026-09-02 | 3 | 17 |

**Paso 4. Compara periodos.** Calcula el total vendido en los dos días y el saldo de inventario al cierre del 2 de septiembre. El total vendido debe ser **8** y el saldo final **17**. No sumes los dos saldos diarios para responder cuánto inventario había al final.

## Preguntas de comprensión

1. ¿Qué representa una fila en `ventas_214` y qué representa una fila en `inventario_214`?
2. ¿Por qué sumar los saldos de ambos días da 32, pero no significa que hubiera 32 unidades en el inventario final?
3. Si el inventario baja de un día a otro, ¿por qué no se puede afirmar que esa diferencia sea exactamente la cantidad vendida?
4. ¿Cuál de las dos medidas puedes sumar entre fechas para obtener el total del periodo: unidades vendidas o saldo de inventario? Explica por qué.

**Lo que repasas:** granularidad (205), hechos aditivos y no aditivos (206), claves primarias (41–43), `GROUP BY` (41) y métricas (211).
