# Ejercicio 206. Hechos, dimensiones y aditividad

## Qué problema resuelve

En el 205 declaraste qué representa cada fila. Ahora vas a separar las columnas según su papel. Una tabla de ventas «plana» mezcla dos tipos de información:

- **Hecho:** el evento que se mide, al grano declarado. Por ejemplo, una línea de pedido.
- **Medida:** el número del hecho que se agrega, como la cantidad o el importe.
- **Dimensión:** el contexto con el que se filtra y agrupa: qué producto, qué sucursal, qué fecha. Sus columnas descriptivas (categoría, ciudad) se llaman **atributos**.

**Por qué se usa en equipos reales:** si los atributos se guardan una sola vez en una tabla de dimensión, un cambio (por ejemplo, la categoría de un producto) se corrige en un solo lugar. La tabla de hechos queda delgada y solo guarda claves y medidas. El esquema estrella del ejercicio 207 parte de esta separación.

### Aditividad: no todas las medidas se pueden sumar

| Tipo | Se puede sumar… | Ejemplo | Cómo se agrega bien |
| --- | --- | --- | --- |
| **Aditiva** | por cualquier dimensión | importe, cantidad vendida | `SUM` directo |
| **Semiaditiva** | por algunas dimensiones, pero **no a lo largo del tiempo** | existencias, saldo de una cuenta | Sumar entre sucursales en una misma fecha; para el periodo, tomar el último cierre |
| **No aditiva** | por ninguna dimensión | precio unitario, porcentaje, promedio | Recalcularla desde sus componentes aditivos: `SUM(numerador) / SUM(denominador)` |

Sumar una medida que no es aditiva no da error: SQL devuelve un número que parece válido pero no significa nada. Por eso hay que clasificar cada medida antes de agregarla.

## Sintaxis nueva

**1. Crear una tabla a partir de una consulta.** `CREATE TABLE … AS SELECT` crea la tabla y la llena con el resultado de la consulta. Con `DISTINCT`, cada combinación aparece una sola vez, que es lo que necesita una dimensión.

```sql
CREATE TEMP TABLE nueva_tabla AS
SELECT DISTINCT columna_1, columna_2
FROM tabla_origen;
```

Las columnas toman el nombre y el tipo del `SELECT`. Esta forma no declara clave primaria; por eso la unicidad se comprueba después con `GROUP BY … HAVING`, como en el 205.

**2. Redondear.** `ROUND(valor, 2)` devuelve el valor con 2 decimales.

**3. División con enteros.** En PostgreSQL, un entero dividido entre otro entero descarta los decimales: `5 / 10` da `0`. Si una de las partes es `NUMERIC`, el resultado conserva los decimales. Un truco común es multiplicar por `100.0`, que es `NUMERIC`: `100.0 * 5 / 10` da 50 con decimales, y PostgreSQL lo muestra como `50.0000000000000000`. Por eso se acompaña de `ROUND`.

## Ejemplo ejecutable

Abre una pestaña nueva de Query Tool en `practica_datos` y ejecuta el bloque completo. Usa otros datos: las clases de un gimnasio.

