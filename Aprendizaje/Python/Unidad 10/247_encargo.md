# Ejercicio 247. Razones y DIVIDE

En el 232 definiste KPI con **meta**. Ahora la gerente te da las metas de venta por canal y quiere el **% de cumplimiento**. Es una razón: ventas / meta. Una razón tiene dos riesgos que ya conoces de otros ejercicios: dividir entre cero y usar un denominador que no corresponde al numerador.

## La idea (una sola)

Una razón está bien hecha cuando cumple dos cosas:

1. **Cero controlado.** Si el denominador es 0 o está vacío, la medida no muestra «Infinito» ni un error. Queda en blanco o muestra un valor que se decidió a propósito.
2. **Denominador correcto.** El numerador y el denominador hablan **de las mismas filas**. Si un canal no tiene meta, sus ventas no deben entrar en el numerador del cumplimiento total.

| Fórmula | Si la meta es 0 | Se usa para |
| --- | --- | --- |
| `[Ventas] / [Meta]` | «Infinito» | Nada: no se publica |
| `DIVIDE([Ventas], [Meta])` | En blanco | Razones en tableros |
| `DIVIDE([Ventas], [Meta], 0)` | 0 | Solo si 0 tiene sentido para el negocio |

**Por qué importa en equipos reales:** un «Infinito» en un tablero hace dudar de todas las cifras. Un total que mezcla canales con y sin meta da un cumplimiento inflado que nadie detecta. Es el mismo problema de denominador que viste en el 211, el 228 y el 232.

**Términos nuevos:**
- **Razón:** una medida que divide dos cantidades, como un ticket promedio, un % de cumplimiento o un margen.
- **`DIVIDE`:** función DAX que divide y, si el denominador es 0 o está en blanco, devuelve en blanco o el valor alternativo que le indiques.
- **% de cumplimiento:** ventas / meta. 100 % significa que se alcanzó la meta exactamente.

## Sintaxis DAX nueva

```text
% cumplimiento = DIVIDE([Ventas], [Meta])
% cumplimiento (con 0) = DIVIDE([Ventas], [Meta], 0)
Ventas con meta = CALCULATE([Ventas], dim_canal_p6[meta_ventas] > 0)
```

- `DIVIDE(numerador, denominador)` devuelve en blanco si el denominador es 0 o está vacío.
- El tercer argumento, opcional, es el valor que devuelve en ese caso.
- `CALCULATE([Ventas], columna > 0)` agrega un filtro sobre **otra** columna, `meta_ventas`. Es la forma de «sumar solo donde hay meta» que viste en el 246.

## Ejemplo (otros datos)

Una biblioteca tiene metas de préstamos por sucursal. Norte todavía no tiene meta: está en 0. Usa [`247_ej_sucursales.csv`](247_ej_sucursales.csv), en `Unidad 10/`. No se entrega.

```text
sucursal,prestamos,meta
centro,30,25
norte,12,0
sur,18,20
```

1. Carga el archivo y renombra la tabla a `sucursales`. Crea estas medidas:

   ```text
   Préstamos = SUM(sucursales[prestamos])
   Meta = SUM(sucursales[meta])
   % con barra = [Préstamos] / [Meta]
   % con DIVIDE = DIVIDE([Préstamos], [Meta])
   Préstamos con meta = CALCULATE([Préstamos], sucursales[meta] > 0)
   % correcto = DIVIDE([Préstamos con meta], [Meta])
   ```

2. A las tres medidas `%`, dales formato de porcentaje. Crea una **Tabla** con `sucursal` y todas las medidas:

   | sucursal | Préstamos | Meta | % con barra | % con DIVIDE | % correcto |
   | --- | --- | --- | --- | --- | --- |
   | centro | 30 | 25 | 120.00 % | 120.00 % | 120.00 % |
   | norte | 12 | 0 | Infinito | *(en blanco)* | *(en blanco)* |
   | sur | 18 | 20 | 90.00 % | 90.00 % | 90.00 % |
   | **Total** | **60** | **45** | **133.33 %** | **133.33 %** | **106.67 %** |

