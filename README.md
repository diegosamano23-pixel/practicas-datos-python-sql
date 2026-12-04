# Prácticas de Python, SQL y análisis de datos

Este repositorio organiza los ejercicios y proyectos de práctica que he completado durante mi formación en análisis e ingeniería de datos. El objetivo es conservar el código por unidad, practicar Git y documentar el avance con ejemplos reproducibles.

## Organización

Cada carpeta contiene los archivos de la unidad correspondiente: ejercicios, explicaciones, código y archivos pequeños de práctica necesarios para reproducir algunos ejemplos.

| Carpeta | Contenido |
| --- | --- |
| `Aprendizaje/Python/Unidad 1` a `Unidad 4` | Fundamentos de programación y bases de Python. |
| `Aprendizaje/Python/Unidad 5` | Consultas SQL y práctica con PostgreSQL. |
| `Aprendizaje/Python/Unidad 6` | Análisis de datos con Python, pandas, NumPy y visualización. |
| `Aprendizaje/Python/Unidad 7` | Estadística, probabilidad y experimentación. |
| `Aprendizaje/Python/Unidad 8` | Funciones, archivos, pruebas, API y construcción de un pipeline local. |
| `Aprendizaje/Python/Unidad 9` | Modelado dimensional e ingeniería analítica con PostgreSQL y dbt. Incluye el Proyecto 6, un almacén de ventas con pruebas y conciliación; ver `Unidad 9/proyecto_6/README.md`. |
| `Aprendizaje/Python/Unidad 10` | Business Intelligence: KPI, Excel, Power Query, modelado y DAX en Power BI Desktop. Incluye el Proyecto 7, un tablero de ventas y margen con cifras comprobadas en Python y SQL; ver `Unidad 10/proyecto_7/README.md`. |

Las unidades 1–10 están incluidas como material de estudio. Cada ejercicio debe leerse junto con su archivo de instrucciones; las unidades pueden contener prácticas de distintos niveles de avance.

## Proyecto dirigido con IA: CFDI Lens

**Aplicación en línea:** <https://cfdi-lens.onrender.com> (piloto gratuito; cualquiera puede crear una cuenta de prueba).

CFDI Lens es una aplicación web para despachos contables en México. Lee facturas CFDI 4.0 en XML (y PDF o fotos con
un modelo de IA cuando se configura un proveedor; el piloto publicado no usa ninguno), revisa que sus importes cuadren, las guarda en PostgreSQL separadas por despacho y las concilia con el estado de
cuenta del banco.

**Autoría.** Es un proyecto dirigido por mí y construido con un asistente de IA (Claude), que escribió el código,
las pruebas y la documentación. No lo presento como código mío: lo replicaré a mano al terminar mi ruta de estudio y
entonces lo agregaré como proyecto propio.

| Qué hice yo | Qué hizo la IA |
| --- | --- |
| Definí qué debía resolver cada fase y tomé las decisiones de producto: registro propio para despachos y contadores independientes, servicios gratuitos, antispam, prueba de IA limitada por cuenta. | Escribió el código (Python, FastAPI, PostgreSQL, htmx), las pruebas automáticas y las guías de cada fase. |
| Lo publiqué y lo configuré en producción: Render (aplicación), Neon (PostgreSQL), API de Gmail con OAuth para los correos y Cloudflare Turnstile como antispam. | Propuso las opciones gratuitas y explicó cada paso de configuración. |
| Revisé y aprobé el aviso de privacidad y comprobé que los correos lleguen. | Redactó el borrador del aviso y lo adaptó a lo que hace el piloto. |

**Lo que muestra:** cómo llevar una idea a un servicio publicado, con varias cuentas separadas en la base de datos
(seguridad a nivel de fila en PostgreSQL), verificación de correo con enlaces de un solo uso, límites contra abuso y
537 pruebas automáticas. El código fuente está en un repositorio privado; los datos de demostración son sintéticos y
no tienen validez fiscal.

## Entorno

Los ejercicios se desarrollaron principalmente con Python y PostgreSQL. Los archivos indican los paquetes externos necesarios cuando corresponde. No se incluyen entornos virtuales; cada persona puede crear el suyo en su computadora.

## Datos y privacidad

Los datos de los ejercicios son de práctica. No se incluyen credenciales reales, archivos `.env`, entornos virtuales ni datos personales. Antes de agregar nuevos archivos, revisaré que no contengan información privada.
