# Ejercicio 211 · Parte A. Definir una métrica de ingresos

El ejercicio 211 del plan tiene dos ideas: **qué incluye una métrica** y **entre qué se divide** (denominadores). Se divide en dos partes, que cuentan como **un solo ejercicio**. Esta es la parte A.

## La idea (una sola)

Una **métrica** es un número que resume algo del negocio. El problema es que una palabra como «ingresos» puede significar cosas distintas. Por eso cada métrica necesita una **definición escrita**: qué incluye y qué no.

En esta tienda usaremos estas tres:

| Métrica | Fórmula | Qué responde |
| --- | --- | --- |
| **Venta bruta** | suma de `bruto` | ¿Cuánto valían los productos a precio de lista? |
| **Venta neta** | venta bruta − descuentos | ¿Cuánto vendió la tienda después de descuentos? |
| **Total cobrado** | venta neta + impuesto + envío | ¿Cuánto pagaron los clientes? |

- **Ejemplo aplicado:** un producto de 200 con 20 de descuento, 28.80 de impuesto y 50 de envío da venta bruta 200, venta neta 180 y total cobrado 258.80.
- **Por qué se usa en equipos reales:** si ventas y finanzas usan fórmulas distintas con el mismo nombre, sus reportes no coinciden aunque las dos consultas estén bien escritas.

Estas definiciones son las de **este ejercicio**. Otra empresa puede definirlas de otra forma; lo importante es que estén escritas.

## Vocabulario nuevo: ficha de métrica

Es la definición escrita de una métrica. Aquí tendrá 4 datos: **pregunta**, **fórmula**, **incluye / no incluye** y **grano** de la tabla de la que sale.

## Sintaxis

No hay instrucciones nuevas. Combinas `SUM` con sumas y restas:

```sql
SUM(columna_a) - SUM(columna_b)
```

## Ejemplo ejecutable

Un hotel, con una fila por reserva. Ejecútalo en una pestaña nueva.

```sql
CREATE TEMP TABLE reservas_demo (
    reserva_id INTEGER PRIMARY KEY,
    tarifa NUMERIC(10, 2) NOT NULL,
    descuento NUMERIC(10, 2) NOT NULL,
    impuesto NUMERIC(10, 2) NOT NULL,
    limpieza NUMERIC(10, 2) NOT NULL
);

INSERT INTO reservas_demo (reserva_id, tarifa, descuento, impuesto, limpieza)
VALUES
    (1, 1000.00, 100.00, 144.00, 50.00),
    (2, 500.00, 0.00, 80.00, 50.00);

-- Métrica: hospedaje neto
-- Pregunta: ¿cuánto vendió el hotel por hospedaje después de descuentos?
-- Fórmula: SUM(tarifa) - SUM(descuento)
-- Incluye: tarifa y descuentos. No incluye: impuesto ni limpieza.
-- Grano: una fila por reserva.
SELECT
    SUM(tarifa) AS hospedaje_bruto,
    SUM(tarifa) - SUM(descuento) AS hospedaje_neto,
    SUM(tarifa) - SUM(descuento) + SUM(impuesto) + SUM(limpieza) AS total_cobrado
FROM reservas_demo;
```

Resultado: `1500.00 | 1400.00 | 1724.00`. Las tres cifras son correctas, pero responden preguntas distintas.

## Tu práctica (3 pasos)

Guarda el script como `211a_definir_ingresos.sql` en la carpeta `Unidad 9`.

**Paso 1. Tabla y cifras de control.** Crea `pedidos_211` con una fila por pedido: `pedido_id` como clave primaria, `cliente`, y los cuatro importes como `NUMERIC(10, 2)`.

| pedido_id | cliente | bruto | descuento | impuesto | envio |
| ---: | --- | ---: | ---: | ---: | ---: |
| 801 | Ana | 200.00 | 20.00 | 28.80 | 50.00 |
| 802 | Luis | 500.00 | 0.00 | 80.00 | 0.00 |
| 803 | Ana | 100.00 | 10.00 | 14.40 | 50.00 |
| 804 | Eva | 300.00 | 30.00 | 43.20 | 50.00 |

Calcula el número de filas y la suma de cada importe. Esperado: **4 filas | 1100.00 | 60.00 | 166.40 | 150.00**.

**Paso 2. Las tres métricas.** En una sola consulta, calcula venta bruta, venta neta y total cobrado. Esperado: **1100.00 | 1040.00 | 1356.40**.

**Paso 3. Las fichas.** Arriba de la consulta del paso 2, escribe en comentarios la ficha de **venta neta** y la de **total cobrado**, con sus 4 datos, como en el ejemplo.

## Preguntas de comprensión

