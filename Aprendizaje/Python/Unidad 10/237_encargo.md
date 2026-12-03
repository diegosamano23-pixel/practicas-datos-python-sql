# Ejercicio 237. Power BI Desktop y origen de datos

Primer contacto con Power BI. En este ejercicio todavía no haces gráficas: **conectas** Power BI a tu almacén del Proyecto 6, **compruebas** que llegó completo y **documentas** de dónde vienen los datos y cómo se actualizan. Las gráficas llegan después, cuando el modelo y las medidas estén comprobados.

## La idea (una sola)

Un informe de Power BI en modo **Importar** guarda dos cosas:

1. una **copia** de los datos, tomada en el momento en que los cargaste;
2. la **receta** para volver a traerlos: el origen (servidor, base y tabla) y los pasos que se aplicaron.

**Actualizar** es volver a ejecutar esa receta. Si los datos del origen cambian y no actualizas, el informe sigue mostrando la copia vieja.

| Concepto | Qué es | Equivalente que ya conoces |
| --- | --- | --- |
| Origen | De dónde se leen los datos: servidor, base y tabla | `profiles.yml` y `source` de dbt |
| Pasos aplicados | La lista de transformaciones, en orden, que Power BI ejecuta al cargar | Los modelos de dbt en orden de linaje |
| Actualizar | Volver a leer el origen y aplicar los pasos | Volver a correr `dbt build` |

**Por qué importa en equipos reales:** la pregunta más común sobre un tablero es «¿estos datos son de hoy?». Si el informe documenta su origen y cómo se actualiza, cualquier persona puede responderla y reproducirlo.

**Términos nuevos:**
- **Power BI Desktop:** el programa gratuito de Microsoft para construir informes en tu computadora. El archivo que genera es un `.pbix`.
- **Modo Importar:** Power BI copia los datos dentro del `.pbix`. Es el modo que se usa aquí.
- **Actualizar (refresh):** volver a leer el origen para reemplazar la copia.
- **Pasos aplicados:** la receta de transformaciones de cada tabla, visible en el editor de Power Query.

## Instalación (una sola vez)

Power BI Desktop es **gratuito** y no está instalado en tu computadora. No necesitas pagar Power BI Pro para este ejercicio ni para el tablero local.

**Opción A, recomendada:** abre **Microsoft Store**, busca «Power BI Desktop» e instálalo. Así se actualiza solo.

**Opción B, desde PowerShell:**

```powershell
winget install --id 9NTXR16HNW1T --source msstore
```

Al abrir Power BI por primera vez puede pedirte iniciar sesión. Para trabajar en local **no hace falta**: cierra esa ventana.

El conector de PostgreSQL ya viene incluido en Power BI Desktop. No hay que instalar nada en Python para este ejercicio.

## Ejemplo (otros datos)

Este ejemplo sí lo puedes hacer completo, porque usa un archivo pequeño: [`237_ejemplo_multas.csv`](237_ejemplo_multas.csv), en `Unidad 10/`, con las multas de la biblioteca (5 filas). No se entrega.

1. En Power BI: **Inicio > Obtener datos > Texto o CSV**. Elige `237_ejemplo_multas.csv`.
2. Aparece una vista previa con `sucursal`, `fecha` y `multa`. Haz clic en **Transformar datos**.
3. Se abre el **editor de Power Query**. A la derecha, en **Pasos aplicados**, verás algo como:
   - `Origen`: dónde está el archivo;
   - `Encabezados promovidos`: la primera fila se usó como nombres de columna;
   - `Tipo cambiado`: Power BI decidió que `fecha` es fecha y `multa` es número.

   Haz clic en cada paso y observa cómo cambia la tabla. Es la receta.