```sql
-- Una fila representa una clase impartida, identificada por clase_id.
CREATE TEMP TABLE clases_planas_demo (
    clase_id INTEGER PRIMARY KEY,
    fecha DATE NOT NULL,
    sede TEXT NOT NULL,
    ciudad TEXT NOT NULL,
    asistentes INTEGER NOT NULL,
    cupo INTEGER NOT NULL
);

INSERT INTO clases_planas_demo (clase_id, fecha, sede, ciudad, asistentes, cupo)
VALUES
    (1, '2026-11-10', 'Lomas', 'Puebla', 18, 20),
    (2, '2026-11-10', 'Lomas', 'Puebla', 5, 10),
    (3, '2026-11-11', 'Centro', 'Atlixco', 12, 30);

-- Dimensión: cada sede con su ciudad, una sola vez
CREATE TEMP TABLE dim_sede_demo AS
SELECT DISTINCT sede, ciudad
FROM clases_planas_demo;

SELECT * FROM dim_sede_demo;

-- Medida aditiva: los asistentes se suman sin problema
SELECT sede, SUM(asistentes) AS asistentes
FROM clases_planas_demo
GROUP BY sede;

-- Medida no aditiva: la ocupación de cada clase
SELECT clase_id, ROUND(100.0 * asistentes / cupo, 1) AS ocupacion_pct
FROM clases_planas_demo;

-- La ocupación total se recalcula con sus componentes
SELECT ROUND(100.0 * SUM(asistentes) / SUM(cupo), 1) AS ocupacion_global_pct
FROM clases_planas_demo;

-- Medida semiaditiva: socios inscritos al cierre de cada día
CREATE TEMP TABLE socios_cierre_demo (
    fecha DATE NOT NULL,
    sede TEXT NOT NULL,
    socios INTEGER NOT NULL,
    PRIMARY KEY (fecha, sede)
);

INSERT INTO socios_cierre_demo (fecha, sede, socios)
VALUES
    ('2026-11-10', 'Lomas', 120),
    ('2026-11-10', 'Centro', 80),
    ('2026-11-11', 'Lomas', 122),
    ('2026-11-11', 'Centro', 80);

-- Válido: sumar sedes dentro de una misma fecha
SELECT fecha, SUM(socios) AS socios_totales
FROM socios_cierre_demo
GROUP BY fecha;

-- Engañoso: sumar también a lo largo de las fechas
SELECT SUM(socios) AS suma_sin_sentido
FROM socios_cierre_demo;
```

Resultados:

- `dim_sede_demo` tiene 2 filas: Lomas–Puebla y Centro–Atlixco. La tabla plana repetía Lomas–Puebla en dos clases.
- Asistentes: Lomas 23 y Centro 12, que suman 35. Al sumar las partes se obtiene el total.
- Ocupación por clase: 90.0, 50.0 y 40.0. **Sumarlas daría 180 %**, y su promedio simple daría 60 %. La ocupación real es 35 / 60 = **58.3 %**.
- Socios por fecha: 200 el día 10 y 202 el día 11. La suma de todo da **402**, pero el gimnasio nunca tuvo 402 socios: contó a las mismas personas dos veces. Para saber cuántos socios hay hoy se toma el último cierre: 202.

## Tu práctica

Guarda el script como `206_hechos_dimensiones.sql` en la carpeta `Unidad 9`. Ejecuta todo en una misma pestaña de Query Tool.

Datos: ventas de una papelería con dos sucursales, en formato plano.

| pedido_id | linea | fecha | sucursal | ciudad | producto | categoria | cantidad | precio_unitario |
| ---: | ---: | --- | --- | --- | --- | --- | ---: | ---: |
| 201 | 1 | 2026-11-02 | Centro | Puebla | Cuaderno | Papelería | 4 | 35.00 |
| 201 | 2 | 2026-11-02 | Centro | Puebla | Pluma | Escritura | 10 | 12.00 |
| 202 | 1 | 2026-11-02 | Norte | Cholula | Pluma | Escritura | 2 | 12.00 |
| 202 | 2 | 2026-11-02 | Norte | Cholula | Mochila | Mochilas | 1 | 450.00 |
| 203 | 1 | 2026-11-03 | Centro | Puebla | Cuaderno | Papelería | 1 | 35.00 |
| 204 | 1 | 2026-11-03 | Norte | Cholula | Pluma | Escritura | 5 | 10.00 |

La venta del pedido 204 tuvo un descuento: la pluma se vendió a 10.00.

Existencias de plumas al cierre de cada día:

| fecha | sucursal | existencias |
| --- | --- | ---: |
| 2026-11-02 | Centro | 30 |
| 2026-11-02 | Norte | 23 |
| 2026-11-03 | Centro | 30 |
| 2026-11-03 | Norte | 18 |