1. El gerente reporta «ingresos: 1356.40» y contabilidad «ingresos: 1040.00», con los mismos pedidos. ¿Alguno calculó mal? ¿Cómo evitarías la confusión?
2. ¿Qué conceptos explican la diferencia entre venta neta y total cobrado, y cuánto suman?
3. Si unieras `pedidos_211` con una tabla de líneas, con varias líneas por pedido, y después calcularas el total cobrado, ¿qué pasaría y cómo lo evitarías?

**Lo que repasas:** granularidad (205), medidas aditivas (206), conciliación de cifras (206) y fanout (210).

---

# Ejercicio 211 · Parte B. Denominadores

La parte A quedó corregida y revisada. Esta parte cierra el ejercicio 211.

## La idea (una sola)

Un promedio es una división. El **denominador** es entre qué divides, y decide qué pregunta respondes. Con la misma venta puedes calcular dos métricas distintas:

| Métrica | Fórmula | Qué responde |
| --- | --- | --- |
| **Ticket promedio** | venta neta ÷ número de **pedidos** | ¿Cuánto vale un pedido típico? |
| **Venta por cliente** | venta neta ÷ número de **clientes distintos** | ¿Cuánto compra en promedio cada cliente? |

- **Ejemplo aplicado:** si un cliente hace 2 pedidos de 100, el ticket promedio es 100 y la venta por cliente es 200.
- **Por qué se usa en equipos reales:** «promedio de ventas» sin decir entre qué se dividió puede interpretarse de las dos formas. Por eso la ficha de un promedio también lleva su **denominador**.

## Sintaxis (repaso)

```sql
COUNT(*)                  -- filas: aquí, pedidos
COUNT(DISTINCT columna)   -- valores distintos: aquí, clientes
ROUND(a / b, 2)           -- división redondeada a 2 decimales
```

`SUM` de una columna `NUMERIC` sigue siendo `NUMERIC`, así que aquí la división no se trunca como con enteros (206).

## Ejemplo ejecutable

La tienda de un gimnasio, con una fila por compra. Ejecútalo en una pestaña nueva.

```sql
CREATE TEMP TABLE compras_demo (
    compra_id INTEGER PRIMARY KEY,
    socio TEXT NOT NULL,
    monto NUMERIC(10, 2) NOT NULL
);

INSERT INTO compras_demo (compra_id, socio, monto)
VALUES (1, 'Ana', 60.00), (2, 'Ana', 30.00), (3, 'Ana', 30.00), (4, 'Luis', 100.00);

-- Métrica: gasto por compra
-- Pregunta: ¿cuánto vale una compra típica?
-- Fórmula: SUM(monto) / COUNT(*)
-- Incluye: monto. No incluye: otros cargos.
-- Grano: una fila por compra.
-- Denominador: compras.
SELECT
    SUM(monto) AS total,
    COUNT(*) AS compras,
    COUNT(DISTINCT socio) AS socios,
    ROUND(SUM(monto) / COUNT(*), 2) AS gasto_por_compra,
    ROUND(SUM(monto) / COUNT(DISTINCT socio), 2) AS gasto_por_socio
FROM compras_demo;
```

Resultado: `220.00 | 4 | 2 | 55.00 | 110.00`. El total es el mismo; lo que cambia es entre qué se divide.

## Tu práctica (3 pasos)

Guarda el script como `211b_denominadores.sql` en la carpeta `Unidad 9`.

**Paso 1. Datos y control.** Copia el `CREATE` y el `INSERT` de `pedidos_211` de tu parte A. Calcula en una consulta la venta neta, el número de pedidos y el número de clientes distintos. Esperado: **1040.00 | 4 | 3**.

**Paso 2. Dos denominadores.** En una consulta, calcula el ticket promedio y la venta por cliente, con 2 decimales. Esperado: **260.00 | 346.67**. Arriba, escribe la ficha de **ticket promedio** con sus 4 datos y además su **denominador**.

**Paso 3. Ticket por cliente.** Agrupa por `cliente` y muestra sus pedidos, su venta neta y su ticket promedio. Esperado:

| cliente | pedidos | venta_neta | ticket |
| --- | ---: | ---: | ---: |
| Ana | 2 | 270.00 | 135.00 |
| Eva | 1 | 270.00 | 270.00 |
| Luis | 1 | 500.00 | 500.00 |

## Preguntas de comprensión

1. ¿Por qué 260.00 y 346.67 son distintos si salen de la misma venta neta?
2. El promedio de los tres tickets del paso 3 es 301.67, pero el ticket promedio real es 260.00. ¿Por qué no coinciden? Pista: ¿cuántos pedidos hay detrás de cada ticket?
3. Si en la venta por cliente usaras `COUNT(cliente)` en lugar de `COUNT(DISTINCT cliente)`, ¿qué resultado saldría y por qué?

**Lo que repasas:** `COUNT(DISTINCT …)`, medidas no aditivas y `ROUND` (206), `GROUP BY` y la ficha de métrica (211A).