3. Léelo:
   - `% con barra` muestra «Infinito» en norte.
   - `DIVIDE` lo controla, pero su total sigue en 133.33 %: suma los 12 préstamos de norte, que no tiene meta, contra una meta que no los incluye.
   - `% correcto` solo suma préstamos donde hay meta: 48 / 45 = 106.67 %.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Metas por canal (preparadas por el docente, **no se modifican**) | `Unidad 10/` | `247_metas.csv` |
| Tu informe | `Unidad 10/` | `247_razones_p6.pbix` |
| Tus notas | `Unidad 10/` | `247_razones.md` |

La gerente fijó estas metas para el periodo: `tienda` 800, `web` 300. Para `sin_canal` todavía no hay meta y está en 0.

Abre tu `246_calculate_p6.pbix` y guárdalo de inmediato como `247_razones_p6.pbix`. Trabaja solo en la copia, sin segmentaciones seleccionadas.

**Paso 1. Lleva la meta al modelo.**
1. En Power Query, carga `247_metas.csv`.
2. En la consulta `dim_canal_p6`, **combina** con `247_metas` por `canal` (Externa izquierda) y expande solo `meta_ventas`. Revisa que sea **Número entero**. Es lo mismo que hiciste en el 239.
   - Como combinas dos orígenes distintos (PostgreSQL y un CSV), Power BI puede pedirte los **niveles de privacidad**. Elige **Organizativo** para los dos. Los dos son tuyos y están en tu computadora.
3. En `247_metas`, haz clic derecho y quita la marca de **Habilitar carga**, para que no aparezca como otra tabla del modelo. **Cerrar y aplicar.**
4. Crea la medida `Meta = SUM(dim_canal_p6[meta_ventas])`.

**Paso 2. La razón con barra y con DIVIDE.**
1. Crea `% cumplimiento (barra) = [Ventas] / [Meta]` y `% cumplimiento = DIVIDE([Ventas], [Meta])`, con formato de porcentaje.
2. Crea una **Tabla** con `canal`, `Ventas`, `Meta` y las dos medidas. Anótala en `247_razones.md` con el total.

**Paso 3. El denominador correcto.**
1. Crea `Ventas con meta` y `% cumplimiento real = DIVIDE([Ventas con meta], [Meta])`. Agrégalas a la tabla.
2. Anota la tabla completa y explica en dos frases por qué el total de `% cumplimiento` y el de `% cumplimiento real` son distintos, y cuál le darías a la gerente.
3. Guarda el informe.

**Criterios de comprobación:**
- `Meta` = 800 y 300, con un total de 1,100;
- `% cumplimiento (barra)` muestra «Infinito» en `sin_canal`, y `% cumplimiento` queda en blanco ahí;
- `tienda` 80.00 % y `web` 125.67 %, en las dos versiones con `DIVIDE`;
- total de `% cumplimiento` = 183.36 % y total de `% cumplimiento real` = 92.45 %;
- `247_metas.csv` sigue sin cambios y no aparece como tabla en el modelo.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué `% cumplimiento (barra)` muestra «Infinito» en `sin_canal`, y qué hace `DIVIDE` distinto?
2. ¿Por qué el total de `% cumplimiento` (183.36 %) engaña? Explícalo con las cifras de `sin_canal`.
3. ¿Cuándo usarías el tercer argumento de `DIVIDE` para mostrar 0 en lugar de dejarlo en blanco? Da un ejemplo en el que el 0 sí tenga sentido.

**Lo que repasas:**
- KPI con meta (232);
- denominadores de una métrica (211, 228 y 232);
- combinar consultas en Power Query (239);
- `CALCULATE` agregando un filtro sobre otra columna (246).
