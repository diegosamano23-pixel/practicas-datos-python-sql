# Ejercicio 228. Proyecto 6: diseño

## La idea (una sola)

El Proyecto 6 es un **almacén pequeño**: tablas de hechos y dimensiones construidas con dbt sobre los datos que ya limpia tu pipeline del Proyecto 5. Se hace en cuatro ejercicios:

| N.º | Parte | Qué produce |
| --- | --- | --- |
| **228** | **Diseño** | **El documento que dice qué se va a construir y por qué** |
| 229 | Construcción | Modelos dbt con carga inicial e incremental |
| 230 | Calidad y entrega | Pruebas, conciliación y documentación |
| 231 | Defensa | Corregir un fanout o una métrica ambigua en un caso nuevo |

Hoy **no se escribe código**. La idea nueva es el **documento de diseño**: antes de construir, se escribe qué preguntas va a contestar el almacén, qué representa cada fila y de dónde sale cada columna. Une lo que viste por separado en los ejercicios 205 (grano), 207 (estrella), 211 (fichas de métrica), 213 (historia) y 222 (linaje).

**Por qué se usa en equipos reales:** se acuerda el diseño con quien pide el reporte **antes** de construir. Corregir una métrica en un documento cuesta minutos. Corregirla cuando ya hay modelos, pruebas y un tablero publicado cuesta días, y además se pierde confianza.

**Trazabilidad:** poder decir, para cada columna del almacén, de qué campo de la fuente sale y qué regla se le aplicó. Es el linaje del 222, pero columna por columna.

## Ejemplo (otros datos)

Este es un diseño breve para préstamos de una biblioteca con dos sedes.

```text
Pregunta: ¿cuántos días de préstamo acumula cada sede por mes?

Ficha: días prestados
  Fórmula: SUM(dias)
  Incluye: préstamos devueltos y vigentes.  No incluye: reservas sin entregar.
  Grano: una fila por libro prestado.  Denominador: no aplica (es un total).

Grano de fct_prestamos: una fila por libro dentro de un préstamo de una sede.
Clave: (sede, prestamo_id, libro_id).

Estrella:
        dim_libro                dim_sede
     (libro_id, titulo)      (sede, ciudad)
              \                  /
            libro_id           sede
                \              /
               fct_prestamos (sede, prestamo_id, libro_id, fecha, dias)
                       |
                     fecha
                       |
                   dim_fecha

Historia: dim_sede usa SCD tipo 1. Si una sede cambia de ciudad, los
reportes pasados no necesitan la ciudad anterior.

Trazabilidad:
  fct_prestamos.dias  <-  prestamos.csv: dias (texto a entero)
```

Para **comprobar** el grano, se busca si la clave elegida se repite. Puedes ejecutar este ejemplo en cualquier base, en una sola pestaña de pgAdmin:

```sql
CREATE TEMP TABLE prestamos_diseno_demo (sede TEXT, prestamo_id TEXT, libro_id TEXT, dias INTEGER);
INSERT INTO prestamos_diseno_demo VALUES
    ('Centro', 'L1', 'B01', 7), ('Centro', 'L1', 'B02', 7),
    ('Norte',  'L1', 'B01', 14), ('Norte', 'L2', 'B03', 7);

-- Clave candidata sin la sede
SELECT prestamo_id, libro_id, COUNT(*) AS veces
FROM prestamos_diseno_demo
GROUP BY prestamo_id, libro_id
HAVING COUNT(*) > 1;
```

Devuelve `L1 | B01 | 2`: cada sede numera sus préstamos por separado, así que sin la sede la clave se repite. Si agregas `sede` al `SELECT` y al `GROUP BY`, la consulta devuelve 0 filas y la clave sí identifica cada fila.

## Tus fuentes

1. **Salida del Proyecto 5:** `Unidad 8/199_datos/procesado/fecha=2026-11-11/filas.json`. Tiene 5 filas con `origen`, `pedido_id`, `canal`, `producto_id` y `cantidad`.
2. **Catálogo de productos (nuevo, lo preparó el docente):** `Unidad 9/proyecto_6/datos/catalogo_productos.csv`.

```text
producto_id,nombre,categoria,precio,valido_desde
A1,Cuaderno,Papelería,35.00,2026-11-01
B2,Pluma,Escritura,12.00,2026-11-01
C3,Mochila,Mochilas,250.00,2026-11-01
C4,Calculadora,Electrónica,180.00,2026-11-01
A1,Cuaderno,Papelería,40.00,2026-11-12
```

El precio de A1 cambia el 12 de noviembre. En el 229 llegará un **segundo lote** de pedidos con fecha del 12 de noviembre.

**Lo que pide la dueña de la tienda:**

- a) Unidades vendidas por producto y por canal.
- b) Ingreso bruto (cantidad × precio) por día y por categoría.
- c) Número de pedidos y ticket promedio por canal.

## Tu práctica (3 pasos)

**Archivo de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Documento de diseño | `Unidad 9/proyecto_6/` | `228_diseno.md` |

En este ejercicio no se usa pgAdmin ni dbt.

**Paso 1. Fichas de métrica.** Escribe una ficha por cada pregunta a), b) y c), con el formato del 211: pregunta, fórmula, qué incluye y qué no incluye, grano y denominador.
- Pista para c): mira cuántas filas tiene el pedido P101. ¿Qué se cuenta para obtener «pedidos»? (210 y 211).

**Paso 2. Grano y tablas.**
1. Declara el grano de la tabla de hechos en una frase y su clave.
   - Las 5 filas vienen de **dos fuentes** distintas. ¿Basta `pedido_id` + `producto_id` para identificar una fila, ahora y cuando lleguen más lotes? Decide si la clave necesita `origen` y justifícalo.
2. Lista las columnas de la tabla de hechos. Indica cuáles son claves hacia dimensiones y cuáles son medidas, y si cada medida es aditiva (206).
3. Lista las dimensiones con su clave y sus atributos.
   - Decide qué hacer con `canal = 'sin_canal'`.
   - Decide **de dónde sale la fecha de cada pedido**: las filas no tienen una columna de fecha.

**Paso 3. Estrella, historia y trazabilidad.**
1. Dibuja la estrella en texto, como en el 207 o en el ejemplo.
2. Decide qué dimensión necesita historia (SCD tipo 2) y cuál basta con tipo 1. Justifícalo con el cambio de precio de A1.
3. Haz una tabla de trazabilidad: para cada columna de tus tablas, el archivo y campo de origen y la regla aplicada (por ejemplo, «sin cambio», «texto a número», «precio vigente en la fecha del pedido»).

## Preguntas de comprensión

1. ¿Por qué se declara el grano antes de escribir las fórmulas de las métricas? Responde con el ejemplo del ticket promedio.
2. Si el catálogo se guardara como SCD tipo 1 y el 12 de noviembre se sobrescribiera el precio de A1 a 40.00, ¿qué pasaría con el ingreso del 11 de noviembre al volver a calcularlo?
3. ¿Por qué conviene conservar el pedido P102 con un valor como `sin_canal` en vez de eliminarlo del almacén?

**Lo que repasas:** grano (205), aditividad (206), estrella (207), claves naturales y sustitutas (208), fanout (210), fichas y denominadores (211), SCD 1 y 2 (212 y 213), linaje (222) y la salida del Proyecto 5.