4. **Inicio > Cerrar y aplicar**.
5. A la izquierda, abre la **Vista de tabla** (el icono de cuadrícula). Abajo dice cuántas filas tiene la tabla: **5**.
6. **Prueba la actualización:**
   - abre el CSV con el Bloc de notas y agrega al final la línea `sur,2026-12-04,25`, y guarda;
   - en Power BI, la tabla sigue con 5 filas, porque es la copia vieja;
   - **Inicio > Actualizar**: ahora tiene **6**.
7. Cierra sin guardar. Si quieres, borra la línea que agregaste al CSV.

## Tu práctica (3 pasos)

Ahora el origen es tu almacén del Proyecto 6 en PostgreSQL.

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Informe de Power BI | `Unidad 10/` | `237_ventas_p6.pbix` |
| Conteo de filas en pgAdmin, base `northwind` | `Unidad 10/` | `237_consultas.sql` |
| Documentación del origen | `Unidad 10/` | `237_origen.md` |

**Paso 1. Conecta y carga.**
1. **Inicio > Obtener datos > Más… > Base de datos PostgreSQL > Conectar.**
2. **Servidor:** `localhost`. **Base de datos:** `northwind`. **Modo:** Importar. Aceptar.
3. Si pide credenciales, elige la pestaña **Base de datos** y escribe tu usuario y contraseña de PostgreSQL **directamente en Power BI**.
   - Power BI las guarda en la configuración de tu computadora, no dentro del `.pbix`.
   - **No las escribas en ningún archivo** ni me las mandes.
4. Si aparece un aviso de que no se pudo conectar con cifrado y te ofrece conectar sin cifrar, acepta. Es normal con un PostgreSQL local.
5. En el **Navegador**, marca estas 4 tablas del esquema `dbt_diego_dev`:
   - `fct_ventas_p6`;
   - `dim_producto_p6`;
   - `dim_canal_p6`;
   - `dim_fecha_p6`.
6. Haz clic en **Cargar**, no en Transformar. Guarda como `237_ventas_p6.pbix`.

**Paso 2. Comprueba que llegó completo.**
1. En la **Vista de tabla**, anota cuántas filas tiene cada una de las 4 tablas.
2. En `237_consultas.sql`, escribe **una** consulta que cuente las filas de las 4 tablas en pgAdmin. Pista: cuatro `SELECT` con `COUNT(*)` unidos con `UNION ALL`, con una columna que diga el nombre de la tabla. Anota el resultado como comentario.
3. En `237_origen.md`, haz la tabla de comparación: tabla, filas en Power BI, filas en SQL y si coinciden.

**Paso 3. Documenta el origen.**
En `237_origen.md`, escribe:
- **Origen:** servidor, base, esquema y tablas.
- **Modo:** Importar, y qué significa en una frase.
- **Pasos aplicados:** abre **Transformar datos**, elige `fct_ventas_p6` y anota qué pasos aparecen. Luego cierra **sin cambiar nada**.
- **Cómo se actualiza:** qué hay que hacer en Power BI después de correr `dbt build` con un lote nuevo.
- **Credenciales:** dónde quedan guardadas, sin escribirlas.

**Criterios de comprobación:**
- las 4 tablas tienen las mismas filas en Power BI y en SQL;
- `fct_ventas_p6` tiene 9 filas, como en tu Proyecto 6;
- ni `237_origen.md` ni `237_consultas.sql` contienen tu contraseña;
- `237_ventas_p6.pbix` está guardado en `Unidad 10/`.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. Si mañana cargas un lote nuevo con `dbt build`, ¿tu informe lo mostrará sin que hagas nada? ¿Qué tienes que hacer y por qué?
2. ¿Qué guarda el archivo `.pbix` y qué no guarda?
3. ¿Por qué comparaste los conteos con SQL si Power BI «solo copió» las tablas?

**Lo que repasas:**
- reconciliación contra la fuente (236);
- carga incremental y `dbt build` (229 y 230);
- credenciales fuera de los archivos del proyecto (230: `profiles.yml`);
- `COUNT(*)` y `UNION ALL`.
