# Ejercicio 222. Documentación y linaje

## La idea (una sola)

Tu proyecto ya tiene fuente, staging, intermediate, hechos, dimensión y pruebas. Si otra persona lo abre, ¿cómo sabe qué significa cada tabla y de dónde salen sus datos?

dbt puede generar una **página web de documentación** a partir de tu proyecto. Muestra dos cosas:

- **Catálogo:** cada modelo y cada columna con su **descripción** y su tipo de dato.
- **Grafo de linaje:** un dibujo del recorrido de los datos, de la fuente a cada modelo. dbt lo arma con los `source()` y `ref()` que ya escribiste (217).

Las descripciones las escribes tú, en los mismos archivos YAML donde están las pruebas.

**Por qué se usa en equipos reales:** cuando alguien pregunta «¿de dónde sale este importe?», el linaje responde con un dibujo, sin leer cada archivo SQL. Y si cambias un modelo, el grafo muestra qué otros modelos se verían afectados.

## Sintaxis nueva

**1. `description:`** va al mismo nivel que `name:`, en modelos, columnas, fuentes y tablas. Fragmento con modelos de otro proyecto, una biblioteca:

```yaml
version: 2

models:
  - name: fct_prestamos
    description: "Hechos de préstamos. Una fila por préstamo."
    columns:
      - name: prestamo_id
        description: "Identificador del préstamo; clave del grano."
        data_tests:
          - unique
```

Para una fuente, igual:

```yaml
sources:
  - name: biblioteca
    schema: raw_biblio
    tables:
      - name: prestamos
        description: "Préstamos tal como los exporta el sistema de la biblioteca."
```

- Un modelo se describe **en un solo YAML**. Como tus modelos del 219 ya están en `pruebas_219.yml`, sus descripciones van ahí, en las mismas entradas. Si repites `- name: dim_producto_219` en otro archivo, dbt marca error.
- Las comillas evitan problemas con signos como `:` dentro del texto.

**2. Generar y abrir la documentación**, desde `ventas_analiticas`:

```powershell
..\.venv_dbt\Scripts\dbt.exe docs generate
```

```powershell
..\.venv_dbt\Scripts\dbt.exe docs serve
```

- `docs generate` consulta tu base y escribe el catálogo en `target/catalog.json`. Al final dice `Catalog written to ...`.
- `docs serve` abre la página en tu navegador (`http://localhost:8080`). La terminal queda ocupada mientras la página esté abierta; para terminar, vuelve a la terminal y presiona **Ctrl + C**. Si el puerto 8080 está ocupado, usa `docs serve --port 8081`.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Descripción de la fuente | `Unidad 9/ventas_analiticas/models/` | `fuentes_ventas.yml` (ya existe) |
| Descripciones del 219 | `Unidad 9/ventas_analiticas/models/` | `pruebas_219.yml` (ya existe) |
| Recorrido que observes | `Unidad 9/` | `222_linaje.md` |

En este ejercicio no hay consultas de pgAdmin.

**Paso 1. Escribe las descripciones.** Agrega `description:` en:

- `fuentes_ventas.yml`: la tabla `ventas_fuente_217`.
- `pruebas_219.yml`: el modelo `dim_producto_219` y sus columnas `producto_id` y `categoria`; el modelo `fct_ventas_219` y sus columnas `fila_id` e `importe`.

Usa lo que ya sabes: en cada modelo, di qué representa una fila (el grano, 205). En `importe`, di cómo se calcula.

`categoria` todavía no aparece en `pruebas_219.yml`, porque no tiene pruebas. Agrégala como columna nueva, solo con `name:` y `description:`.

Para comprobar que el YAML sigue bien, ejecuta las pruebas del 220 y del 221. Esperado: **`PASS=8`**.

```powershell
..\.venv_dbt\Scripts\dbt.exe test --select dim_producto_219 fct_ventas_219
```

**Paso 2. Genera la documentación.** Ejecuta `dbt docs generate`. Esperado: termina con `Catalog written to` y existe `target/catalog.json`.

**Paso 3. Explora y anota.** Ejecuta `dbt docs serve`. En la página:

1. Busca `fct_ventas_219` y confirma que aparecen tus descripciones.
2. Abre el grafo de linaje con el botón redondo de la esquina inferior derecha (*View Lineage Graph*).
3. En `222_linaje.md`, escribe el recorrido en orden, de la fuente hasta `fct_ventas_219` y hasta `dim_producto_219`, con flechas. Por ejemplo: `tabla_a → modelo_b → modelo_c`.

Termina con **Ctrl + C** en la terminal.

## Preguntas de comprensión

1. ¿Qué diferencia hay entre escribir `description:` en el YAML y un comentario `--` dentro del archivo SQL?
2. ¿Cómo sabe dbt el orden de los modelos en el grafo, si tú nunca se lo escribiste?
3. Si mañana cambias `stg_ventas_217`, ¿qué modelos podrían verse afectados según tu linaje? ¿Por qué?

**Lo que repasas:** `source()` y `ref()` (217), capas (215), grano (205), pruebas en YAML (220) y pruebas singulares (221).
