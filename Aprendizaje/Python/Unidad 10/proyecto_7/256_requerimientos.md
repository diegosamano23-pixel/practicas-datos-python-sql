# PROYECTO 7 -- REQUERIMIENTOS: Papelería Tres Puntos

- Persona usuaria:
    - Nombre y rol: Laura, gerente de operaciones (ficticia).
    - Contexto de uso: Revisa el tablero los lunes en su laptop, en aproximadamente 5 minutos, antes de la junta con los encargados de las 3 sucursales (Centro, Norte y Sur) y el canal en línea.
    - Decisiones que toma: A qué sucursal enviar más inventario, y a su vez, si conviene invertir más en la venta en línea.

- Paso 1. Conocimiento de datos
    | Archivo        | Filas   | Valores nulos   | Grano                        |
    |:---------------|:--------|:----------------|:-----------------------------|
    | ventas.csv     | 13,619  | 0               | Una línea de ticket por fila |
    | productos.csv  | 17      | 0               | Un producto por fila         |
    | sucursales.csv | 3       | 0               | Una sucursal por fila        |

    - Periodo que cubren los datos: del 2025-12-01 al 2026-11-30
    - Canales distintos: ['En línea', 'Mostrador']
    - Categorías distintas: ['Arte', 'Escolar', 'Oficina', 'Servicios']
    - Datos que NO existen y Laura podría esperar:
        - Identificador de cliente (cliente_id): no hay forma de rastrear personas individuales ni frecuencia de compra por cliente.
        - Histórico previo a diciembre de 2025: no se cuenta con datos de años anteriores completos para comparar interanualmente.
        - Registro de incidencias o causas externas: no existen notas operativas (faltantes de inventario, promociones, cierres o fallas) que expliquen por sí solas por qué bajaron las ventas en junio.

