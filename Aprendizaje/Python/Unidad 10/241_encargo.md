# Ejercicio 241. Modelo y relaciones

En el 237 cargaste las 4 tablas de tu almacén, pero Power BI todavía no sabe **cómo se conectan**. En dbt el esquema estrella estaba en tu cabeza y en tus `JOIN`. En Power BI se declara una sola vez, en la **vista de modelo**, y después cada gráfica lo usa sin escribir ningún `JOIN`.

## La idea (una sola)

Una **relación** une una columna de la tabla de hechos con la clave de una dimensión. Tiene dos propiedades:

| Propiedad | Qué dice | En una estrella |
| --- | --- | --- |
| **Cardinalidad** | Cuántas filas de cada lado pueden coincidir | **Varios a uno (\*:1)**: muchas ventas apuntan a un solo canal |
| **Dirección del filtro cruzado** | Hacia dónde viaja un filtro | **Única**: de la dimensión hacia los hechos |

Cuando eliges `canal = web` en una gráfica, el filtro baja por la relación hasta `fct_ventas_p6` y solo suma las ventas web. Es el `JOIN ... WHERE canal = 'web'` que antes escribías a mano.

**Señal de alarma:** si una gráfica muestra **la misma cifra en todas las filas**, por ejemplo el total en cada categoría, la relación no existe o no llega a esa tabla.

**Por qué importa en equipos reales:** un modelo con relaciones mal declaradas da cifras incorrectas en todas las gráficas a la vez. Es el error más caro de un tablero, porque no se ve en ningún paso: se ve en los resultados.

**Términos nuevos:**
- **Relación:** la unión declarada entre una columna de una tabla y otra columna de otra tabla.
- **Cardinalidad:** cuántas filas de cada lado coinciden. `*:1` significa que del lado `1` la clave es única.
- **Dirección del filtro cruzado:** hacia qué tabla se propaga un filtro. **Única** va del lado `1` al lado `*`. **Ambas** va en los dos sentidos y puede producir resultados ambiguos; en una estrella no se usa.

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| **Vista de modelo**: el tercer ícono de la barra izquierda, con tres cuadros unidos | Muestra las tablas y las líneas de sus relaciones. En la línea se ven el `1`, el `*` y una flecha con la dirección |
| **Inicio > Administrar relaciones** | Lista las relaciones: crear, editar o eliminar |
| Arrastrar una columna de una tabla sobre la columna de otra | Crea una relación entre esas dos columnas |
| Doble clic en una línea de relación | Abre su configuración: columnas, cardinalidad y dirección |
| Objeto visual **Tabla** | Muestra columnas y sumas en filas, para comprobar cifras |

Al cargar, Power BI **detecta relaciones solo** por nombres de columna iguales. Puede acertar, equivocarse de columna o no encontrar nada. Siempre se revisan.

## Ejemplo (otros datos)

Una biblioteca con un esquema estrella pequeño. Usa los tres archivos de `Unidad 10/` (no se entregan):

```text
241_ej_prestamos.csv (hechos)   241_ej_socios.csv   241_ej_libros.csv
prestamo_id,socio_id,libro_id   socio_id,nombre     libro_id,titulo,genero
P1,S01,L1                       S01,Ana             L1,Ficciones,Cuento
P2,S01,L2                       S02,Luis            L2,Rayuela,Novela
P3,S02,L1                       S03,Marta           L3,Aura,Novela
P4,S03,L3
P5,S02,L2
```

1. En un informe nuevo, carga los tres con **Obtener datos > Texto o CSV > Cargar**.
2. Abre la **vista de modelo**. Lo más probable es que Power BI ya haya creado dos relaciones: `socio_id` y `libro_id`.
   - Haz doble clic en la línea entre `241_ej_prestamos` y `241_ej_socios`. Verás: **Cardinalidad: Varios a uno (\*:1)**; **Dirección del filtro cruzado: Única**. Es lo correcto.
   - Si no hay líneas, arrastra `socio_id` de préstamos sobre `socio_id` de socios, y lo mismo con `libro_id`.
