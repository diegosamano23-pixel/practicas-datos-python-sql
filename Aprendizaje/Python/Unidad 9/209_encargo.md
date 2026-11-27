# Ejercicio 209 · Parte A. Dimensión de fecha

El ejercicio 209 del plan tiene dos ideas: la **dimensión de fecha** y los **roles de una fecha** (compra y entrega). Para ir a tu ritmo se divide en dos partes, que siguen contando como **un solo ejercicio**. Esta es la parte A. La parte B, sobre roles, viene después.

## La idea (una sola)

En las estrellas anteriores, la fecha era solo una columna de los hechos. En un modelo analítico, la fecha también es una **dimensión**: una tabla con **una fila por día del calendario** y atributos ya calculados (mes, día de la semana, si es fin de semana…).

- **Ejemplo aplicado:** para comparar ventas entre semana y en fin de semana, basta con agrupar por `es_fin_de_semana`, sin calcular nada en cada consulta.
- **La ventaja principal:** el calendario incluye **todos** los días, también los que no tuvieron ventas. Así un reporte puede mostrar «martes: 0» en vez de que el martes desaparezca.
- **Por qué se usa en equipos reales:** todos los reportes usan la misma definición de semana, mes o fin de semana, y es la dimensión que Power BI pide como tabla de calendario.

## Sintaxis nueva

**1. `generate_series`: generar los días.** Devuelve una fila por cada valor entre un inicio y un fin, avanzando de a un paso:

```sql
SELECT dia::date AS fecha
FROM generate_series(DATE '2026-11-13', DATE '2026-11-16', INTERVAL '1 day') AS g(dia);
```

- `DATE '2026-11-13'` es una fecha escrita directamente en la consulta.
- `INTERVAL '1 day'` es el paso: un día.
- `AS g(dia)` da un nombre a la tabla generada (`g`) y a su columna (`dia`).
- `dia::date` convierte el resultado a `DATE`, porque `generate_series` devuelve fecha con hora.

**2. `EXTRACT(ISODOW FROM fecha)`: día de la semana.** Ya conoces `EXTRACT(MONTH FROM …)`. `ISODOW` devuelve el día de la semana con lunes = 1 y domingo = 7.

## Ejemplo ejecutable

Visitas a un gimnasio. Ejecútalo en una pestaña nueva.

```sql
CREATE TEMP TABLE dim_fecha_demo (
    fecha DATE PRIMARY KEY,
    mes INTEGER NOT NULL,
    dia_semana INTEGER NOT NULL,
    es_fin_de_semana BOOLEAN NOT NULL
);

-- Un día por fila, del viernes 13 al lunes 16
INSERT INTO dim_fecha_demo (fecha, mes, dia_semana, es_fin_de_semana)
SELECT dia::date,
       EXTRACT(MONTH FROM dia),
       EXTRACT(ISODOW FROM dia),
       EXTRACT(ISODOW FROM dia) IN (6, 7)
FROM generate_series(DATE '2026-11-13', DATE '2026-11-16', INTERVAL '1 day') AS g(dia);

SELECT * FROM dim_fecha_demo;

CREATE TEMP TABLE visitas_demo (
    visita_id INTEGER PRIMARY KEY,
    fecha DATE NOT NULL REFERENCES dim_fecha_demo(fecha),
    minutos INTEGER NOT NULL
);

INSERT INTO visitas_demo (visita_id, fecha, minutos)
VALUES (1, '2026-11-13', 60), (2, '2026-11-13', 45), (3, '2026-11-16', 30);

-- Desde el calendario hacia los hechos: aparecen también los días sin visitas
SELECT f.fecha, f.dia_semana, COALESCE(SUM(v.minutos), 0) AS minutos
FROM dim_fecha_demo AS f
LEFT JOIN visitas_demo AS v ON f.fecha = v.fecha
GROUP BY f.fecha, f.dia_semana
ORDER BY f.fecha;
```

Resultados:

- El calendario tiene 4 filas. El viernes 13 tiene `dia_semana` 5; el sábado y el domingo, 6 y 7 con `es_fin_de_semana = true`; el lunes 16, 1.
- Minutos por día: 13 → 105, 14 → 0, 15 → 0 y 16 → 30. El sábado y el domingo aparecen con 0 gracias al `LEFT JOIN` (ejercicio 54) y a `COALESCE` (ejercicio 62).

