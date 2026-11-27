# Ejercicio 208. Claves naturales y sustitutas

## La idea (una sola)

En el 207 usaste el **nombre** del producto como clave de la dimensión. Eso funciona con datos pequeños, pero tiene un problema: los nombres cambian. Si «Pluma» pasa a llamarse «Pluma azul», habría que cambiarlo en la dimensión **y en todas las filas de hechos** que lo usan.

Por eso las dimensiones suelen tener dos claves:

| Clave | Qué es | Quién la asigna | Ejemplo |
| --- | --- | --- | --- |
| **Natural** (de negocio) | El código con el que el negocio identifica la cosa | El sistema de origen (tienda, biblioteca) | `sku = 'PLU-01'` |
| **Sustituta** (técnica) | Un número sin significado que solo sirve para unir tablas | La propia base de datos | `producto_key = 2` |

- Los **hechos** guardan la clave sustituta. Es un número pequeño que nunca cambia.
- La **dimensión** guarda las dos. Así no se pierde la correspondencia: siempre puedes saber que el producto 2 es el `PLU-01`.

**Por qué se usa en equipos reales:** los datos llegan de sistemas que usan sus propios códigos, y esos códigos pueden cambiar o repetirse entre sistemas. La clave sustituta aísla el modelo de esos cambios.

## Sintaxis

**Clave sustituta automática.** Ya la viste en el ejercicio 44:

```sql
producto_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY
```

Al insertar, no escribes `producto_key`: PostgreSQL asigna 1, 2, 3…

**Nuevo 1 · `UNIQUE`.** Prohíbe valores repetidos en una columna que no es la clave primaria. Se usa para que la clave natural no se repita:

```sql
sku TEXT NOT NULL UNIQUE
```

**Nuevo 2 · `INSERT INTO … SELECT`.** Inserta en una tabla el resultado de una consulta, en lugar de una lista de `VALUES`. Sirve para **traducir** la clave natural a la sustituta al cargar los hechos: un `JOIN` por la clave natural encuentra la clave sustituta.

```sql
INSERT INTO tabla_destino (col_1, col_2)
SELECT a.col_1, b.col_2
FROM tabla_a AS a
INNER JOIN tabla_b AS b ON a.codigo = b.codigo;
```

Las columnas del `SELECT` se asignan en orden a las del `INSERT`.

## Ejemplo ejecutable

Una biblioteca identifica cada libro con un código. Ejecútalo en una pestaña nueva.

```sql
CREATE TEMP TABLE dim_libro_demo (
    libro_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,  -- sustituta
    codigo TEXT NOT NULL UNIQUE,                                 -- natural
    titulo TEXT NOT NULL
);

INSERT INTO dim_libro_demo (codigo, titulo)
VALUES ('LIB-001', 'Pedro Páramo'), ('LIB-002', 'Cosmos');

SELECT * FROM dim_libro_demo;

-- Los préstamos llegan del sistema de la biblioteca con el código natural
CREATE TEMP TABLE prestamos_origen_demo (
    prestamo_id INTEGER PRIMARY KEY,
    codigo TEXT NOT NULL,
    dias INTEGER NOT NULL
);

INSERT INTO prestamos_origen_demo (prestamo_id, codigo, dias)
VALUES (1, 'LIB-001', 7), (2, 'LIB-002', 14), (3, 'LIB-002', 7);

-- Los hechos guardan la clave sustituta
CREATE TEMP TABLE hechos_prestamos_demo (
    prestamo_id INTEGER PRIMARY KEY,
    libro_key INTEGER NOT NULL REFERENCES dim_libro_demo(libro_key),
    dias INTEGER NOT NULL
);

-- Traducción: el JOIN por código encuentra libro_key
INSERT INTO hechos_prestamos_demo (prestamo_id, libro_key, dias)
SELECT o.prestamo_id, d.libro_key, o.dias
FROM prestamos_origen_demo AS o
INNER JOIN dim_libro_demo AS d ON o.codigo = d.codigo;

SELECT * FROM hechos_prestamos_demo;
```

Resultados:

- `dim_libro_demo`: `1 | LIB-001 | Pedro Páramo` y `2 | LIB-002 | Cosmos`. Tú no escribiste el 1 ni el 2.
- `hechos_prestamos_demo`: `1 | 1 | 7`, `2 | 2 | 14` y `3 | 2 | 7`. Ya no aparece el código, solo la clave sustituta.

Prueba también, en una instrucción aparte:

```sql
INSERT INTO dim_libro_demo (codigo, titulo) VALUES ('LIB-002', 'Cosmos, 2.ª edición');
```

PostgreSQL la rechaza: `llave duplicada viola restricción de unicidad «dim_libro_demo_codigo_key»`.

## Tu práctica (3 pasos)

Guarda el script como `208_claves_sustitutas.sql` en la carpeta `Unidad 9`.

**Paso 1. Dimensión con dos claves.** Crea `dim_producto_208` con `producto_key` (sustituta, `IDENTITY`), `sku` (natural, `UNIQUE`), `nombre` y `categoria`. Inserta sin escribir `producto_key`:

| sku | nombre | categoria |
| --- | --- | --- |
| CUA-01 | Cuaderno | Papelería |
| PLU-01 | Pluma | Escritura |
| MOC-01 | Mochila | Mochilas |

Consulta la tabla para ver qué clave recibió cada producto. Después, en una instrucción aparte, intenta insertar `('PLU-01', 'Pluma negra', 'Escritura')` y anota el error.

**Paso 2. Carga los hechos traduciendo la clave.**

1. Crea `ventas_origen_208 (pedido_id, linea, sku, cantidad, importe)` con clave `(pedido_id, linea)` e inserta:

   | pedido_id | linea | sku | cantidad | importe |
   | ---: | ---: | --- | ---: | ---: |
   | 401 | 1 | CUA-01 | 3 | 105.00 |
   | 401 | 2 | PLU-01 | 4 | 48.00 |
   | 402 | 1 | MOC-01 | 1 | 450.00 |
   | 403 | 1 | PLU-01 | 2 | 24.00 |

2. Crea `hechos_ventas_208 (pedido_id, linea, producto_key, cantidad, importe)` con clave `(pedido_id, linea)` y `REFERENCES` a `dim_producto_208(producto_key)`.
3. Llénala con `INSERT INTO … SELECT` y un `JOIN` por `sku`.

**Paso 3. Comprueba la correspondencia.**

1. Compara el conteo y el importe total de `ventas_origen_208` y de `hechos_ventas_208`. Deben coincidir: **4 filas y 627.00**.
2. Desde los hechos, une de regreso con la dimensión y muestra el importe por `sku` y `nombre`. Esperado: CUA-01 Cuaderno 105.00, MOC-01 Mochila 450.00 y PLU-01 Pluma 72.00.

## Preguntas de comprensión

1. En `dim_producto_208`, ¿cuál es la clave natural, cuál la sustituta y quién asigna cada una?
2. ¿Qué evitó `UNIQUE` en el paso 1? Si no existiera y la «Pluma negra» hubiera entrado con el mismo `PLU-01`, ¿qué crees que pasaría con las ventas de plumas al hacer el `JOIN` por `sku` del paso 2?
3. Si la tienda cambia el nombre «Pluma» a «Pluma azul», ¿qué tabla o tablas tendrías que modificar? ¿Por qué?

**Lo que repasas:** `IDENTITY` (44), `REFERENCES` (46, 207), `INNER JOIN` (53), clave compuesta (205) y conciliación de conteos e importes (206).
