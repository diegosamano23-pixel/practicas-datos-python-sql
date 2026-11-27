# Ejercicio 216. Primer modelo dbt

## La idea (una sola)

En el ejercicio 215 escribiste varias tablas temporales y ejecutaste cada consulta desde PostgreSQL. **dbt organiza esas transformaciones como archivos SQL llamados modelos, los conecta y los ejecuta en la base de datos.** El modelo sigue siendo SQL; dbt ayuda a construirlo, ordenarlo y después probarlo.

Un archivo de modelo contiene una consulta `SELECT`. dbt la compila y materializa el resultado en el esquema configurado. Por defecto, un modelo sencillo se materializa como una vista. Una vista guarda la consulta en PostgreSQL y muestra los datos actuales al consultarla; más adelante compararás vistas y tablas.

Para conectar dbt a PostgreSQL instalaremos el adaptador `dbt-postgres` en un entorno virtual separado. La documentación actual de dbt distingue su versión v1, basada en Python, de la v2. Para esta práctica usaremos v1 porque el adaptador oficial de PostgreSQL se instala con `dbt-postgres`. No instales el paquete genérico `dbt` para este ejercicio.

## Instalación y configuración

La computadora ya tiene Python 3.11. Desde PowerShell, entra a `Aprendizaje/Python/Unidad 9` y ejecuta estos comandos, uno por uno:

```powershell
py -3.11 -m venv .venv_dbt
.\.venv_dbt\Scripts\python.exe -m pip install dbt-postgres
.\.venv_dbt\Scripts\dbt.exe --version
.\.venv_dbt\Scripts\dbt.exe init ventas_analiticas
```

Qué hace cada línea:

1. `py -3.11 -m venv .venv_dbt` crea un entorno aislado para dbt usando Python 3.11.
2. `python.exe -m pip install dbt-postgres` instala el adaptador de PostgreSQL y sus dependencias en ese entorno. No instala paquetes en los demás entornos de Python.
3. `dbt.exe --version` confirma que dbt y el adaptador quedaron disponibles.
4. `dbt.exe init ventas_analiticas` crea una carpeta de proyecto y solicita la configuración de conexión.

Durante `dbt init`, selecciona PostgreSQL e ingresa la conexión local:

| Campo | Valor |
| --- | --- |
| host | `localhost` |
| port | `5432` |
| user | `postgres` |
| password | La contraseña local de PostgreSQL; escríbela en la terminal, no la compartas en el chat |
| dbname | `northwind` |
| schema | `dbt_diego_dev` |
| threads | `1` |

El perfil de conexión se guarda fuera del proyecto, normalmente en `C:\Users\diego\.dbt\profiles.yml`. Ahí quedan las credenciales. No subas ese archivo a GitHub. El proyecto contiene `dbt_project.yml`, que indica el nombre del proyecto y el perfil que debe usar.

Al terminar la configuración, entra al proyecto y comprueba la conexión:

```powershell
Set-Location .\ventas_analiticas
..\.venv_dbt\Scripts\dbt.exe debug
```

`dbt debug` comprueba la configuración y que dbt pueda conectarse a PostgreSQL. Si falla, revisa primero que PostgreSQL esté encendido y que la base, el usuario, el puerto y la contraseña coincidan con los que usas en pgAdmin.

## Sintaxis nueva

Un archivo guardado en `models/` se convierte en un modelo dbt. El archivo contiene un `SELECT`, no un `CREATE TABLE`:

```sql
SELECT fecha, categoria, SUM(importe) AS importe_diario
FROM ventas
GROUP BY fecha, categoria
```

Para ejecutar un solo modelo desde la terminal:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select ventas_diarias
```

- `dbt run` compila y ejecuta los modelos seleccionados en PostgreSQL.
- `--select ventas_diarias` limita la ejecución al modelo con ese nombre.
- La configuración de materialización indica si el resultado se guarda como vista o tabla. En esta primera práctica se usará la vista predeterminada.

## Ejemplo de modelo

Crea `models/ventas_diarias.sql` dentro del proyecto `ventas_analiticas`:

```sql
WITH ventas AS (
    SELECT
        DATE '2026-09-01' AS fecha,
        'papeleria'::TEXT AS categoria,
        2::INTEGER AS cantidad,
        10.00::NUMERIC(10, 2) AS precio_unitario

    UNION ALL

    SELECT DATE '2026-09-01', 'papeleria', 3, 5.00

    UNION ALL

    SELECT DATE '2026-09-02', 'papeleria', 1, 10.00

    UNION ALL

    SELECT DATE '2026-09-02', 'oficina', 2, 20.00
)
SELECT
    fecha,
    categoria,
    SUM(cantidad * precio_unitario) AS importe_diario
FROM ventas
GROUP BY fecha, categoria
```

La consulta empieza con datos de ejemplo definidos en `WITH ventas AS (...)`. `UNION ALL` agrega las filas de ejemplo. La consulta final calcula el importe por fila y lo suma para cada combinación de fecha y categoría.

## Tu práctica (4 pasos)

Guarda el proyecto en la carpeta `Unidad 9` y trabaja con el entorno `.venv_dbt` creado ahí.

**Paso 1. Instalar y comprobar.** Sigue los comandos de instalación de arriba. Confirma que `dbt --version` muestre el adaptador `postgres` y que `dbt debug` termine con una conexión correcta.

**Paso 2. Crear el modelo.** Dentro de `ventas_analiticas/models`, crea `ventas_diarias.sql` con la consulta del ejemplo. El archivo debe contener solo la consulta del modelo; no agregues `CREATE VIEW` ni punto y coma obligatorio al final.

**Paso 3. Ejecutar el modelo.** Desde la carpeta del proyecto, ejecuta:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select ventas_diarias
```

Comprueba el resultado en pgAdmin. Busca `ventas_diarias` dentro del esquema `dbt_diego_dev` y consulta sus filas.

**Paso 4. Comprobar los resultados.** Debes obtener tres filas:

| fecha | categoria | importe_diario |
| --- | --- | ---: |
| 2026-09-01 | papeleria | 35.00 |
| 2026-09-02 | oficina | 40.00 |
| 2026-09-02 | papeleria | 10.00 |

La suma de `importe_diario` debe ser **85.00**. Ejecuta `dbt run --select ventas_diarias` una segunda vez: debe completar de nuevo sin duplicar filas en el resultado.

## Preguntas de comprensión

1. ¿Qué trabajo hace dbt y qué trabajo sigue haciendo PostgreSQL?
2. ¿Por qué el archivo del modelo contiene un `SELECT` en vez de `CREATE VIEW`?
3. Si `dbt run` termina correctamente, ¿dónde consultas el resultado?
4. ¿Qué archivo contiene las credenciales y por qué debe quedarse fuera de GitHub?

**Lo que repasas:** capas analíticas (215), `SELECT`, CTE y `GROUP BY`, entornos virtuales de Python y conexión a PostgreSQL.

## Fuentes oficiales consultadas

- [Instalar dbt](https://docs.getdbt.com/docs/local/install-dbt)
- [Conectar PostgreSQL con dbt v1](https://docs.getdbt.com/docs/local/connect-data-platform/postgres-setup)
- [Comando `dbt init`](https://docs.getdbt.com/reference/commands/init)
- [Materializaciones de modelos](https://docs.getdbt.com/docs/build/materializations)
