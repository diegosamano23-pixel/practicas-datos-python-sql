# Ejercicio 255. Seguridad y publicación

Hasta ahora, todo el que abre tu informe ve **todas** las filas. En una empresa no siempre debe ser así: la responsable de tienda debe ver solo las ventas de tienda; el de web, solo las de web; y la gerente, todo. Para eso no se hacen tres informes distintos: se hace **uno solo** con **seguridad a nivel de fila** (RLS), que filtra las filas según quién lo abre.

## La idea (una sola)

Un **rol** es un filtro de filas con nombre. A cada persona se le asigna un rol, y el informe le muestra solo las filas que pasan ese filtro:

| Rol | Filtro (DAX) | Qué ve quien tiene ese rol |
| --- | --- | --- |
| `Tienda` | `[canal] = "tienda"` | Solo las filas de tienda |
| `Web` | `[canal] = "web"` | Solo las filas de web |

Tres reglas que se cumplen siempre:

1. **El filtro viaja por las relaciones.** Si el rol filtra una tabla de dimensión, por ejemplo `canales`, el filtro llega a la tabla de hechos `ventas` por la relación, igual que una segmentación (241).
2. **Varios roles se suman.** Si alguien tiene dos roles, ve la **unión** de las filas de ambos, no la intersección.
3. **El rol se prueba antes de publicar.** En Power BI Desktop, **Ver como** simula el rol sin publicar nada.

**Publicación y permisos (solo diseño en este ejercicio).** Publicar el informe en el servicio de Power BI y asignar personas a roles requiere una cuenta del servicio y una licencia adecuada para compartir. **No publiques ni pagues nada**: aquí solo **documentas el diseño**. Lo que necesitas saber del servicio:

| Rol en el área de trabajo | Qué puede hacer | ¿Le aplica RLS? |
| --- | --- | --- |
| **Administrador** | Todo, incluso dar permisos | No: ve todas las filas |
| **Miembro** | Publicar, editar y compartir | No: ve todas las filas |
| **Colaborador** | Publicar y editar contenido | No: ve todas las filas |
| **Visor** | Solo ver e interactuar | **Sí** |

Dos consecuencias:
- RLS **solo** protege a los Visores. Si le das «Miembro» a alguien, el rol no lo limita.
- En un modelo con RLS, un Visor **sin ningún rol asignado no ve datos**. Por eso quien debe ver todo necesita un rol sin filtro, por ejemplo `Todos`.

**Por qué importa en equipos reales:** «cada quien ve solo lo suyo» es un requisito frecuente en tableros de ventas, sucursales o recursos humanos. Un error de permisos es un **incidente de seguridad**, no un detalle de diseño. Por eso los roles se prueban con **Ver como**, se comprueban con un control independiente y se documentan en una **matriz de acceso**.

**Términos nuevos:**
- **RLS (Row-Level Security, seguridad a nivel de fila):** filtros que limitan qué filas ve cada usuario dentro del mismo modelo.
- **Rol:** un filtro de filas con nombre, definido con una expresión DAX sobre una tabla.
- **Ver como:** simulación en Power BI Desktop de lo que vería alguien con uno o varios roles.
- **Principio de mínimo privilegio:** dar a cada persona solo el acceso que necesita para su trabajo.
- **Matriz de acceso:** tabla que dice, por persona, qué necesita ver, qué rol RLS tiene y qué rol tiene en el área de trabajo.

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| **Modelado > Administrar roles** | Abre el editor de roles: **Nuevo** crea un rol; eliges la tabla y escribes el filtro. Si aparece un generador de reglas, puedes usar **Cambiar al editor DAX** para escribir la expresión |
| **Guardar** (en el editor de roles) | Guarda los roles en el modelo |
| **Modelado > Ver como** | Eliges uno o varios roles y **Aceptar**. Arriba aparece una barra que dice que estás viendo el informe como ese rol |
| **Detener visualización** (en esa barra) | Regresa a la vista sin roles |

Los nombres pueden variar un poco según la versión. En inglés son *Manage roles* y *View as*.

**Fragmento DAX nuevo:** el filtro de un rol es una expresión que se evalúa **en cada fila** de la tabla elegida y devuelve verdadero o falso. Solo quedan visibles las filas con verdadero:

```text
[sucursal] = "norte"
```

## Ejemplo (otros datos)

Usa la biblioteca del 247, [`247_ej_sucursales.csv`](247_ej_sucursales.csv), con la medida `Préstamos = SUM(sucursales[prestamos])`. No se entrega.

