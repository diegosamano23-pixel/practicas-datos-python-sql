# Ejercicio 234. Fórmulas y referencias

En el 233, una fórmula `SUM(H3:H11)` empezó una fila tarde y nadie lo notó hasta comparar contra el total. En este ejercicio se ve **por qué cambian las referencias al copiar una fórmula** y cómo fijar las que no deben moverse.

## La idea (una sola)

Cuando copias o arrastras una fórmula, Excel **mueve sus referencias** la misma distancia que moviste la fórmula. Un `$` fija la parte que no debe moverse.

| Referencia | Nombre | Al arrastrar hacia abajo |
| --- | --- | --- |
| `E1` | Relativa | Cambia: `E2`, `E3`, `E4`… |
| `$E$1` | Absoluta | No cambia: siempre `$E$1` |

Las referencias relativas sirven para «la cantidad de **esta** fila». Las absolutas sirven para un valor que **todas** las filas comparten, como una tasa o un total.

**Atajo:** con el cursor sobre la referencia dentro de la fórmula, presiona **F4** para agregar los `$`.

**Existe un tercer tipo**, la referencia mixta (`E$1` o `$E1`), que fija solo la fila o solo la columna. Aquí no la necesitas.

**Por qué importa en equipos reales:** una fórmula mal fijada no siempre da error. A veces da un número que parece razonable. Por eso, además de mirar la fórmula, se comprueba el resultado contra un total conocido.

**Términos nuevos:**
- **Referencia relativa:** apunta a una celda **en relación con** la posición de la fórmula. Se ajusta al copiarla.
- **Referencia absoluta:** apunta siempre a la misma celda. Se escribe con `$` antes de la columna y de la fila.

## Funciones nuevas

Tu Excel está en español: usa el nombre de la última columna. (Corrección del 2026-11-30: este encargo suponía Excel en inglés.)

| Función | Qué recibe | Qué devuelve | En español |
| --- | --- | --- | --- |
| `=FORMULATEXT(C3)` | Una celda con fórmula | El texto de su fórmula, por ejemplo `=A3*$E$1` | `FORMULATEXTO` |

También sirve **Fórmulas > Mostrar fórmulas** (Ctrl + `), que muestra todas las fórmulas de la hoja en lugar de sus resultados.

## Ejemplo (otros datos)

Una biblioteca cobra 5 pesos por día de atraso. Abre un libro **nuevo y vacío** y escribe:

| Celda | Escribe | Celda | Escribe |
| --- | --- | --- | --- |
| A1 | `dias_atraso` | E1 | `5` |
| A2 | `2` | | |
| A3 | `4` | | |
| A4 | `1` | | |

**Primero, sin `$`:** en B2 escribe `=A2*E1` y arrástrala hasta B4.

| Celda | Fórmula que queda | Resultado | Por qué |
| --- | --- | --- | --- |
| B2 | `=A2*E1` | `10` | Correcto |
| B3 | `=A3*E2` | `0` | `E1` se movió a `E2`, que está vacía |
| B4 | `=A4*E3` | `0` | Igual, ahora `E3` |

No apareció ningún error: solo ceros que parecen multas sin cobrar.

**Después, con `$`:** en B2 escribe `=A2*$E$1` y arrástrala hasta B4.

| Celda | Fórmula que queda | Resultado |
| --- | --- | --- |
| B2 | `=A2*$E$1` | `10` |
| B3 | `=A3*$E$1` | `20` |
| B4 | `=A4*$E$1` | `5` |

`A2` sí debía moverse, porque cada fila tiene sus días. `$E$1` no, porque la tarifa es la misma para todas. Escribe `=FORMULATEXT(B4)` en otra celda para ver la fórmula como texto.

Este libro de ejemplo no se entrega.

## Tu práctica (3 pasos)

Es la misma semana de la caja del 233, ya con los tipos correctos, pero **sin importes**. La tasa de IVA está en `L2` (16 %).

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Datos (preparados por el docente, **no se modifican**) | `Unidad 10/` | `234_caja_semana.xlsx` |
| Tu copia con fórmulas | `Unidad 10/` | `234_caja_formulas.xlsx` |
| Tus notas | `Unidad 10/` | `234_referencias.md` |

Abre `234_caja_semana.xlsx` y guárdalo de inmediato como `234_caja_formulas.xlsx`. Trabaja solo en la copia.

**Paso 1. Importe (referencias relativas).**
1. En `H2` escribe la fórmula del importe con `cantidad` y `precio_unitario`, y arrástrala hasta `H11`.
2. En `H12`, suma `H2:H11`.
3. Anota en `234_referencias.md` el total y si coincide con los 1,010.00 de la caja.

**Paso 2. Importe con IVA (el error y su corrección).**
1. En `I2` escribe `importe × (1 + tasa)` usando `L2` **sin `$`** y arrástrala hasta `I11`. Suma en `I12`.
2. Anota en `234_referencias.md`:
   - qué fórmula quedó en `I3`, usando `FORMULATEXT`;
   - qué total dio `I12`.
3. Corrige la fórmula fijando la tasa, vuelve a arrastrarla y anota el nuevo total.

**Paso 3. Participación de cada línea en el total.**
1. En `J2` calcula qué parte del total representa la línea: el importe de esa fila entre el total de `H12`. Arrástrala hasta `J11` y dale formato de porcentaje.
2. Suma en `J12`.
3. **Muestra de comprobación:** elige dos líneas y anota en `234_referencias.md` su fórmula, con `FORMULATEXT`, y su resultado.

**Criterios de comprobación:**
- `H12` = 1,010.00 e `I12` = 1,171.60;
- `J12` = 100 %;
- en tus dos líneas de muestra, la referencia a la fila cambia y la referencia al total o a la tasa no cambia;
- `234_caja_semana.xlsx` queda sin cambios.

## Preguntas de comprensión (una o dos frases)

1. En el paso 2, la fórmula sin `$` no dio ningún error. ¿Por qué el total salió así, y cómo lo detectaste?
2. En la participación, ¿qué parte de la fórmula debe ser relativa y cuál absoluta? ¿Qué habría pasado si el total también fuera relativo?
3. ¿Cómo ayuda un total de control, como los 1,010.00 de la caja, a encontrar errores de referencia que no se ven a simple vista?

**Lo que repasas:**
- totales de control (230 y 233);
- tipos de dato (233): la tasa y los importes deben ser números;
- el denominador de un porcentaje (211 y 232).
