# Análisis de pedidos de Northwind con SQL y Python

## ¿Qué se hace en este proyecto?

Aquí se analiza la información de los pedidos de julio de 1996. La empresa necesita conocer cuánto se vendió, cuáles fueron los principales clientes, qué clientes no hicieron pedidos y cómo fueron cambiando los importes durante el mes.

Este es el proyecto integrador de la unidad 5. Se utilizan consultas de PostgreSQL y un programa de Python para comprobar que los resultados coincidan.

## Datos y reglas que se utilizaron

- Base de datos: Northwind para PostgreSQL.
- Fecha inicial: 1996-07-01, incluida.
- Fecha final: 1996-08-01, sin incluirla.
- El período se consulta mediante la fecha del pedido: orders.order_date.
- El precio se obtiene de order_details, porque ahí se conserva el precio que tenía el producto al realizar la venta.
- Para calcular el importe se convierte el precio a NUMERIC(10,2) y después se multiplica por la cantidad.
- Los importes se calculan antes de descuentos y sin incluir el costo de envío. Por eso no representan la ganancia de la empresa.

Las consultas SQL trabajan con julio de 1996. El programa de Python permite ingresar otro período y utiliza la misma regla: tomar la fecha inicial y excluir la final.

## Archivos del proyecto

| Archivo | ¿Para qué sirve? |
|---|---|
| [REQUISITOS.md](REQUISITOS.md) | Describe lo que debe mostrar cada reporte y cómo comprobarlo. |
| [consultas.sql](consultas.sql) | Contiene los cinco reportes y las consultas de apoyo para verificar clientes. |
| [reporte_mensual.py](reporte_mensual.py) | Consulta desde Python el conteo de pedidos y el resumen del período ingresado. |
| [RESULTADOS.md](RESULTADOS.md) | Guarda los resultados obtenidos y las comprobaciones realizadas. |
| [convertir_tabla.py](convertir_tabla.py) | Convierte los resultados copiados de pgAdmin a una tabla Markdown para documentarlos. |

## Reportes de SQL

1. Cantidad de pedidos del mes.
2. Resumen mensual: pedidos distintos, líneas de detalle, unidades e importe.
3. Los cinco clientes con mayor importe durante el período.
4. Clientes que no hicieron pedidos durante ese mes.
5. Importe por día, acumulado y diferencia respecto al día anterior disponible.

Para contar pedidos después de unirlos con sus detalles se utiliza COUNT(DISTINCT ...), porque un pedido puede aparecer en varias líneas. Cada línea corresponde a un producto dentro de ese pedido.

En el reporte diario, LAG compara con la fecha anterior que aparece en los resultados. Si no hubo pedidos en un día, no se agrega una fila para ese día. La primera diferencia queda como NULL porque no tiene un importe anterior para comparar.

## ¿Qué se necesita para ejecutarlo?

- Python. Se trabajó con Python 3.14.5.
- PostgreSQL. Se trabajó con PostgreSQL 18.
- pgAdmin para cargar los datos y ejecutar las consultas.
- La base northwind cargada en el servidor.
- Psycopg 3, que permite conectar Python con PostgreSQL.

### Preparar la base de datos

Si todavía no se tienen los datos, se debe crear una base vacía llamada northwind desde pgAdmin y ejecutar el archivo northwind_para_cargar.sql, que está en la carpeta Unidad 5. Si la base ya está cargada, se utiliza esa misma base.