`EXTRACT(ISODOW FROM dia) IN (6, 7)` devuelve `true` o `false`, que es justo lo que guarda una columna `BOOLEAN`.

## Tu práctica (3 pasos)

Guarda el script como `209a_dimension_fecha.sql` en la carpeta `Unidad 9`.

**Paso 1. Calendario.** Crea `dim_fecha_209` con `fecha` (clave primaria), `anio`, `mes`, `dia`, `dia_semana` y `es_fin_de_semana`. Llénala con `INSERT INTO … SELECT` y `generate_series` del **2 al 8 de noviembre de 2026**. Consulta la tabla: deben salir 7 filas, con el lunes 2 como `dia_semana = 1`.

**Paso 2. Hechos con fecha.** Crea `ventas_209 (pedido_id, fecha_compra, importe)`: `pedido_id` como clave primaria, `fecha_compra` con `REFERENCES` a `dim_fecha_209(fecha)` e `importe` como `NUMERIC(10, 2)`. Inserta:

| pedido_id | fecha_compra | importe |
| ---: | --- | ---: |
| 501 | 2026-11-02 | 120.00 |
| 502 | 2026-11-02 | 80.00 |
| 503 | 2026-11-04 | 150.00 |
| 504 | 2026-11-07 | 180.00 |
| 505 | 2026-11-07 | 70.00 |

Después, en una instrucción aparte, intenta insertar `(506, '2026-11-10', 90.00)` y anota el error.

**Paso 3. Consulta desde el calendario.**

1. Importe por día para los 7 días, partiendo de `dim_fecha_209` con `LEFT JOIN` y `COALESCE`. Esperado: 2 → 200.00; 3 → 0; 4 → 150.00; 5 → 0; 6 → 0; 7 → 250.00; 8 → 0.
2. Importe y número de ventas entre semana frente a fin de semana, agrupando por `es_fin_de_semana`. Esperado: `false` → 350.00 en 3 ventas; `true` → 250.00 en 2 ventas. Ambos suman **600.00**, el total de `ventas_209`.

## Preguntas de comprensión

1. ¿Cuál es la granularidad de `dim_fecha_209` y por qué tiene filas para días sin ventas?
2. En el paso 3, ¿por qué la consulta parte de `dim_fecha_209` con `LEFT JOIN` y no de `ventas_209`? ¿Qué le pasaría al martes 3 con un `INNER JOIN`?
3. ¿Por qué se rechazó la venta del 10 de noviembre y qué tendrías que hacer para poder cargarla?

**Lo que repasas:** `INSERT INTO … SELECT` (208), `REFERENCES` (207), `EXTRACT` y fechas (Unidad 6 y ejercicio 64), `LEFT JOIN` (54), `COALESCE` (62) y granularidad (205).

---

# Ejercicio 209 · Parte B. Roles de una fecha

La parte A quedó corregida y verificada. Esta parte cierra el ejercicio 209.

## La idea (una sola)

Un pedido puede tener **varias fechas** con significados distintos: cuándo se compró y cuándo se entregó. Cada significado se llama **rol** de la fecha.

- **No se crea un segundo calendario.** Las dos columnas apuntan con `REFERENCES` a la **misma** `dim_fecha`.
- En la consulta, el calendario se une **una vez por rol**, cada vez con un **alias distinto**. Cada alias responde por una fecha.
- **Por qué se usa en equipos reales:** un solo calendario evita definiciones que no coincidan (por ejemplo, dos tablas que no marcan igual el fin de semana). En Power BI ocurre lo mismo: una tabla de fechas conectada por varias relaciones.

## Sintaxis

No hay instrucciones nuevas: unes la misma tabla dos veces con alias distintos (los alias los usas desde el ejercicio 53).

```sql
FROM hechos AS h
INNER JOIN dim_fecha AS f1 ON h.fecha_uno = f1.fecha
INNER JOIN dim_fecha AS f2 ON h.fecha_dos = f2.fecha
```

## Ejemplo ejecutable

Préstamos de una biblioteca, con fecha de préstamo y de devolución. Ejecútalo en una pestaña nueva.

