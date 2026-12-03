# Ejercicio 258. Proyecto 7: hallazgos

Tu tablero ya responde las peticiones de Laura. Pero Laura lo ve 5 minutos antes de su junta: no va a explorar cada gráfico. Necesita que alguien le diga **qué es lo importante**, con qué evidencia y hasta dónde se puede afirmar. Eso es un **resumen ejecutivo**. En este ejercicio no abres Power BI para construir nada; usas tu tablero y tu script para **leer** los datos y escribir lo que encontraste.

## La idea (una sola)

Un hallazgo no es una opinión ni una cifra suelta. Tiene cuatro partes:

| Parte | Qué dice | Ejemplo (biblioteca) |
| --- | --- | --- |
| 1. **Lo observado** | Qué pasó, con cifra y comparación | «En mayo los préstamos bajaron 25 % contra abril (400 → 300)» |
| 2. **La evidencia** | De dónde sale la cifra: medida, filtro, visual o script | «Tarjeta Préstamos con Mes = mayo; control: `ej_control.py`» |
| 3. **El límite** | Qué **no** se puede afirmar con estos datos | «No sabemos por qué vinieron menos personas» |
| 4. **El siguiente paso** | Qué conviene revisar o decidir, **sin inventar la causa** | «Comparar con el calendario escolar de mayo» |

La regla más importante: **separar lo que los datos muestran (qué, cuánto y dónde) de lo que no muestran (por qué)**. «Las ventas bajaron porque los clientes se fueron a la competencia» es una **afirmación causal**: no hay ningún dato de la competencia que la sostenga. «Las ventas bajaron 21.48 %, sobre todo por menos tickets» sí se sostiene con los datos.

**Una herramienta para encontrar «dónde»: descomponer la variación.** Las ventas son tickets × ticket promedio. Si las ventas cambian, el cambio viene de uno de los dos factores o de ambos:

```text
(1 + var. ventas) = (1 + var. tickets) × (1 + var. ticket promedio)
```

- Si cayeron los **tickets** y el ticket promedio casi no cambió, vino menos gente o hubo menos compras.
- Si cayó el **ticket promedio**, la gente compró, pero gastó menos en cada compra.

Son dos problemas distintos, con decisiones distintas.

**Por qué importa en equipos reales:** un resumen ejecutivo con una causa inventada puede llevar a una decisión cara. Por ejemplo, bajar precios para «competir», cuando el problema era otro. Por eso los equipos de datos escriben hallazgos con evidencia y límites, y dejan las causas como **hipótesis por comprobar**.

**Términos nuevos:**
- **Hallazgo:** un hecho importante encontrado en los datos, con cifra, comparación, evidencia y límite.
- **Resumen ejecutivo:** los hallazgos más importantes en pocas líneas, al principio del documento, para quien decide y tiene poco tiempo.
- **Afirmación causal:** decir que algo pasó **por** otra cosa. Necesita datos de esa otra cosa; si no los hay, es una **hipótesis**.
- **Descomposición de la variación:** separar un cambio en los factores que lo forman, por ejemplo ventas = tickets × ticket promedio.

## Herramientas

No hay sintaxis nueva. Usas:
- tu tablero `257_tablero.pbix` con las segmentaciones (filtros por mes, sucursal, canal y categoría);
- pandas o SQLite en `258_control.py`, como en el 256 y el 257: `merge` o `JOIN`, `groupby` o `GROUP BY`, `nunique` o `COUNT(DISTINCT ...)`.

## Ejemplo (otros datos)

Biblioteca, préstamos de abril y mayo. Este script se puede ejecutar tal cual (solo usa Python, sin archivos):

```python
abril = {"visitas": 200, "prestamos": 400}
mayo = {"visitas": 150, "prestamos": 300}

def variacion(nuevo, anterior):
    return (nuevo / anterior - 1) * 100

por_visita_abril = abril["prestamos"] / abril["visitas"]   # 2.0
por_visita_mayo = mayo["prestamos"] / mayo["visitas"]      # 2.0

print(f"Préstamos: {variacion(mayo['prestamos'], abril['prestamos']):.2f} %")     # -25.00 %
print(f"Visitas: {variacion(mayo['visitas'], abril['visitas']):.2f} %")           # -25.00 %
print(f"Préstamos por visita: {variacion(por_visita_mayo, por_visita_abril):.2f} %")  # 0.00 %
```

Comprobación: (1 − 0.25) × (1 + 0) = 0.75, es decir, −25 %. Toda la caída viene de las visitas.

**Hallazgo bien escrito:**

| # | Lo observado | Evidencia | Límite | Siguiente paso |
| --- | --- | --- | --- | --- |
| 1 | En mayo los préstamos bajaron 25 % (400 → 300). Toda la baja viene de las visitas (−25 %); cada visitante siguió llevándose 2 libros | Script de control; tarjeta Préstamos con Mes = mayo | No hay datos de por qué vinieron menos personas | Revisar el calendario escolar y el horario de mayo |