- Paso 2. Peticiones, preguntas y fichas

    1. Ventas mensuales

        **Petición:**
        > Quiero saber cuánto vendemos cada mes y si vamos mejor que el año pasado.

        **Pregunta de negocio:**

        ¿Cuánto se vendió cada mes y cómo varía contra el mes anterior dentro del historial disponible?

        **¿Se responde con los datos?**

        En parte. Hay 12 meses (2025-12 a 2026-11), pero no existe un año anterior completo para comparar.

        **Propuesta:**

        Mostrar una serie mensual de Ventas y la variación contra el mes anterior, aclarando que el histórico inicia en diciembre de 2025.

        ---

    2. Rendimiento por sucursal

        **Petición:**
        > ¿Qué sucursal vende más, y cuál nos deja más ganancia?

        **Pregunta de negocio:**

        ¿Cuánto vende cada sucursal y cuánto Margen bruto deja, en pesos y en porcentaje?

        **¿Se responde con los datos?**

        Sí, entendiendo «ganancia» como **margen bruto** (ventas menos costo de catálogo). No es ganancia neta: los datos no incluyen renta, sueldos ni gastos de operación.

        **Propuesta:**

        Comparativa por sucursal con Ventas y Margen bruto en pesos, y Margen bruto % al lado. Se muestran las dos versiones porque dan respuestas distintas: en el año, Sur tiene el mayor margen % (39.17 %), pero el menor margen en pesos (201,285); Centro es la que más pesos deja (440,910).

        ---

    3. Crecimiento de ventas en línea

        **Petición:**
        > ¿Está creciendo la venta en línea?

        **Pregunta de negocio:**

        ¿Cómo evolucionan mensualmente las ventas y la Participación en línea % frente a Mostrador?

        **¿Se responde con los datos?**

        Sí.

        **Propuesta:**

        Evolución mensual y tarjeta de Participación en línea % para ver si gana peso frente a mostrador.

        ---

    4. Gasto por cliente

        **Petición:**
        > ¿Cuánto gasta cada cliente?

        **Pregunta de negocio:**

        ¿Cuál es el importe promedio por ticket único (Ticket promedio) en el periodo o corte elegido?

        **¿Se responde con los datos?**

        En parte. No existe identificador de cliente (`cliente_id`) en `ventas.csv`.

        **Propuesta:**

        Usar Ticket promedio (Ventas / tickets distintos) como métrica de gasto por transacción, dejando claro que no identifica personas.

        ---

    5. Caída de ventas en junio

        **Petición:**
        > ¿Por qué bajaron tanto las ventas en junio?

        **Pregunta de negocio:**

        ¿En qué sucursales, canales, categorías o volumen de tickets se concentró la caída de junio de 2026?

        **¿Se responde con los datos?**

        En parte. Los datos muestran dónde ocurrió la caída numérica, pero no la causa operativa.

        **Propuesta:**

        Permitir filtrar junio de 2026 para desglosar Ventas, Tickets y Margen bruto % por sucursal, canal y categoría sin inventar causas.

        ---

    6. Facilidad de consulta

        **Petición:**
        > No quiero andar buscando entre muchas páginas ni dando muchos clics.

        **Pregunta de negocio:**

        Restricción de diseño: presentación ejecutiva en una sola vista de lectura rápida (menos de 5 minutos).

        **¿Se responde con los datos?**

        Sí. Es una restricción de diseño.

        **Propuesta:**

        Diseñar una sola página con tarjetas KPI arriba, filtros visibles y visuales directos, sin navegación multipágina ni menús ocultos.
    
    - Preguntas de aclaración para Laura
        1. Comparación temporal: Como los datos disponibles abarcan exactamente 12 meses (2025-12-01 a 2026-11-30), ¿te resulta útil comparar cada mes contra el mes anterior (y revisar la tendencia de los 12 meses), o necesitas incorporar archivos históricos de 2024–2025 para medir variaciones interanuales?
        2. Gasto por cliente vs. por ticket: Al no existir un ID de cliente en el registro de ventas, ¿estás de acuerdo en medir el Ticket promedio por compra (ticket_id), o planean capturar un identificador de cliente en el punto de venta a futuro?

    - Respuestas de Laura (acuerdos con la usuaria, 2026-12-02)
        1. Le sirven la comparación contra el mes anterior y la tendencia de 12 meses. No hay archivos de 2024–2025 en este formato. La comparación interanual será posible a partir de diciembre de 2026, contra diciembre de 2025.
        2. Acepta medir el Ticket promedio. Por ahora no se capturarán datos del cliente en caja; quizá el próximo año, con una tarjeta de lealtad.
    
    - Fichas métricas
        1. Ventas
        | Campo               | Valor                                                                                                      |
        |:--------------------|:-----------------------------------------------------------------------------------------------------------|
        | Nombre              | Ventas                                                                                                     |
        | Pregunta            | 1, 2, 3 y 5                                                                                                |
        | Fórmula             | Suma de cantidad * precio_unitario. DAX: Ventas = SUMX(ventas, ventas[cantidad] * ventas[precio_unitario]) |
        | Grano de la fuente  | Una línea de ticket por fila en ventas.csv                                                                 |
        | Filtros por defecto | Todo el periodo disponible (2025-12-01 a 2026-11-30), modificable por Laura                                |
        | Unidad y formato    | Moneda, número entero con separador de miles ($#,##0)                                                      |
        | Fuente              | ventas.csv: cantidad, precio_unitario, fecha, sucursal_id, canal, producto_id                              |
        | Valor de control    | Noviembre de 2026: 220,162 (calculado con 256_control.py)                                                  |
        | Límites             | Solo cubre de dic-2025 a nov-2026; no incluye devoluciones separadas ni ventas fuera del registro          |

        2. Margen Bruto %
        | Campo               | Valor                                                                                                                                                   |
        |:--------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------|
        | Nombre              | Margen bruto %                                                                                                                                          |
        | Pregunta            | 2 y 5                                                                                                                                                   |
        | Fórmula             | (Ventas - Costo total) / Ventas. DAX: Margen bruto % = DIVIDE([Ventas] - SUMX(ventas, ventas[cantidad] * RELATED(productos[costo_unitario])), [Ventas]) |
        | Grano de la fuente  | Línea de ticket (ventas.csv) cruzada con catálogo (productos.csv) por producto_id                                                                       |
        | Filtros por defecto | Todo el periodo disponible (2025-12-01 a 2026-11-30), modificable por Laura                                                                             |
        | Unidad y formato    | Porcentaje con dos decimales (0.00%)                                                                                                                    |
        | Fuente              | ventas.csv (cantidad, producto_id) y productos.csv (producto_id, costo_unitario)                                                                        |
        | Valor de control    | Noviembre de 2026: 37.83% (calculado con 256_control.py)                                                                                                |
        | Límites             | Usa el costo_unitario vigente en el catálogo productos.csv, por lo que asume un costo fijo por producto y no costos variables por lote o fecha          |

        3. Ticket promedio
        | Campo               | Valor                                                                                                              |
        |:--------------------|:-------------------------------------------------------------------------------------------------------------------|
        | Nombre              | Ticket promedio                                                                                                    |
        | Pregunta            | 4                                                                                                                  |
        | Fórmula             | Ventas entre cantidad de tickets únicos. DAX: Ticket promedio = DIVIDE([Ventas], DISTINCTCOUNT(ventas[ticket_id])) |
        | Grano de la fuente  | Agregado desde líneas de ticket (ventas.csv) al nivel de ticket_id distinto                                        |
        | Filtros por defecto | Todo el periodo disponible (2025-12-01 a 2026-11-30), modificable por Laura                                        |
        | Unidad y formato    | Moneda con dos decimales ($#,##0.00)                                                                               |
        | Fuente              | ventas.csv: ticket_id, cantidad, precio_unitario, fecha                                                            |
        | Valor de control    | Noviembre de 2026: 333.07 sobre 661 tickets distintos (calculado con 256_control.py)                               |
        | Límites             | Mide el gasto promedio por ticket, no por cliente único, porque no existe cliente_id                               |

        4. Participación en línea %
        | Campo               | Valor                                                                                                                                               |
        |:--------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------|
        | Nombre              | Participación en línea %                                                                                                                            |
        | Pregunta            | 3                                                                                                                                                   |
        | Fórmula             | Ventas del canal "En línea" entre Ventas totales. DAX: Participación en línea % = DIVIDE(CALCULATE([Ventas], ventas[canal] = "En línea"), [Ventas]) |
        | Grano de la fuente  | Línea de ticket en ventas.csv filtrada por canal                                                                                                    |
        | Filtros por defecto | Todo el periodo disponible (2025-12-01 a 2026-11-30), modificable por Laura                                                                         |
        | Unidad y formato    | Porcentaje con dos decimales (0.00%)                                                                                                                |
        | Fuente              | ventas.csv: canal, cantidad, precio_unitario, fecha                                                                                                 |
        | Valor de control    | Noviembre de 2026: 20.00% (calculado con 256_control.py)                                                                                            |
        | Límites             | Si el segmentador de `Canal` afecta a la tarjeta, `CALCULATE([Ventas], ventas[canal] = "En línea")` reemplaza el filtro de canal en el numerador mientras el denominador `[Ventas]` conserva el filtro del segmentador; al elegir `Mostrador`, calcula `Venta en línea / Venta mostrador` (por ejemplo, `25.01 %` en noviembre), una cifra engañosa sin sentido de participación. En el boceto, la tarjeta de `Participación en línea %` no debe responder al segmentador de `Canal` (interacción desactivada desde el segmentador de `Canal`). |

        5. Margen bruto (pesos)
        | Campo               | Valor |
        |:--------------------|:------|
        | Nombre              | Margen bruto |
        | Pregunta            | 2 |
        | Fórmula             | Ventas menos costo total (cantidad × costo_unitario del catálogo). DAX: Margen bruto = [Ventas] - SUMX(ventas, ventas[cantidad] * RELATED(productos[costo_unitario])) |
        | Grano de la fuente  | Línea de ticket (ventas.csv) cruzada con catálogo (productos.csv) por producto_id |
        | Filtros por defecto | Todo el periodo disponible (2025-12-01 a 2026-11-30), modificable por Laura |
        | Unidad y formato    | Moneda, número entero con separador de miles ($#,##0) |
        | Fuente              | ventas.csv (cantidad, precio_unitario, producto_id) y productos.csv (producto_id, costo_unitario) |
        | Valor de control    | Noviembre de 2026: 83,287 (220,162 − 136,875 de costo). Por sucursal: Centro 34,170; Norte 32,001; Sur 17,116 |
        | Límites             | Es margen bruto, no ganancia neta: no descuenta renta, sueldos ni gastos de operación. Usa el costo de catálogo, igual que Margen bruto % |

- Paso 3. Boceto

    ```text
    +-----------------------------------------------------------------------------------+
    | PAPELERÍA TRES PUNTOS · Resumen Ejecutivo          Datos hasta: [MAX(fecha)]      |
    | Filtro fijo: Periodo cargado (2025-12-01 a 2026-11-30)                            |
    | Filtros movibles (Laura): [Mes]    [Sucursal]    [Canal]    [Categoría]           |
    +--------------------+--------------------+--------------------+--------------------+
    | [Ventas]           | [Margen bruto %]   | [Ticket promedio]  | [% Venta en línea] |
    |          (1, 2, 5) |             (2, 5) |                (4) |                (3) |
    +--------------------+--------------------+--------------------+--------------------+
    | Evolución mensual: Ventas y Participación en línea % por mes            (1, 3, 5) |
    +-----------------------------------------+-----------------------------------------+
    | Perspectiva 1: Por Sucursal             | Perspectiva 2: Por Categoría y Canal    |
    | Barras: Ventas y Margen bruto ($)       | Barras/Tabla: Ventas y Margen bruto %   |
    | Tabla: Margen bruto % por sucursal      |                                         |
    |                                  (2, 5) |                               (2, 3, 5) |
    +-----------------------------------------+-----------------------------------------+
    ```

    - La fecha de corte es la medida `Datos hasta = MAX(ventas[fecha])` (254), no una fecha escrita a mano.

    - Fuera de alcance:
        - Comparación interanual contra el año pasado: fuera de alcance porque el histórico disponible inicia el 2025-12-01 y no cubre un año anterior completo.
        - Gasto acumulado o recurrencia por cliente individual: fuera de alcance porque ventas.csv no contiene identificador de cliente (cliente_id).
        - Explicación causal externa de la caída de junio: fuera de alcance porque los datos no registran eventos operativos, inventario agotado ni factores externos; solo se mostrará en qué sucursales, canales o categorías bajó la venta.
- Nota de autoría (2026-12-02): correcciones hechas por el docente a petición de Diego, sobre su versión:
    - petición 2 restaurada con las palabras de Laura, pregunta y propuesta con margen en pesos y en %, y aclaración de margen bruto frente a ganancia neta;
    - ficha 5 (Margen bruto en pesos) y su línea en el boceto;
    - respuestas de Laura registradas como acuerdos;
    - «Parcialmente» → «En parte»; fila de Límites de la ficha 4 unida en una sola línea; boceto en bloque `text` y fecha de corte como `MAX(fecha)`.