```sql
CREATE TEMP TABLE dim_fecha_rol_demo (
    fecha DATE PRIMARY KEY,
    es_fin_de_semana BOOLEAN NOT NULL
);

INSERT INTO dim_fecha_rol_demo (fecha, es_fin_de_semana)
SELECT dia::date, EXTRACT(ISODOW FROM dia) IN (6, 7)
FROM generate_series(DATE '2026-11-13', DATE '2026-11-16', INTERVAL '1 day') AS g(dia);

-- Dos columnas de fecha, las dos apuntan al mismo calendario
CREATE TEMP TABLE prestamos_rol_demo (
    prestamo_id INTEGER PRIMARY KEY,
    fecha_prestamo DATE NOT NULL REFERENCES dim_fecha_rol_demo(fecha),
    fecha_devolucion DATE NOT NULL REFERENCES dim_fecha_rol_demo(fecha)
);

INSERT INTO prestamos_rol_demo (prestamo_id, fecha_prestamo, fecha_devolucion)
VALUES (1, '2026-11-13', '2026-11-14'),
       (2, '2026-11-13', '2026-11-16'),
       (3, '2026-11-14', '2026-11-15');

-- El calendario entra dos veces: fp (préstamo) y fd (devolución)
SELECT p.prestamo_id,
       fp.es_fin_de_semana AS prestado_en_fin,
       fd.es_fin_de_semana AS devuelto_en_fin
FROM prestamos_rol_demo AS p
INNER JOIN dim_fecha_rol_demo AS fp ON p.fecha_prestamo = fp.fecha
INNER JOIN dim_fecha_rol_demo AS fd ON p.fecha_devolucion = fd.fecha
ORDER BY p.prestamo_id;
```

Resultado: `1 | false | true`, `2 | false | false` y `3 | true | true`. El préstamo 1 se hizo el viernes 13 y se devolvió el sábado 14: misma fila de hechos, dos respuestas distintas según el rol.

## Tu práctica (3 pasos)

Guarda el script como `209b_roles_fecha.sql` en la carpeta `Unidad 9` y ejecútalo en una **pestaña nueva**. Las tablas `TEMP` solo existen en la pestaña donde se crearon.

**Paso 1. Calendario.** Copia al inicio el paso 1 de tu 209A (`dim_fecha_209`, del 2 al 8 de noviembre).

**Paso 2. Hechos con dos fechas.** Crea `pedidos_209b` con `pedido_id` (clave primaria), `fecha_compra` y `fecha_entrega` (las dos con `REFERENCES` a `dim_fecha_209(fecha)`) e `importe` como `NUMERIC(10, 2)`. Inserta:

| pedido_id | fecha_compra | fecha_entrega | importe |
| ---: | --- | --- | ---: |
| 601 | 2026-11-02 | 2026-11-04 | 120.00 |
| 602 | 2026-11-03 | 2026-11-07 | 200.00 |
| 603 | 2026-11-05 | 2026-11-08 | 90.00 |
| 604 | 2026-11-07 | 2026-11-07 | 60.00 |

**Paso 3. Consulta por rol.**

1. Une el calendario dos veces y muestra `pedido_id`, el `dia_semana` de la compra y el de la entrega. Esperado: 601 → 1 y 3; 602 → 2 y 6; 603 → 4 y 7; 604 → 6 y 6.
2. Importe y número de pedidos agrupando por `es_fin_de_semana` de la **compra**. Esperado: `false` → 410.00 en 3; `true` → 60.00 en 1.
3. Lo mismo, pero por `es_fin_de_semana` de la **entrega**. Esperado: `false` → 120.00 en 1; `true` → 350.00 en 3.

Los dos agrupamientos suman **470.00**, el total de `pedidos_209b`.

## Preguntas de comprensión

1. ¿Por qué no hace falta crear un segundo calendario para la fecha de entrega?
2. En el paso 3.1, ¿por qué necesitas dos alias distintos? Prueba usar el mismo alias en los dos `JOIN` y anota el error.
3. Los pedidos son los mismos, pero en fin de semana se **compraron** 60.00 y se **entregaron** 350.00. ¿Por qué cambia la cifra?

**Lo que repasas:** `dim_fecha` y `generate_series` (209A), `REFERENCES` (207), alias e `INNER JOIN` (53), `GROUP BY` con `SUM` y `COUNT`.