### Paso 1. Clasifica las columnas

Al inicio del script, en comentarios SQL:

1. Declara la granularidad de la tabla plana con la frase del 205.
2. Clasifica cada columna como **clave del hecho**, **dimensión o atributo**, o **medida**. Para cada medida, indica si es aditiva, semiaditiva o no aditiva.

### Paso 2. Carga la tabla plana y crea las dimensiones

1. Crea `ventas_planas_206` con las nueve columnas (`precio_unitario` como `NUMERIC(10, 2)`) y su clave primaria compuesta. Inserta las seis filas.
2. Con `CREATE TEMP TABLE … AS SELECT DISTINCT`, crea `dim_producto_206` (producto y categoría) y `dim_sucursal_206` (sucursal y ciudad).
3. Comprueba con `GROUP BY … HAVING COUNT(*) > 1` que en cada dimensión el nombre del producto y el de la sucursal no se repiten. Ninguna de las dos consultas debe devolver filas.

### Paso 3. Crea la tabla de hechos y concilia

1. Con `CREATE TEMP TABLE … AS SELECT`, crea `hechos_ventas_206` con las claves del hecho, las columnas que la unen con cada dimensión, `cantidad`, `precio_unitario` y una columna calculada `importe` (`cantidad * precio_unitario`). No incluyas `ciudad` ni `categoria`.
2. Comprueba que no se perdieron ni se duplicaron filas: compara `COUNT(*)` y el importe total de `ventas_planas_206` con los de `hechos_ventas_206`. Deben coincidir: 6 filas y **819.00**.

### Paso 4. Agrega cada medida según su tipo

1. **Aditiva:** importe por categoría, uniendo `hechos_ventas_206` con `dim_producto_206`. Esperado: Escritura 194.00, Mochilas 450.00, Papelería 175.00.
2. **No aditiva, precio de la pluma:** en una sola consulta filtrada a `'Pluma'`, calcula `SUM(precio_unitario)`, `AVG(precio_unitario)` y el precio promedio recalculado `SUM(importe) / SUM(cantidad)`. Redondea a 2 decimales los dos últimos.
3. **Ticket promedio:** calcula `AVG(importe)` y el ticket recalculado `SUM(importe) / COUNT(DISTINCT pedido_id)`, ambos redondeados a 2 decimales.

### Paso 5. Medida semiaditiva

1. Crea `existencias_cierre_206` con clave primaria compuesta `(fecha, sucursal)` e inserta las cuatro filas.
2. Calcula las existencias totales por fecha.
3. Calcula la suma de todas las filas sin agrupar.
4. Escribe una consulta que responda «¿cuántas plumas hay al cierre más reciente?».

## Preguntas de comprensión

1. `precio_unitario` parece una característica del producto. ¿Por qué no va en `dim_producto_206`? Apóyate en los datos.
2. En el paso 4.2, ¿qué significa el resultado de `SUM(precio_unitario)`? ¿Por qué `AVG(precio_unitario)` y el precio recalculado no coinciden, y cuál representa mejor lo que se cobró en promedio por cada pluma?
3. ¿Por qué `AVG(importe)` no es el ticket promedio? Relaciónalo con la granularidad del 205.
4. En el paso 5, ¿qué número obtuviste al sumar todo y por qué no representa plumas reales? ¿Qué tipo de medida son las existencias?
5. ¿Qué te garantiza la comprobación del paso 3.2 y qué problema detectaría si fallara?

**Lo que repasas:**
- Granularidad, clave primaria compuesta y `GROUP BY … HAVING` (205).
- `INNER JOIN` (ejercicio 53).
- `COUNT(DISTINCT …)` frente a `COUNT(*)` al cambiar de grano (ejercicio 60).
- Conciliación de conteos e importes entre etapas (Unidad 8).
