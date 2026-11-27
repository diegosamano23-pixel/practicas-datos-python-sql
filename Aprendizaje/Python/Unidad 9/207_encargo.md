# Ejercicio 207. Esquema estrella

## La idea (una sola)

En el 206 separaste la tabla plana en **hechos** y **dimensiones**. Si los dibujas, la tabla de hechos queda al centro y cada dimensión a su alrededor, conectada por una columna. Esa forma se llama **esquema estrella**.

```text
    dim_libro                 dim_sede
   (titulo, genero)          (sede, ciudad)
          \                     /
         titulo              sede
            \                 /
             prestamos (hechos)
   (prestamo_id, fecha, sede, titulo, dias)
```

- **Ejemplo aplicado:** para saber los días prestados por ciudad, la consulta parte de los hechos y «viaja» a la dimensión sede para obtener la ciudad.
- **Por qué se usa en equipos reales:** es la forma estándar de los modelos analíticos y la que esperan herramientas como Power BI. Todas las consultas siguen el mismo camino: hechos → dimensión.

Lo nuevo de este ejercicio es **asegurar las conexiones**. Cada fila de hechos debe apuntar a algo que exista en la dimensión. Para eso se usa `REFERENCES`, que ya viste en el ejercicio 46: se llama **clave foránea**.

## Sintaxis (repaso)

```sql
columna TEXT NOT NULL REFERENCES dimension(columna_clave)
```

La columna referenciada debe ser la `PRIMARY KEY` de la dimensión. Por eso las dimensiones se crean (y se llenan) **antes** que los hechos.

## Ejemplo ejecutable

Préstamos de una biblioteca. Ejecútalo en una pestaña nueva de Query Tool.

```sql
CREATE TEMP TABLE dim_libro_demo (
    titulo TEXT PRIMARY KEY,
    genero TEXT NOT NULL
);

CREATE TEMP TABLE dim_sede_demo (
    sede TEXT PRIMARY KEY,
    ciudad TEXT NOT NULL
);

CREATE TEMP TABLE prestamos_demo (
    prestamo_id INTEGER PRIMARY KEY,
    fecha DATE NOT NULL,
    sede TEXT NOT NULL REFERENCES dim_sede_demo(sede),
    titulo TEXT NOT NULL REFERENCES dim_libro_demo(titulo),
    dias INTEGER NOT NULL
);

INSERT INTO dim_libro_demo (titulo, genero)
VALUES ('Pedro Páramo', 'Novela'), ('Cosmos', 'Ciencia');

INSERT INTO dim_sede_demo (sede, ciudad)
VALUES ('Central', 'Puebla'), ('Sur', 'Atlixco');

INSERT INTO prestamos_demo (prestamo_id, fecha, sede, titulo, dias)
VALUES
    (1, '2026-11-10', 'Central', 'Pedro Páramo', 7),
    (2, '2026-11-10', 'Sur', 'Cosmos', 14),
    (3, '2026-11-11', 'Central', 'Cosmos', 7);

-- Un libro que no existe en la dimensión: se rechaza
INSERT INTO prestamos_demo (prestamo_id, fecha, sede, titulo, dias)
VALUES (4, '2026-11-11', 'Central', 'Aura', 7);
```

El último `INSERT` da este error:

```text
ERROR: inserción o actualización en la tabla «prestamos_demo» viola la llave foránea «prestamos_demo_titulo_fkey»
DETALLE: La llave (titulo)=(Aura) no está presente en la tabla «dim_libro_demo».
```

Después, en una instrucción aparte, la consulta de la estrella: desde los hechos hacia cada dimensión.

```sql
SELECT s.ciudad, l.genero, SUM(p.dias) AS dias_prestados
FROM prestamos_demo AS p
INNER JOIN dim_sede_demo AS s ON p.sede = s.sede
INNER JOIN dim_libro_demo AS l ON p.titulo = l.titulo
GROUP BY s.ciudad, l.genero
ORDER BY s.ciudad, l.genero;
```

Resultado: Atlixco · Ciencia · 14; Puebla · Ciencia · 7; Puebla · Novela · 7.

## Tu práctica (3 pasos)

Guarda el script como `207_esquema_estrella.sql` en la carpeta `Unidad 9`.

**Paso 1. Dibuja.** Al inicio del script, en comentarios, dibuja la estrella de una papelería: `hechos_ventas_207` al centro, `dim_producto_207` y `dim_sucursal_207` alrededor. Indica qué columna conecta cada dimensión con los hechos.

**Paso 2. Crea y llena las tablas.**

- `dim_producto_207 (producto, categoria)`, con `producto` como clave primaria: Cuaderno–Papelería, Pluma–Escritura y Mochila–Mochilas.
- `dim_sucursal_207 (sucursal, ciudad)`, con `sucursal` como clave primaria: Centro–Puebla y Norte–Cholula.
- `hechos_ventas_207 (pedido_id, linea, fecha, sucursal, producto, cantidad, importe)`, con clave primaria `(pedido_id, linea)`, `importe` como `NUMERIC(10, 2)` y `REFERENCES` hacia las dos dimensiones.

| pedido_id | linea | fecha | sucursal | producto | cantidad | importe |
| ---: | ---: | --- | --- | --- | ---: | ---: |
| 301 | 1 | 2026-11-10 | Centro | Cuaderno | 2 | 70.00 |
| 301 | 2 | 2026-11-10 | Centro | Pluma | 5 | 60.00 |
| 302 | 1 | 2026-11-10 | Norte | Mochila | 1 | 450.00 |
| 303 | 1 | 2026-11-11 | Norte | Pluma | 3 | 36.00 |

Después, en una instrucción aparte, intenta insertar `(304, 1, '2026-11-11', 'Centro', 'Regla', 1, 18.00)` y anota el error.

**Paso 3. Consulta la estrella.** Calcula el importe por ciudad y categoría con dos `INNER JOIN`. Para comprobar:

| ciudad | categoria | importe |
| --- | --- | ---: |
| Cholula | Escritura | 36.00 |
| Cholula | Mochilas | 450.00 |
| Puebla | Escritura | 60.00 |
| Puebla | Papelería | 70.00 |

La suma de esas filas debe dar lo mismo que `SUM(importe)` de `hechos_ventas_207`: **616.00**.

## Preguntas de comprensión

1. ¿Por qué se llama «estrella» y qué tabla va al centro?
2. ¿Qué impidió `REFERENCES` con la Regla? Si se hubiera aceptado, ¿qué le pasaría a esa venta en la consulta del paso 3 con `INNER JOIN`, y cuadraría el total de 616?
3. ¿Por qué hay que crear y llenar las dimensiones antes que los hechos?

**Lo que repasas:** `REFERENCES` (46), `INNER JOIN` (53), clave compuesta (205) y hechos y dimensiones (206).
