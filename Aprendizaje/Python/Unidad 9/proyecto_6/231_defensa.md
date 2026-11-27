# Defensa del ejercicio 231

## Parte A

1. **Síntoma:** El ingreso de `Bebidas` estaba inflado al doble: salía `180.00` el `2026-12-02` cuando debía ser `90.00`, y `272.00` el `2026-12-03` cuando debía ser `136.00` (en total daba `701.00` en lugar de `475.00`).
2. **Evidencia:** Antes del join había `8` líneas de venta en `d231_fct_ventas` con un importe total de `475.00`, pero al unir por `producto_id` el resultado subió a `12` filas y `701.00`.
3. **Causa:** El join se hizo por `producto_id` en lugar de la clave subrogada, y como el producto `CAF` (Café americano) tiene dos versiones en `d231_dim_menu` (`CAF | 2026-12-01` y `CAF | 2026-12-03`), sus `4` ventas se duplicaron a `8` (*fanout*).
4. **Corrección:** Cambié la condición del join a `ON f.producto_sk = d.producto_sk` para cruzar cada venta únicamente con la versión de precio vigente que le corresponde, manteniendo las `8` filas originales y el ingreso real de `475.00`.
5. **Prevención:** En mi Proyecto 6 lo habría detectado la prueba singular `p6_grano_unico` si el error hubiera ocurrido al construir la tabla de hechos (porque fallaría al repetirse la clave del grano), o `p6_conciliacion_fuente`, que al comparar contra el control de la fuente marcaría que hay más filas de las esperadas.


## Parte B

## Ficha de métrica: Ticket promedio

* **Pregunta:** ¿Cuál es el ticket promedio de compra por sucursal y en el total de la cafetería?
* **Fórmula:** `SUM(importe) / COUNT(DISTINCT (sucursal, ticket_id))`
* **Incluye:** Todas las líneas de venta registradas en `d231_fct_ventas` de todas las sucursales (`centro` y `norte`) y todos los productos del menú.
* **No incluye:** Tickets cancelados o sin líneas de venta registradas en el hecho; tampoco promedia importes por línea individual (`AVG(importe)`).
* **Grano:** Un ticket único identificado por la clave compuesta `(sucursal, ticket_id)` (aunque la tabla de hechos tiene grano de línea de producto por ticket).
* **Denominador:** `COUNT(DISTINCT (sucursal, ticket_id))` (o una clave única por sucursal y ticket), ya que cada sucursal reinicia su numeración de `ticket_id` (`T1`, `T2`, `T3`).
---

### Consultas corregidas y resultados

**Reporte 1: por sucursal**

```sql
SELECT
    sucursal,
    COUNT(DISTINCT ticket_id) AS tickets,
    ROUND(SUM(importe) / COUNT(DISTINCT ticket_id), 2) AS ticket_promedio
FROM dbt_diego_dev.d231_fct_ventas
GROUP BY sucursal
ORDER BY sucursal;
```
| sucursal   | tickets   | ticket_promedio   |
|:-----------|:----------|:------------------|
| centro     | 2         | 108.00            |
| norte      | 3         | 86.33             |

**Reporte 2: total de la cafetería**

```sql
SELECT
    COUNT(DISTINCT (sucursal, ticket_id)) AS tickets,
    ROUND(SUM(importe) / COUNT(DISTINCT (sucursal, ticket_id)), 2) AS ticket_promedio
FROM dbt_diego_dev.d231_fct_ventas;
```
| tickets   | ticket_promedio   |
|:----------|:------------------|
| 5         | 95.00             |

## Defensa (Ticket promedio)

1. **Síntoma:** Los dos reportes daban tickets promedio falsos: en el reporte por sucursal salía `54.00` en `centro` y `64.75` en `norte` cuando debían ser `108.00` y `86.33`, y en el total de la cafetería salía `3` tickets y `158.33` de promedio cuando debía ser `5` tickets y `95.00`.
2. **Evidencia:** En `d231_fct_ventas` hay `8` líneas de venta que suman `475.00` repartidas en `2` tickets en `centro` (`216.00`) y `3` tickets en `norte` (`259.00`), pero `AVG(importe)` promedió las `4` líneas de cada sucursal en lugar de los tickets, y `COUNT(DISTINCT ticket_id)` juntó `T1` y `T2` de ambas sucursales en solo `3` tickets.
3. **Causa:** Hay dos errores de grano: usar `AVG(importe)` sobre una tabla cuyo grano es línea de producto (promediando líneas en vez de tickets) y contar `DISTINCT ticket_id` sin incluir `sucursal`, ignorando que cada sucursal reinicia su numeración de tickets (`T1`, `T2`, `T3`).
4. **Corrección:** Se definió la ficha de métrica con grano `(sucursal, ticket_id)` y se reescribieron ambas consultas dividiendo `SUM(importe)` entre `COUNT(DISTINCT ticket_id)` agrupado por `sucursal` en el primer reporte, y entre `COUNT(DISTINCT (sucursal, ticket_id))` en el total, obteniendo `108.00`, `86.33` y `95.00`.
5. **Prevención:** En mi Proyecto 6 (ejercicios 228 y 229) se evitó desde el diseño al definir en la Ficha C que la clave única del pedido incluye la fuente (`COUNT(DISTINCT (origen, pedido_id))`) y al incluir `origen` en la clave primaria del grano de `fct_ventas_p6` (`(origen, pedido_id, producto_id)`), impidiendo que `P101` de `api_pedidos` y `P101` de `archivo_sucursal` se mezclaran como un solo pedido.