# Ejercicio 249. Variación absoluta y relativa

En el 248 le dijiste a la gerente que web va un 5.37 % abajo. Ella responde: «¿5 % de qué? ¿Cuánto dinero es? Y la participación de web, ¿bajó 1 % o bajó 1 punto?». Cada pregunta pide una medida distinta, y confundirlas es uno de los errores más comunes al reportar.

## La idea (una sola)

| Medida | Qué responde | Unidad | Web, del 1 al 20 de noviembre contra el 1 al 20 de octubre |
| --- | --- | --- | --- |
| **Variación absoluta** | ¿Cuánto cambió? | La de la medida: pesos | 2,115 − 2,235 = **−120 pesos** |
| **Variación relativa** | ¿Cuánto cambió en proporción a lo que había? | % | −120 / 2,235 = **−5.37 %** |

Cuando lo que cambia **ya es un porcentaje**, como la participación de web en las ventas, hay dos formas de medir su cambio:

| Medida | Cálculo | Web | Se escribe |
| --- | --- | --- | --- |
| **Puntos porcentuales (p.p.)** | % nuevo − % anterior | 40.29 % − 41.70 % = −1.41 | **−1.41 p.p.** |
| **Variación relativa del %** | (% nuevo − % anterior) / % anterior | −1.41 / 41.70 | **−3.39 %** |

Decir «la participación de web bajó 1.41 %» está **mal**: bajó 1.41 **puntos**. En proporción a lo que tenía, bajó 3.39 %.

**Por qué importa en equipos reales:** «la tasa de error subió de 2 % a 3 %» puede presentarse como «subió 1 %» o como «subió 50 %», y las dos afirmaciones están mal escritas o son engañosas sin su unidad. Lo correcto es «subió 1 punto porcentual, un 50 % más». En reportes ejecutivos se muestran las dos con su unidad.

**Términos nuevos:**
- **Variación absoluta:** nuevo − anterior, en la unidad de la medida.
- **Variación relativa:** (nuevo − anterior) / anterior, en %.
- **Punto porcentual (p.p.):** la diferencia entre dos porcentajes. De 41.70 % a 40.29 % hay −1.41 p.p.

## Sintaxis DAX nueva

No hay funciones nuevas: combinas las que ya conoces.

```text
Variación = [Ventas] - [Ventas mes anterior]
% participación = DIVIDE([Ventas], CALCULATE([Ventas], REMOVEFILTERS(ventas[canal])))
% participación mes anterior = CALCULATE([% participación], DATEADD(calendario[fecha], -1, MONTH))
Cambio participación (p.p.) = ([% participación] - [% participación mes anterior]) * 100
```

- `REMOVEFILTERS(ventas[canal])` quita solo el filtro de esa **columna**, como viste en el 246. Aquí el canal es una columna de la tabla de ventas, no una dimensión aparte.
- `CALCULATE([% participación], DATEADD(...))` reutiliza una medida completa en el mes anterior, igual que en el 248.
- **Formato de `Cambio participación (p.p.)`:** número decimal con 2 decimales, **no** porcentaje. Si le das formato de porcentaje, se leería «−1.41 %», justo el error que quieres evitar. Por eso se multiplica por 100 y la unidad va en el nombre.

## Ejemplo (otros datos)

Una biblioteca mide su tasa de devoluciones a tiempo. Este ejemplo se ejecuta en **pgAdmin**, con la función de ventana `LAG`, que trae el valor de la fila anterior. No se entrega.

