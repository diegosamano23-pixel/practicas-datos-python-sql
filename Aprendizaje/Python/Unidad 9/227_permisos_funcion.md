# Ejercicio 227. Permisos por función

## La idea (una sola)

Hasta ahora siempre te conectaste como `postgres`, el usuario que **todo** lo puede: leer, cambiar y borrar cualquier tabla. En un equipo real no funciona así. Cada persona o proceso recibe **solo los permisos que necesita para su función**. A esa regla se le llama **mínimo privilegio**.

En un proyecto de datos hay tres funciones típicas:

| Función | Qué necesita | Qué **no** debe poder hacer |
| --- | --- | --- |
| **Lectura** (quien consulta el reporte) | Leer el mart | Leer datos crudos, cambiar o borrar |
| **Transformación** (el proceso, como dbt) | Leer la fuente y escribir el mart | Borrar tablas o dar permisos |
| **Administración** (`postgres`) | Crear, borrar y dar permisos | — |

**Por qué se usa en equipos reales:** si alguien se equivoca, o si roban una contraseña, el daño se limita a lo que ese rol podía hacer. Un analista con solo lectura no puede borrar una tabla por accidente.

## Sintaxis nueva

```sql
CREATE ROLE nombre_rol NOLOGIN;                     -- crea un rol (sin contraseña, no inicia sesión)
GRANT USAGE ON SCHEMA esquema TO nombre_rol;        -- permiso para "entrar" al esquema
GRANT SELECT ON esquema.tabla TO nombre_rol;        -- permiso para leer esa tabla
GRANT SELECT, INSERT, DELETE ON esquema.tabla TO nombre_rol;  -- varios permisos a la vez
SET ROLE nombre_rol;                                -- desde aquí, actúas como ese rol
RESET ROLE;                                         -- vuelves a ser postgres
DROP ROLE nombre_rol;                               -- borra el rol
```

- Para leer una tabla se necesitan **dos** permisos: `USAGE` en su esquema y `SELECT` en la tabla.
- `SET ROLE` permite **probar** los permisos sin crear usuarios con contraseña: tú, como `postgres`, «te pones el gorro» de otro rol.
- Los roles existen en **todo el servidor**, no solo en una base. Por eso al final se borran.

## Ejemplo ejecutable

Una biblioteca, en la base `practica_datos`. **Ejecuta cada bloque por separado**: selecciónalo y presiona F5. Si ejecutas todo de una vez, el primer error cancela lo demás.

```sql
-- Bloque 1: preparar (como postgres)
CREATE SCHEMA biblio_demo;
CREATE TABLE biblio_demo.prestamos (prestamo_id INTEGER PRIMARY KEY, dias INTEGER NOT NULL);
INSERT INTO biblio_demo.prestamos VALUES (1, 7), (2, 14);

CREATE ROLE lector_biblio_demo NOLOGIN;
GRANT USAGE ON SCHEMA biblio_demo TO lector_biblio_demo;
GRANT SELECT ON biblio_demo.prestamos TO lector_biblio_demo;
```

```sql
-- Bloque 2: probar como lector
SET ROLE lector_biblio_demo;
SELECT COUNT(*) FROM biblio_demo.prestamos;
```

Devuelve `2`: el lector sí puede leer.

```sql
-- Bloque 3: el lector intenta escribir
INSERT INTO biblio_demo.prestamos VALUES (3, 7);
```

Error de **permiso denegado** a la tabla `prestamos`: el lector no tiene `INSERT`.

```sql
-- Bloque 4: volver a postgres y limpiar
RESET ROLE;
DROP SCHEMA biblio_demo CASCADE;
DROP ROLE lector_biblio_demo;
```

Para comprobar quién eres en cualquier momento: `SELECT current_user;`.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Consultas de pgAdmin | `Unidad 9/` | `227_consultas_pgadmin.sql` |
| Matriz de permisos y resultados | `Unidad 9/` | `227_permisos.md` |

Trabaja en la base **`practica_datos`**, que es tu base de laboratorio. Ejecuta **cada paso por bloques**, como en el ejemplo. En este ejercicio no se usa dbt.

**Paso 1. Prepara el laboratorio (como `postgres`).**

1. Crea el esquema `lab_227` con dos tablas:
   - `lab_227.ventas_raw (venta_id INTEGER PRIMARY KEY, producto_id TEXT, importe NUMERIC(10, 2))`, con `(1, 'P01', 20.00)`, `(2, 'P02', 15.00)` y `(3, 'P01', 10.00)`.
   - `lab_227.mart_ventas (producto_id TEXT, importe_total NUMERIC(10, 2))`, vacía.
2. Crea dos roles `NOLOGIN`: `transformador_227` y `lector_227`.
3. Da los permisos según la tabla de la idea:
   - `transformador_227`: `USAGE` en `lab_227`; `SELECT` en `ventas_raw`; `SELECT`, `INSERT` y `DELETE` en `mart_ventas`.
   - `lector_227`: `USAGE` en `lab_227`; `SELECT` **solo** en `mart_ventas`.

**Paso 2. Prueba la transformación.** Con `SET ROLE transformador_227`:

1. Llena el mart: `INSERT INTO lab_227.mart_ventas SELECT producto_id, SUM(importe) FROM lab_227.ventas_raw GROUP BY producto_id;`. Esperado: 2 filas (P01 30.00 y P02 15.00).
2. En un bloque aparte, intenta `DROP TABLE lab_227.mart_ventas;`. Esperado: error, porque solo el **dueño** de la tabla puede borrarla.
3. `RESET ROLE;`

**Paso 3. Prueba la lectura y documenta.** Con `SET ROLE lector_227`:

1. `SELECT * FROM lab_227.mart_ventas;` debe devolver las 2 filas.
2. En bloques aparte, intenta leer `lab_227.ventas_raw` y hacer un `INSERT` en `mart_ventas`. Los dos deben dar **permiso denegado**.
3. `RESET ROLE;`

En `227_permisos.md`, haz una matriz con filas = acciones (leer raw, leer mart, escribir mart, borrar tabla) y columnas = roles (`lector_227`, `transformador_227`, `postgres`), marcando **permitido** o **denegado**. Copia también el texto de cada error que obtuviste.

**Limpieza final (como `postgres`):** `DROP SCHEMA lab_227 CASCADE;`, y después `DROP ROLE` de los dos roles.

## Preguntas de comprensión

1. ¿Por qué `lector_227` no debe poder leer `ventas_raw` si solo consulta el reporte?
2. ¿Qué diferencia hay entre `GRANT USAGE ON SCHEMA` y `GRANT SELECT ON tabla`? ¿Por qué hacen falta los dos?
3. `transformador_227` podía escribir y borrar filas en `mart_ventas`, pero no borrar la tabla. ¿Por qué?

**Lo que repasas:** esquemas y nombres completos (217), capas fuente y mart (215), `INSERT … SELECT` (208) y `GROUP BY` con `SUM`.