3. En la **vista de informe**, crea un objeto visual **Tabla** con `nombre` (de socios) y el **recuento** de `prestamo_id` (de préstamos): Ana **2**, Luis **2**, Marta **1**, total **5**.
4. **Prueba la señal de alarma:**
   - en la vista de modelo, haz clic derecho en la línea de socios y elige **Eliminar**;
   - vuelve a la tabla: ahora Ana, Luis y Marta muestran **5** cada uno. Sin relación, el filtro por socio no llega a los préstamos.
   - Deshaz con **Ctrl + Z**, o vuelve a crear la relación arrastrando la columna.
5. Cambia `nombre` por `genero` (de libros): Cuento **2**, Novela **3**.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu modelo | `Unidad 10/` | `241_modelo_p6.pbix` |
| Tus notas | `Unidad 10/` | `241_modelo.md` |

**Paso 1. Revisa lo que detectó Power BI.**
1. Abre tu `237_ventas_p6.pbix` y guárdalo de inmediato como `241_modelo_p6.pbix`. Trabaja solo en la copia.
2. Abre la **vista de modelo** y **Administrar relaciones**. En `241_modelo.md`, anota cada relación que Power BI creó: tabla y columna de cada lado, cardinalidad y dirección. Si no creó ninguna, anótalo.

**Paso 2. Deja la estrella correcta.**
1. El modelo debe tener **exactamente 3 relaciones**, todas **Varios a uno (\*:1)** y con dirección **Única**:

   | Desde (lado \*) | Hacia (lado 1) |
   | --- | --- |
   | `fct_ventas_p6[producto_sk]` | `dim_producto_p6[producto_sk]` |
   | `fct_ventas_p6[canal]` | `dim_canal_p6[canal]` |
   | `fct_ventas_p6[fecha]` | `dim_fecha_p6[fecha]` |

2. Crea las que falten y **elimina** cualquier otra. Cuidado con una relación por `producto_id`: en `dim_producto_p6` esa columna **no es única** (A1 tiene dos versiones).
3. En `241_modelo.md`, anota qué creaste, qué eliminaste y por qué.

**Paso 3. Comprueba que los filtros llegan.**
1. En la vista de informe, crea dos objetos visuales **Tabla**:
   - `categoria` (de `dim_producto_p6`) con la suma de `importe_bruto` (de `fct_ventas_p6`);
   - `canal` (de `dim_canal_p6`) con la suma de `importe_bruto`.
2. Anota sus cifras en `241_modelo.md` y compáralas con tu Proyecto 6:
   - **Por canal:** `sin_canal` 1,000.00, `tienda` 640.00 y `web` 377.00 (Ficha C de tu README).
   - **Por categoría:** el total debe dar 2,017.00. Para comprobar cada categoría, escribe en `241_consultas.sql` la consulta con `JOIN` y `GROUP BY categoria` sobre las tablas de `dbt_diego_dev`, y anota su resultado.
3. Guarda el informe.

**Criterios de comprobación:**
- exactamente 3 relaciones, todas `*:1` y con dirección Única, por las columnas de la tabla;
- ninguna categoría ni canal muestra el total general repetido;
- las cifras de Power BI coinciden con las de SQL, en total y en cada fila.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Qué significa que la relación entre `fct_ventas_p6` y `dim_canal_p6` sea Varios a uno, y de qué lado está el «uno»?
2. ¿Por qué la relación con `dim_producto_p6` va por `producto_sk` y no por `producto_id`? Relaciónalo con el 213 y el 231.
3. Si una tabla muestra la misma cifra en todas sus filas, ¿qué revisas primero y por qué?

**Lo que repasas:**
- esquema estrella, grano y claves (205, 213 y 228);
- fanout por una clave que no es única (210 y 231);
- `JOIN` y `GROUP BY` en pgAdmin (232 y 236);
- la prueba `relationships` de dbt (230).