La versión de Northwind utilizada proviene de [pthom/northwind_psql](https://github.com/pthom/northwind_psql). El archivo NORTHWIND_LICENSE.txt de Unidad 5 conserva la licencia de los datos.

### Preparar Python

Los siguientes comandos se ejecutan desde la carpeta **Unidad 5**, que contiene Proyecto_Analisis_Northwind.

Para crear el entorno virtual, si aún no existe:

```powershell
python -m venv .venv
```

Para instalar la biblioteca de conexión:

```powershell
.\.venv\Scripts\python.exe -m pip install "psycopg[binary]"
```

Se utiliza el entorno virtual de Unidad 5 para instalar y ejecutar con el mismo Python. Estos comandos no necesitan activar el entorno.

## ¿Cómo se ejecutan las consultas?

1. Abrir pgAdmin y conectarse al servidor.
2. Seleccionar la base northwind y abrir Query Tool.
3. Abrir consultas.sql.
4. Seleccionar el bloque del reporte que se quiere revisar y ejecutarlo.
5. Comparar las cifras con RESULTADOS.md.

Las consultas de este archivo leen los datos; no actualizan ni eliminan registros.

## ¿Cómo se ejecuta el programa de Python?

La conexión se configura dentro de reporte_mensual.py. Los valores usados son:

| Parámetro | Valor |
|---|---|
| host | localhost |
| port | 5432 |
| dbname | northwind |
| user | postgres |

Si el servidor utiliza otro puerto o usuario, se deben ajustar esos valores en el archivo.

Desde **Unidad 5**, ejecutar:

```powershell
.\.venv\Scripts\python.exe .\Proyecto_Analisis_Northwind\reporte_mensual.py
```

Si la terminal ya está dentro de **Proyecto_Analisis_Northwind**, ejecutar:

```powershell
..\.venv\Scripts\python.exe .\reporte_mensual.py
```

El programa solicita la contraseña de PostgreSQL y las dos fechas. La contraseña se pide con getpass: no se muestra mientras se escribe y se confirma pulsando Enter. No se guarda dentro del código.

Para reproducir el análisis mensual, ingresar:

- Fecha de inicio: 1996-07-01.
- Fecha final: 1996-08-01.

Las fechas deben escribirse como AAAA-MM-DD. La fecha inicial debe ser anterior a la final.

## ¿Qué comprueba el programa?

Se ejecutan dos consultas: una cuenta pedidos desde orders y otra obtiene el resumen al unir orders con order_details. Después se comparan sus conteos de pedidos.

Si coinciden, se muestran pedidos, líneas, unidades e importe con sus etiquetas. Esa comparación verifica el conteo; las demás comprobaciones están documentadas en RESULTADOS.md.

Los valores de las fechas se pasan como parámetros separados del SQL. La conexión y el cursor se cierran mediante with. Si ocurre un error de conexión o de consulta, el programa muestra el mensaje devuelto por Psycopg.

Cuando el período no contiene pedidos, COALESCE permite mostrar cero en las sumas de unidades e importe.

## Resultados comprobados

| Inicio incluido | Fin excluido | Pedidos | Líneas | Unidades | Importe |
|---|---|---:|---:|---:|---:|
| 1996-07-01 | 1996-08-01 | 22 | 59 | 1462 | 30192.10 |
| 2099-01-01 | 2099-02-02 | 0 | 0 | 0 | 0.00 |

Además, se comprobaron estos resultados de julio:

- La suma de importes de los cinco clientes principales es 17992.70, menor que el total mensual de 30192.10.
- Hay 20 clientes con pedidos y 71 sin pedidos en ese mes. La suma coincide con los 91 clientes registrados.
- El último acumulado diario es 30192.10 y coincide con el resumen mensual.
- El resumen de Python coincide con las cifras obtenidas en SQL.

Los resultados completos se encuentran en [RESULTADOS.md](RESULTADOS.md).

## Utilidad para convertir tablas a Markdown

convertir_tabla.py se utiliza para dar formato a los resultados copiados de pgAdmin. Para usarla, instalar desde Unidad 5:

```powershell
.\.venv\Scripts\python.exe -m pip install pandas tabulate
```

Después ejecutar:

```powershell
.\.venv\Scripts\python.exe .\Proyecto_Analisis_Northwind\convertir_tabla.py
```

Cuando el programa espere, copiar desde pgAdmin las filas con sus encabezados, volver a la terminal y pulsar Enter. Se muestra una tabla Markdown que se puede copiar al documento de resultados. Esta utilidad no es necesaria para ejecutar el reporte mensual.

## Alcance actual y mejoras posibles

El programa de Python muestra el resumen del período; los cinco reportes completos se consultan desde pgAdmin. No genera archivos de resultados automáticamente.

La entrada de fechas todavía no tiene una validación propia de formato ni comprueba que el inicio sea anterior al final. Los errores de fechas que detecta PostgreSQL se muestran mediante el manejo de errores de Psycopg. Como mejora, se puede validar el período antes de abrir la consulta.