```sql
WITH meses(mes, orden, prestamos, a_tiempo) AS (
    VALUES ('enero', 1, 50, 40), ('febrero', 2, 50, 42)
),
tasas AS (
    SELECT mes, orden, a_tiempo,
           100.0 * a_tiempo / prestamos AS tasa_pct
    FROM meses
)
SELECT mes,
       a_tiempo,
       a_tiempo - LAG(a_tiempo) OVER (ORDER BY orden)                       AS variacion_abs,
       ROUND(tasa_pct, 2)                                                   AS tasa_pct,
       ROUND(tasa_pct - LAG(tasa_pct) OVER (ORDER BY orden), 2)             AS cambio_pp,
       ROUND(100 * (tasa_pct - LAG(tasa_pct) OVER (ORDER BY orden))
                 / LAG(tasa_pct) OVER (ORDER BY orden), 2)                  AS cambio_relativo_pct
FROM tasas
ORDER BY orden;
```

Resultado:

| mes | a_tiempo | variacion_abs | tasa_pct | cambio_pp | cambio_relativo_pct |
| --- | --- | --- | --- | --- | --- |
| enero | 40 | *(nulo)* | 80.00 | *(nulo)* | *(nulo)* |
| febrero | 42 | 2 | 84.00 | 4.00 | 5.00 |

Se lee: «la tasa de devoluciones a tiempo subió **4 puntos porcentuales**, de 80 % a 84 %, un **5 %** más que en enero; son **2 devoluciones** más».

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu informe | `Unidad 10/` | `249_variacion.pbix` |
| Tus notas | `Unidad 10/` | `249_variacion.md` |

Abre tu `248_tiempo.pbix` y guárdalo de inmediato como `249_variacion.pbix`. Trabaja solo en la copia.

**Preparación:** agrega una **Segmentación** con `nombre_mes` y selecciona **noviembre**. Deja la segmentación de `dia` del 1 al 20.

**Paso 1. Absoluta y relativa.**
1. Crea `Variación` (en pesos). Ya tienes `Variación %` del 248.
2. Crea una **Tabla** con `canal`, `Ventas`, `Ventas mes anterior`, `Variación` y `Variación %`. Anótala, con el total.

**Paso 2. Participación y puntos porcentuales.**
1. Crea `% participación`, `% participación mes anterior` y `Cambio participación (p.p.)`. Dales formato: porcentaje a las dos primeras y número decimal a la tercera.
2. Crea `Cambio relativo participación = DIVIDE([% participación] - [% participación mes anterior], [% participación mes anterior])`, con formato de porcentaje.
3. Crea otra **Tabla** con `canal` y estas cuatro medidas. Anótala, con el total.

**Paso 3. El mensaje.**
1. Escribe en `249_variacion.md` un párrafo para la gerente sobre web. Debe tener, cada una con su unidad correcta:
   - la variación absoluta;
   - la variación relativa;
   - el cambio de participación en p.p.;
   - el cambio relativo de la participación.

   Recuerda que el periodo está incompleto (248).
2. Escribe también **una frase mal redactada** que alguien podría publicar con estas cifras, y explica por qué está mal.
3. Guarda el informe.

**Criterios de comprobación:**
- `Variación`: tienda +10, web −120 y total −110;
- `Variación %`: tienda 0.32 %, web −5.37 % y total −2.05 %;
- `% participación`: tienda 59.71 % contra 58.30 %, y web 40.29 % contra 41.70 %; el total 100 % en los dos;
- `Cambio participación (p.p.)`: tienda +1.41, web −1.41 y total 0;
- `Cambio relativo participación`: tienda 2.42 % y web −3.39 %;
- ninguna medida en p.p. tiene formato de porcentaje.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué los p.p. de tienda y web son iguales en valor y de signo contrario, pero sus cambios relativos no (+2.42 % y −3.39 %)?
2. Si alguien dice «la participación de web bajó 1.41 %», ¿qué está mal en la frase y cómo se corrige?
3. En el 248, la fila **Total** de tu tabla por mes mostraba una `Variación %` de 97.95 %. ¿Qué estaba comparando esa celda, y por qué no significa nada?

**Lo que repasas:**
- mes anterior con `DATEADD` y periodo incompleto (248);
- participación con `REMOVEFILTERS` (246);
- `DIVIDE` (247);
- funciones de ventana en SQL, ahora con `LAG`.