1. En un informe nuevo, carga el CSV, crea la medida y ponla en una **Tarjeta**. Sin roles muestra **60**: centro 30, norte 12 y sur 18.
2. **Modelado > Administrar roles > Nuevo.** Nombre: `Norte`. Tabla: `sucursales`. Filtro: `[sucursal] = "norte"`. Crea otro rol, `Sur`, con `[sucursal] = "sur"`. **Guardar**.
3. **Modelado > Ver como**, marca `Norte` y **Aceptar**. La tarjeta muestra **12**.
4. **Ver como** otra vez, marca `Norte` y `Sur` a la vez. La tarjeta muestra **30**: 12 + 18, porque los roles se **suman**.
5. **Detener visualización**: vuelve a **60**.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Ventas diarias (preparadas por el docente, **no se modifican**) | `Unidad 10/` | `248_ventas_diarias.csv` |
| Dimensión de canales (preparada por el docente, **no se modifica**) | `Unidad 10/` | `255_canales.csv` |
| Tu informe | `Unidad 10/` | `255_seguridad.pbix` |
| Tu script de control | `Unidad 10/` | `255_control.py` |
| Tus pruebas y tu matriz de acceso | `Unidad 10/` | `255_seguridad.md` |

Este es un **informe nuevo**.

**Paso 1. Modelo sin roles.**
1. Carga `248_ventas_diarias.csv` como `ventas` y `255_canales.csv` como `canales`. Revisa los tipos en Power Query (fecha: Fecha; importe: Número entero; los demás: Texto).
2. En la vista de modelo, comprueba o crea la relación `canales[canal]` (uno) → `ventas[canal]` (varios), con dirección de filtro **única**.
3. Crea `Ventas = SUM(ventas[importe])` y `Filas = COUNTROWS(ventas)`. Pon las dos en tarjetas, y agrega una **Tabla** con `canales[responsable]` y `Ventas`.
4. Anota en `255_seguridad.md` qué muestran sin roles.

**Paso 2. Roles y pruebas con Ver como.**
1. En **Administrar roles**, crea `Tienda` y `Web`, con el filtro sobre la tabla **`canales`**, no sobre `ventas`. Guarda.
2. Prueba con **Ver como**, una por una:
   - solo `Tienda`;
   - solo `Web`;
   - `Tienda` y `Web` a la vez.
3. En `255_seguridad.md`, haz una tabla de pruebas: `Prueba | Ventas | Filas | Filas de la tabla visual | ¿Esperado?`.
4. Al terminar, **Detener visualización**.

**Paso 3. Control y matriz de acceso.**
1. En `255_control.py`, con el método del 252 (SQLite en memoria, `try` / `finally`), calcula `SUM(importe)` y `COUNT(*)` **por canal** y en total. Compara cada resultado con tu tabla de pruebas.
2. En `255_seguridad.md`, haz la **matriz de acceso** para estas cuatro personas ficticias:
   - la gerente, que debe ver todo;
   - la responsable de tienda;
   - el responsable de web;
   - el analista que mantiene y edita el informe.

   Columnas: `Persona | Qué necesita ver | Rol RLS | Rol en el área de trabajo | Por qué`. Usa las dos consecuencias de la sección de publicación y el principio de mínimo privilegio. Si una persona necesita un rol que no creaste, escribe su nombre y su filtro.
3. Escribe una frase sobre qué **no** comprobaste porque no publicaste el informe.
4. Guarda el informe.

**Criterios de comprobación:**
- sin roles: `Ventas` 13,290 y `Filas` 102;
- `Tienda`: 7,915 y 51, y la tabla visual solo muestra a la responsable de tienda;
- `Web`: 5,375 y 51;
- `Tienda` y `Web` juntos: 13,290 y 102;
- los dos roles filtran la tabla `canales`, no `ventas`;
- el script de control da los mismos valores por canal y en total;
- la matriz de acceso tiene las cuatro personas, y ninguna con más acceso del que necesita;
- `248_ventas_diarias.csv` y `255_canales.csv` siguen sin cambios.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. El rol `Tienda` filtra la tabla `canales`. ¿Por qué cambió la tarjeta `Ventas`, que suma una columna de otra tabla?
2. Con `Tienda` y `Web` a la vez, ¿qué mostró la tarjeta, y qué te dice eso sobre cómo se combinan los roles?
3. Si al responsable de web le das el rol **Miembro** en el área de trabajo, con el rol RLS `Web` asignado, ¿qué filas ve, y por qué es un problema?

**Lo que repasas:**
- relaciones y dirección del filtro (241);
- medidas `SUM` y `COUNTROWS` (244 y 254);
- consulta de control con SQLite (252);
- probar antes de entregar y documentar (252 a 254).