**Reescritura de una afirmación causal:**
- ❌ «Los préstamos bajaron porque hubo vacaciones.» No hay datos de vacaciones.
- ✅ «Los préstamos bajaron 25 % porque hubo menos visitas; cada visitante se llevó lo mismo. Las vacaciones son una hipótesis: para comprobarla haría falta el calendario escolar y comparar con mayo de otros años.»

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Datos (**no se modifican**) | `proyecto_7/datos/` | los 4 CSV |
| Tu tablero (solo lo lees) | `proyecto_7/` | `257_tablero.pbix` |
| Tu script de evidencia | `proyecto_7/` | `258_control.py` |
| Tus hallazgos y tu resumen | `proyecto_7/` | `258_hallazgos.md` |

**Paso 1. Reunir la evidencia.**
En `258_control.py`, calcula e imprime:
1. **Junio contra mayo de 2026:**
   - ventas, tickets y ticket promedio de cada mes, con la variación % de cada uno;
   - la diferencia en pesos (junio − mayo) por sucursal, por canal y por categoría.
2. **Venta en línea:** la participación en línea % y las ventas en línea en pesos de dos trimestres: diciembre 2025 a febrero 2026, y septiembre a noviembre de 2026.
3. **Categorías, año completo:** ventas, % de las ventas totales y margen bruto % de cada categoría.

Pista: una función que reciba una lista de meses y devuelva los indicadores te sirve para los puntos 1 y 2. Confirma en tu tablero al menos una cifra de cada punto con las segmentaciones.

**Paso 2. Escribir los hallazgos.**
En `258_hallazgos.md`, haz una tabla con **al menos 3 hallazgos**, uno de cada punto del paso 1, con las columnas:
`# | Lo observado | Evidencia | Petición | Límite | Siguiente paso`.
- **Lo observado** lleva una cifra y una comparación.
- **Evidencia** dice el script y el visual o filtro del tablero donde se ve.
- **Petición** es el número de la petición de Laura (256) que responde.
- **Siguiente paso** no inventa causas.

**Paso 3. Resumen y afirmaciones causales.**
1. Al **inicio** de `258_hallazgos.md`, escribe el **resumen ejecutivo**: 3 viñetas, una por hallazgo, de una línea cada una, en el orden de lo más importante para las decisiones de Laura (inventario por sucursal e inversión en línea).
2. Al final, en una sección **«Lo que no podemos afirmar»**, reescribe estas tres frases. Imagina que alguien las dijo en la junta:
   - «Las ventas bajaron en junio porque los clientes se fueron a la competencia.»
   - «La venta en línea creció gracias a la campaña en redes sociales.»
   - «Norte vende cada vez más porque su encargado es mejor que los demás.»

   Para cada una, escribe qué **sí** muestran los datos y qué dato haría falta para comprobar la causa.

**Criterios de comprobación:**
- junio contra mayo:
  - ventas 194,673 → 152,852 (−21.48 %);
  - tickets 531 → 425 (−19.96 %);
  - ticket promedio 366.62 → 359.65 (−1.90 %);
- diferencia junio − mayo:
  - por sucursal: Centro −12,046; Norte −17,278; Sur −12,497;
  - por canal: En línea −10,776; Mostrador −31,045;
  - por categoría: Arte −4,100; Escolar −12,411; Oficina −23,015; Servicios −2,295;
- venta en línea: dic–feb 11.53 % (68,478); sep–nov 21.56 % (143,427);
- categorías, año: Oficina 40.25 % de las ventas con margen 28.24 %; Escolar 29.14 % y 39.38 %; Arte 25.22 % y 47.70 %; Servicios 5.39 % y 68.55 %;
- 3 hallazgos o más, cada uno con las cuatro partes y ligado a una petición;
- el resumen ejecutivo está al inicio, con 3 viñetas;
- ninguna frase afirma una causa sin datos; las tres frases están reescritas;
- los archivos de `datos/` siguen sin cambios.

## Preguntas de comprensión (una o dos frases)

1. En junio, ¿la caída vino de menos tickets o de tickets más bajos? ¿Cómo lo sabes, y por qué le importa a Laura la diferencia?
2. Las ventas de Norte pasaron de 188,200 (dic–feb) a 242,973 (sep–nov), +29.10 %. ¿Por qué esa comparación no basta para decir «Norte crece 29 % al año»? Pista: piensa en qué meses tiene cada trimestre y en qué datos faltan (256).
3. La categoría Oficina es la que más vende. ¿Es también la que más conviene impulsar? Responde con las dos cifras de la categoría y di qué dato faltaría para decidirlo.

**Lo que repasas:**
- fichas y peticiones (256);
- tu tablero y sus segmentaciones (257);
- funciones, `groupby` y conteo distinto (Unidades 4 a 6);
- consulta de control (252);
- variación relativa (249);
- margen en pesos frente a margen % (257).
