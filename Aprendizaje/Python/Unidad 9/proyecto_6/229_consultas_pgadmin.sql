-- 229
-- FASE A

    -- PASO 3

-- 1.
SELECT
    table_schema,
    table_name,
    ordinal_position,
    column_name,
    data_type,
    is_nullable,
    column_default
FROM information_schema.columns
WHERE table_schema = 'dbt_diego_dev'
  AND table_name = 'p6_pedidos'
ORDER BY ordinal_position;

SELECT
    table_schema,
    table_name,
    ordinal_position,
    column_name,
    data_type,
    is_nullable,
    column_default
FROM information_schema.columns
WHERE table_schema = 'dbt_diego_dev'
  AND table_name = 'p6_catalogo_productos'
ORDER BY ordinal_position;

-- 2. 
SELECT COUNT(*) AS filas, SUM(cantidad) AS cantidad, COUNT(DISTINCT fecha_lote) AS fecha_lote
FROM dbt_diego_dev.p6_pedidos;

-- Resultados: 5	11	1

-- 3.
SELECT COUNT(*) AS filas, COUNT(DISTINCT producto_id) AS productos, SUM(precio) AS total
FROM dbt_diego_dev.p6_catalogo_productos;

-- Resultados: 5	4	517.00

-- 4. 

-- ..\.venv_dbt\Scripts\dbt.exe seed --select p6_pedidos p6_catalogo_productos
-- Siguen siendo los mismos conteos



-- FASE B

    -- 1. 

SELECT 
  COUNT(*) AS filas,
  COUNT(DISTINCT producto_sk) AS producto_sk, 
  (SELECT COUNT(*) FROM dbt_diego_dev.dim_producto_p6 WHERE es_actual=true)
FROM dbt_diego_dev.dim_producto_p6;

    -- 2.
SELECT * FROM dbt_diego_dev.dim_producto_p6
WHERE producto_id = 'A1';

    -- 3.
SELECT 
  producto_id,
  COUNT(*) AS versiones_activas
FROM dbt_diego_dev.dim_producto_p6
WHERE DATE '2026-11-12' >= valido_desde
  AND DATE '2026-11-12' < valido_hasta
GROUP BY producto_id
HAVING COUNT(*) <> 1;

    --4. 
SELECT COUNT(*) FROM dbt_diego_dev.dim_canal_p6;
SELECT COUNT(*) FROM dbt_diego_dev.dim_fecha_p6;


-- FASE C

    -- PASO 2
    
        -- 1.
        SELECT COUNT(*) AS filas FROM dbt_diego_dev.stg_p6_pedidos; -- 5
        SELECT COUNT(*) AS filas FROM dbt_diego_dev.fct_ventas_p6; -- 5

        -- 2.
        SELECT COUNT(*) AS filas
        FROM dbt_diego_dev.fct_ventas_p6
        WHERE producto_sk IS NULL; -- 0

        -- 3. 
        SELECT SUM(cantidad) AS cantidad_total FROM dbt_diego_dev.stg_p6_pedidos; -- 11
        SELECT SUM(cantidad) AS cantidad_total FROM dbt_diego_dev.fct_ventas_p6; -- 11

        --4.
        SELECT SUM(importe_bruto) AS total_importe_bruto FROM dbt_diego_dev.fct_ventas_p6; --1657

    -- PASO 3 [PREGUNTAS]

        --a) Unidades por producto y por canal. 
        SELECT producto_id, canal, SUM(cantidad) FROM dbt_diego_dev.fct_ventas_p6
        GROUP BY producto_id, canal
        ORDER BY producto_id, canal;
        -- | producto_id   | canal     | sum   |
        -- |:--------------|:----------|:------|
        -- | A1            | web       | 3     |
        -- | B2            | web       | 1     |
        -- | C3            | sin_canal | 4     |
        -- | C4            | tienda    | 3     |

        --b) Ingreso bruto por día y por categoría. Une fct_ventas_p6 con dim_producto_p6 por producto_sk
        SELECT f.fecha, d.categoria, SUM(f.importe_bruto) AS ingreso_bruto
        FROM dbt_diego_dev.fct_ventas_p6 AS f
        INNER JOIN dbt_diego_dev.dim_producto_p6 AS d 
        ON f.producto_sk = d.producto_sk
        GROUP BY fecha, categoria
        ORDER BY fecha, categoria;
        -- | fecha      | categoria   | ingreso_bruto   |
        -- |:-----------|:------------|:----------------|
        -- | 2026-11-11 | Electrónica | 540.00          |
        -- | 2026-11-11 | Escritura   | 12.00           |
        -- | 2026-11-11 | Mochilas    | 1000.00         |
        -- | 2026-11-11 | Papelería   | 105.00          |

        SELECT f.fecha, d.categoria, SUM(f.importe_bruto) AS ingreso_bruto
        FROM dbt_diego_dev.fct_ventas_p6 AS f
        INNER JOIN dbt_diego_dev.dim_producto_p6 AS d 
        ON f.producto_id = d.producto_id
        GROUP BY fecha, categoria
        ORDER BY fecha, categoria;
        -- | fecha      | categoria   | ingreso_bruto   |
        -- |:-----------|:------------|:----------------|
        -- | 2026-11-11 | Electrónica | 540.00          |
        -- | 2026-11-11 | Escritura   | 12.00           |
        -- | 2026-11-11 | Mochilas    | 1000.00         |
        -- | 2026-11-11 | Papelería   | 210.00          |

        --c) Pedidos y ticket promedio por canal
        SELECT 
          canal, 
          SUM(importe_bruto) AS ingreso, 
          COUNT(DISTINCT (origen, pedido_id)) AS pedidos, 
          ROUND(SUM(importe_bruto) / COUNT(DISTINCT (origen, pedido_id)),2) AS ticket
        FROM dbt_diego_dev.fct_ventas_p6
        GROUP BY canal
        ORDER BY canal;
        -- | canal     | ingreso   | pedidos   | ticket   |
        -- |:----------|:----------|:----------|:---------|
        -- | sin_canal | 1000.00   | 1         | 1000.00  |
        -- | tienda    | 540.00    | 1         | 540.00   |
        -- | web       | 117.00    | 2         | 58.50    |

-- FASE D

    -- PASO 1
    SELECT 
      COUNT(*) AS filas, 
      SUM(cantidad) AS unidades, 
      COUNT(DISTINCT fecha_lote) AS fechas 
    FROM dbt_diego_dev.p6_pedidos;

    -- | filas   | unidades   | fechas   |
    -- |:--------|:-----------|:---------|
    -- | 9       | 20         | 2        |

    -- PASO 2
    SELECT 
      COUNT(*) AS filas,
      COUNT(*) FILTER (WHERE producto_sk IS NULL) AS producto_sk_nulo,
      SUM(cantidad) AS unidades,
      SUM(importe_bruto) AS ingreso
    FROM dbt_diego_dev.fct_ventas_p6;

    -- | filas   | producto_sk_nulo   | unidades   | ingreso   |
    -- |:--------|:-------------------|:-----------|:----------|
    -- | 9       | 0                  | 20         | 2017.00   |

    SELECT * FROM dbt_diego_dev.fct_ventas_p6
    WHERE producto_id = 'A1';
    -- | origen           | pedido_id   | producto_id   | producto_sk     | canal   | fecha      | cantidad   | precio_unitario   | importe_bruto   |
    -- |:-----------------|:------------|:--------------|:----------------|:--------|:-----------|:-----------|:------------------|:----------------|
    -- | archivo_sucursal | P202        | A1            | A1 | 2026-11-01 | web     | 2026-11-11 | 1          | 35.00             | 35.00           |
    -- | api_pedidos      | P101        | A1            | A1 | 2026-11-01 | web     | 2026-11-11 | 2          | 35.00             | 70.00           |
    -- | archivo_sucursal | P101        | A1            | A1 | 2026-11-12 | tienda  | 2026-11-12 | 1          | 40.00             | 40.00           |
    -- | api_pedidos      | P103        | A1            | A1 | 2026-11-12 | web     | 2026-11-12 | 2          | 40.00             | 80.00           |
  
  -- PASO 3: ..\.venv_dbt\Scripts\dbt.exe run --select +fct_ventas_p6 --full-refresh
    SELECT 
      COUNT(*) AS filas,
      COUNT(*) FILTER (WHERE producto_sk IS NULL) AS producto_sk_nulo,
      SUM(cantidad) AS unidades,
      SUM(importe_bruto) AS ingreso
    FROM dbt_diego_dev.fct_ventas_p6;

    -- | filas   | producto_sk_nulo   | unidades   | ingreso   |
    -- |:--------|:-------------------|:-----------|:----------|
    -- | 9       | 0                  | 20         | 2017.00   |

        --b) Ingreso bruto por día y por categoría. Une fct_ventas_p6 con dim_producto_p6 por producto_sk
        SELECT f.fecha, d.categoria, SUM(f.importe_bruto) AS ingreso_bruto
        FROM dbt_diego_dev.fct_ventas_p6 AS f
        INNER JOIN dbt_diego_dev.dim_producto_p6 AS d 
        ON f.producto_sk = d.producto_sk
        GROUP BY fecha, categoria
        ORDER BY fecha, categoria;
        -- | fecha      | categoria   | ingreso_bruto   |
        -- |:-----------|:------------|:----------------|
        -- | 2026-11-11 | Electrónica | 540.00          |
        -- | 2026-11-11 | Escritura   | 12.00           |
        -- | 2026-11-11 | Mochilas    | 1000.00         |
        -- | 2026-11-11 | Papelería   | 105.00          |
        -- | 2026-11-12 | Electrónica | 180.00          |
        -- | 2026-11-12 | Escritura   | 60.00           |
        -- | 2026-11-12 | Papelería   | 120.00          |

        SELECT f.fecha, d.categoria, SUM(f.importe_bruto) AS ingreso_bruto
        FROM dbt_diego_dev.fct_ventas_p6 AS f
        INNER JOIN dbt_diego_dev.dim_producto_p6 AS d 
        ON f.producto_id = d.producto_id
        GROUP BY fecha, categoria
        ORDER BY fecha, categoria;
        -- | fecha      | categoria   | ingreso_bruto   |
        -- |:-----------|:------------|:----------------|
        -- | 2026-11-11 | Electrónica | 540.00          |
        -- | 2026-11-11 | Escritura   | 12.00           |
        -- | 2026-11-11 | Mochilas    | 1000.00         |
        -- | 2026-11-11 | Papelería   | 210.00          |
        -- | 2026-11-12 | Electrónica | 180.00          |
        -- | 2026-11-12 | Escritura   | 60.00           |
        -- | 2026-11-12 | Papelería   | 240.00          |


        --c) Pedidos y ticket promedio por canal
        SELECT 
          canal, 
          SUM(importe_bruto) AS ingreso, 
          COUNT(DISTINCT (origen, pedido_id)) AS pedidos, 
          ROUND(SUM(importe_bruto) / COUNT(DISTINCT (origen, pedido_id)),2) AS ticket
        FROM dbt_diego_dev.fct_ventas_p6
        GROUP BY canal
        ORDER BY canal;
        -- | canal     | ingreso   | pedidos   | ticket   |
        -- |:----------|:----------|:----------|:---------|
        -- | sin_canal | 1000.00   | 1         | 1000.00  |
        -- | tienda    | 640.00    | 3         | 213.33   |
        -- | web       | 377.00    | 3         | 125.67   |





-- 230 PARTE B

    -- 1.
-- 00:49:56  Running with dbt=1.13.0-b1
-- 00:49:56  Registered adapter: postgres=1.11.0
-- 00:49:57  Found 16 models, 25 data tests, 3 seeds, 1 source, 478 macros
-- 00:49:57  
-- 00:49:57  Concurrency: 1 threads (target='dev')
-- 00:49:57  
-- 00:49:58  1 of 22 START sql table model dbt_diego_dev.dim_fecha_p6 ....................... [RUN]
-- 00:49:58  1 of 22 OK created sql table model dbt_diego_dev.dim_fecha_p6 .................. [SELECT 30 in 0.15s]
-- 00:49:58  2 of 22 START seed file dbt_diego_dev.p6_catalogo_productos .................... [RUN]
-- 00:49:58  2 of 22 OK loaded seed file dbt_diego_dev.p6_catalogo_productos ................ [INSERT 5 in 0.10s]
-- 00:49:58  3 of 22 START seed file dbt_diego_dev.p6_control_fuente ........................ [RUN]
-- 00:49:58  3 of 22 OK loaded seed file dbt_diego_dev.p6_control_fuente .................... [INSERT 4 in 0.08s]
-- 00:49:58  4 of 22 START seed file dbt_diego_dev.p6_pedidos ............................... [RUN]
-- 00:49:58  4 of 22 OK loaded seed file dbt_diego_dev.p6_pedidos ........................... [INSERT 9 in 0.07s]
-- 00:49:58  5 of 22 START test not_null_dim_fecha_p6_fecha ................................. [RUN]
-- 00:49:58  5 of 22 PASS not_null_dim_fecha_p6_fecha ....................................... [PASS in 0.18s]
-- 00:49:58  6 of 22 START test unique_dim_fecha_p6_fecha ................................... [RUN]
-- 00:49:59  6 of 22 PASS unique_dim_fecha_p6_fecha ......................................... [PASS in 0.06s]
-- 00:49:59  7 of 22 START sql view model dbt_diego_dev.stg_p6_catalogo ..................... [RUN]
-- 00:49:59  7 of 22 OK created sql view model dbt_diego_dev.stg_p6_catalogo ................ [CREATE VIEW in 0.08s]
-- 00:49:59  8 of 22 START sql view model dbt_diego_dev.stg_p6_pedidos ...................... [RUN]
-- 00:49:59  8 of 22 OK created sql view model dbt_diego_dev.stg_p6_pedidos ................. [CREATE VIEW in 0.07s]
-- 00:49:59  9 of 22 START sql table model dbt_diego_dev.dim_producto_p6 .................... [RUN]
-- 00:49:59  9 of 22 OK created sql table model dbt_diego_dev.dim_producto_p6 ............... [SELECT 5 in 0.22s]
-- 00:49:59  10 of 22 START sql table model dbt_diego_dev.dim_canal_p6 ...................... [RUN]
-- 00:49:59  10 of 22 OK created sql table model dbt_diego_dev.dim_canal_p6 ................. [SELECT 3 in 0.08s]
-- 00:49:59  11 of 22 START test not_null_dim_producto_p6_producto_sk ....................... [RUN]
-- 00:49:59  11 of 22 PASS not_null_dim_producto_p6_producto_sk ............................. [PASS in 0.05s]
-- 00:49:59  12 of 22 START test p6_vigencias_sin_traslape .................................. [RUN]
-- 00:49:59  12 of 22 PASS p6_vigencias_sin_traslape ........................................ [PASS in 0.05s]
-- 00:49:59  13 of 22 START test unique_dim_producto_p6_producto_sk ......................... [RUN]
-- 00:49:59  13 of 22 PASS unique_dim_producto_p6_producto_sk ............................... [PASS in 0.06s]
-- 00:49:59  14 of 22 START test not_null_dim_canal_p6_canal ................................ [RUN]
-- 00:49:59  14 of 22 PASS not_null_dim_canal_p6_canal ...................................... [PASS in 0.05s]
-- 00:49:59  15 of 22 START test unique_dim_canal_p6_canal .................................. [RUN]
-- 00:49:59  15 of 22 PASS unique_dim_canal_p6_canal ........................................ [PASS in 0.06s]
-- 00:49:59  16 of 22 START sql incremental model dbt_diego_dev.fct_ventas_p6 ............... [RUN]
-- 00:50:00  16 of 22 OK created sql incremental model dbt_diego_dev.fct_ventas_p6 .......... [INSERT 0 4 in 0.25s]
-- 00:50:00  17 of 22 START test not_null_fct_ventas_p6_producto_sk ......................... [RUN]
-- 00:50:00  17 of 22 PASS not_null_fct_ventas_p6_producto_sk ............................... [PASS in 0.06s]
-- 00:50:00  18 of 22 START test p6_conciliacion_fuente ..................................... [RUN]
-- 00:50:00  18 of 22 PASS p6_conciliacion_fuente ........................................... [PASS in 0.05s]
-- 00:50:00  19 of 22 START test p6_grano_unico ............................................. [RUN]
-- 00:50:00  19 of 22 PASS p6_grano_unico ................................................... [PASS in 0.05s]
-- 00:50:00  20 of 22 START test relationships_fct_ventas_p6_canal__canal__ref_dim_canal_p6_  [RUN]
-- 00:50:00  20 of 22 PASS relationships_fct_ventas_p6_canal__canal__ref_dim_canal_p6_ ...... [PASS in 0.06s]
-- 00:50:00  21 of 22 START test relationships_fct_ventas_p6_fecha__fecha__ref_dim_fecha_p6_  [RUN]
-- 00:50:00  21 of 22 PASS relationships_fct_ventas_p6_fecha__fecha__ref_dim_fecha_p6_ ...... [PASS in 0.06s]
-- 00:50:00  22 of 22 START test relationships_fct_ventas_p6_producto_sk__producto_sk__ref_dim_producto_p6_  [RUN]
-- 00:50:00  22 of 22 PASS relationships_fct_ventas_p6_producto_sk__producto_sk__ref_dim_producto_p6_  [PASS in 0.06s]
-- 00:50:00  
-- 00:50:00  Finished running 1 incremental model, 3 seeds, 3 table models, 13 data tests, 2 view models in 0 hours 0 minutes and 2.46 seconds (2.46s).
-- 00:50:00  
-- 00:50:00  Completed successfully
-- 00:50:00  
-- 00:50:00  Done. PASS=22 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=22


      -- 2. 
--       ..\.venv_dbt\Scripts\dbt.exe build --select p6_control_fuente p6_conciliacion_fuente
-- 00:50:58  Running with dbt=1.13.0-b1
-- 00:50:59  Registered adapter: postgres=1.11.0
-- 00:51:00  Found 16 models, 25 data tests, 3 seeds, 1 source, 478 macros
-- 00:51:00  
-- 00:51:00  Concurrency: 1 threads (target='dev')
-- 00:51:00  
-- 00:51:00  1 of 2 START seed file dbt_diego_dev.p6_control_fuente ......................... [RUN]
-- 00:51:01  1 of 2 OK loaded seed file dbt_diego_dev.p6_control_fuente ..................... [INSERT 4 in 0.24s]
-- 00:51:01  2 of 2 START test p6_conciliacion_fuente ....................................... [RUN]
-- 00:51:01  2 of 2 FAIL 1 p6_conciliacion_fuente ........................................... [FAIL 1 in 0.07s]
-- 00:51:01  
-- 00:51:01  Finished running 1 seed, 1 test in 0 hours 0 minutes and 0.73 seconds (0.73s).
-- 00:51:01  
-- 00:51:01  Completed with 1 error, 0 partial successes, and 0 warnings:
-- 00:51:01  
-- 00:51:01  [ERROR]: in test p6_conciliacion_fuente (tests\p6_conciliacion_fuente.sql)
-- 00:51:01    Got 1 result, configured to fail if != 0
-- 00:51:01  
-- 00:51:01    compiled code at target\compiled\ventas_analiticas\tests\p6_conciliacion_fuente.sql
-- 00:51:01  
-- 00:51:01  Done. PASS=1 WARN=0 ERROR=1 SKIP=0 NO-OP=0 REUSED=0 TOTAL=2

      -- 3.
--       py -S "..\proyecto_6\conciliar_fuente_230.py"
-- El lote 2026-11-11 tiene 5 filas
-- El lote 2026-11-12 tiene 4 filas

      -- 4.
-- ..\.venv_dbt\Scripts\dbt.exe build --select +path:models/proyecto_6 p6_control_fuente
-- 01:00:56  Running with dbt=1.13.0-b1
-- 01:00:57  Registered adapter: postgres=1.11.0
-- 01:01:02  Found 16 models, 25 data tests, 3 seeds, 1 source, 478 macros
-- 01:01:02  
-- 01:01:02  Concurrency: 1 threads (target='dev')
-- 01:01:02  
-- 01:01:03  1 of 22 START sql table model dbt_diego_dev.dim_fecha_p6 ....................... [RUN]
-- 01:01:04  1 of 22 OK created sql table model dbt_diego_dev.dim_fecha_p6 .................. [SELECT 30 in 0.60s]
-- 01:01:04  2 of 22 START seed file dbt_diego_dev.p6_catalogo_productos .................... [RUN]
-- 01:01:04  2 of 22 OK loaded seed file dbt_diego_dev.p6_catalogo_productos ................ [INSERT 5 in 0.43s]
-- 01:01:04  3 of 22 START seed file dbt_diego_dev.p6_control_fuente ........................ [RUN]
-- 01:01:05  3 of 22 OK loaded seed file dbt_diego_dev.p6_control_fuente .................... [INSERT 4 in 0.14s]
-- 01:01:05  4 of 22 START seed file dbt_diego_dev.p6_pedidos ............................... [RUN]
-- 01:01:05  4 of 22 OK loaded seed file dbt_diego_dev.p6_pedidos ........................... [INSERT 9 in 0.16s]
-- 01:01:05  5 of 22 START test not_null_dim_fecha_p6_fecha ................................. [RUN]
-- 01:01:05  5 of 22 PASS not_null_dim_fecha_p6_fecha ....................................... [PASS in 0.21s]
-- 01:01:05  6 of 22 START test unique_dim_fecha_p6_fecha ................................... [RUN]
-- 01:01:05  6 of 22 PASS unique_dim_fecha_p6_fecha ......................................... [PASS in 0.13s]
-- 01:01:05  7 of 22 START sql view model dbt_diego_dev.stg_p6_catalogo ..................... [RUN]
-- 01:01:05  7 of 22 OK created sql view model dbt_diego_dev.stg_p6_catalogo ................ [CREATE VIEW in 0.25s]
-- 01:01:05  8 of 22 START sql view model dbt_diego_dev.stg_p6_pedidos ...................... [RUN]
-- 01:01:06  8 of 22 OK created sql view model dbt_diego_dev.stg_p6_pedidos ................. [CREATE VIEW in 0.19s]
-- 01:01:06  9 of 22 START sql table model dbt_diego_dev.dim_producto_p6 .................... [RUN]
-- 01:01:06  9 of 22 OK created sql table model dbt_diego_dev.dim_producto_p6 ............... [SELECT 5 in 0.21s]
-- 01:01:06  10 of 22 START sql table model dbt_diego_dev.dim_canal_p6 ...................... [RUN]
-- 01:01:06  10 of 22 OK created sql table model dbt_diego_dev.dim_canal_p6 ................. [SELECT 3 in 0.19s]
-- 01:01:06  11 of 22 START test not_null_dim_producto_p6_producto_sk ....................... [RUN]
-- 01:01:06  11 of 22 PASS not_null_dim_producto_p6_producto_sk ............................. [PASS in 0.13s]
-- 01:01:06  12 of 22 START test p6_vigencias_sin_traslape .................................. [RUN]
-- 01:01:06  12 of 22 PASS p6_vigencias_sin_traslape ........................................ [PASS in 0.12s]
-- 01:01:06  13 of 22 START test unique_dim_producto_p6_producto_sk ......................... [RUN]
-- 01:01:06  13 of 22 PASS unique_dim_producto_p6_producto_sk ............................... [PASS in 0.14s]
-- 01:01:06  14 of 22 START test not_null_dim_canal_p6_canal ................................ [RUN]
-- 01:01:07  14 of 22 PASS not_null_dim_canal_p6_canal ...................................... [PASS in 0.13s]
-- 01:01:07  15 of 22 START test unique_dim_canal_p6_canal .................................. [RUN]
-- 01:01:07  15 of 22 PASS unique_dim_canal_p6_canal ........................................ [PASS in 0.15s]
-- 01:01:07  16 of 22 START sql incremental model dbt_diego_dev.fct_ventas_p6 ............... [RUN]
-- 01:01:07  16 of 22 OK created sql incremental model dbt_diego_dev.fct_ventas_p6 .......... [INSERT 0 4 in 0.58s]
-- 01:01:07  17 of 22 START test not_null_fct_ventas_p6_producto_sk ......................... [RUN]
-- 01:01:07  17 of 22 PASS not_null_fct_ventas_p6_producto_sk ............................... [PASS in 0.10s]
-- 01:01:07  18 of 22 START test p6_conciliacion_fuente ..................................... [RUN]
-- 01:01:07  18 of 22 PASS p6_conciliacion_fuente ........................................... [PASS in 0.09s]
-- 01:01:07  19 of 22 START test p6_grano_unico ............................................. [RUN]
-- 01:01:08  19 of 22 PASS p6_grano_unico ................................................... [PASS in 0.09s]
-- 01:01:08  20 of 22 START test relationships_fct_ventas_p6_canal__canal__ref_dim_canal_p6_  [RUN]
-- 01:01:08  20 of 22 PASS relationships_fct_ventas_p6_canal__canal__ref_dim_canal_p6_ ...... [PASS in 0.08s]
-- 01:01:08  21 of 22 START test relationships_fct_ventas_p6_fecha__fecha__ref_dim_fecha_p6_  [RUN]
-- 01:01:08  21 of 22 PASS relationships_fct_ventas_p6_fecha__fecha__ref_dim_fecha_p6_ ...... [PASS in 0.07s]
-- 01:01:08  22 of 22 START test relationships_fct_ventas_p6_producto_sk__producto_sk__ref_dim_producto_p6_  [RUN]
-- 01:01:08  22 of 22 PASS relationships_fct_ventas_p6_producto_sk__producto_sk__ref_dim_producto_p6_  [PASS in 0.07s]
-- 01:01:08  
-- 01:01:08  Finished running 1 incremental model, 3 seeds, 3 table models, 13 data tests, 2 view models in 0 hours 0 minutes and 5.38 seconds (5.38s).
-- 01:01:08  
-- 01:01:08  Completed successfully
-- 01:01:08  
-- 01:01:08  Done. PASS=22 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=22

    -- FASE C
-- py ..\proyecto_6\exportar_lote_229.py
-- El lote tiene 5 filas
-- El lote tiene 4 filas

-- py ..\proyecto_6\conciliar_fuente_230.py
-- El lote 2026-11-11 tiene 5 filas
-- El lote 2026-11-12 tiene 4 filas

-- ..\.venv_dbt\Scripts\dbt.exe build --select +path:models/proyecto_6 p6_control_fuente --full-refresh
-- 02:55:04  Running with dbt=1.13.0-b1
-- 02:55:04  Registered adapter: postgres=1.11.0
-- 02:55:05  Found 16 models, 25 data tests, 3 seeds, 1 source, 478 macros
-- 02:55:05  
-- 02:55:05  Concurrency: 1 threads (target='dev')
-- 02:55:05  
-- 02:55:05  1 of 22 START sql table model dbt_diego_dev.dim_fecha_p6 ....................... [RUN]
-- 02:55:06  1 of 22 OK created sql table model dbt_diego_dev.dim_fecha_p6 .................. [SELECT 30 in 0.18s]
-- 02:55:06  2 of 22 START seed file dbt_diego_dev.p6_catalogo_productos .................... [RUN]
-- 02:55:06  2 of 22 OK loaded seed file dbt_diego_dev.p6_catalogo_productos ................ [CREATE 5 in 0.12s]
-- 02:55:06  3 of 22 START seed file dbt_diego_dev.p6_control_fuente ........................ [RUN]
-- 02:55:06  3 of 22 OK loaded seed file dbt_diego_dev.p6_control_fuente .................... [CREATE 4 in 0.09s]
-- 02:55:06  4 of 22 START seed file dbt_diego_dev.p6_pedidos ............................... [RUN]
-- 02:55:06  4 of 22 OK loaded seed file dbt_diego_dev.p6_pedidos ........................... [CREATE 9 in 0.08s]
-- 02:55:06  5 of 22 START test not_null_dim_fecha_p6_fecha ................................. [RUN]
-- 02:55:06  5 of 22 PASS not_null_dim_fecha_p6_fecha ....................................... [PASS in 0.08s]
-- 02:55:06  6 of 22 START test unique_dim_fecha_p6_fecha ................................... [RUN]
-- 02:55:06  6 of 22 PASS unique_dim_fecha_p6_fecha ......................................... [PASS in 0.05s]
-- 02:55:06  7 of 22 START sql view model dbt_diego_dev.stg_p6_catalogo ..................... [RUN]
-- 02:55:06  7 of 22 OK created sql view model dbt_diego_dev.stg_p6_catalogo ................ [CREATE VIEW in 0.20s]
-- 02:55:06  8 of 22 START sql view model dbt_diego_dev.stg_p6_pedidos ...................... [RUN]
-- 02:55:06  8 of 22 OK created sql view model dbt_diego_dev.stg_p6_pedidos ................. [CREATE VIEW in 0.07s]
-- 02:55:06  9 of 22 START sql table model dbt_diego_dev.dim_producto_p6 .................... [RUN]
-- 02:55:06  9 of 22 OK created sql table model dbt_diego_dev.dim_producto_p6 ............... [SELECT 5 in 0.08s]
-- 02:55:06  10 of 22 START sql table model dbt_diego_dev.dim_canal_p6 ...................... [RUN]
-- 02:55:06  10 of 22 OK created sql table model dbt_diego_dev.dim_canal_p6 ................. [SELECT 3 in 0.08s]
-- 02:55:06  11 of 22 START test not_null_dim_producto_p6_producto_sk ....................... [RUN]
-- 02:55:07  11 of 22 PASS not_null_dim_producto_p6_producto_sk ............................. [PASS in 0.05s]
-- 02:55:07  12 of 22 START test p6_vigencias_sin_traslape .................................. [RUN]
-- 02:55:07  12 of 22 PASS p6_vigencias_sin_traslape ........................................ [PASS in 0.16s]
-- 02:55:07  13 of 22 START test unique_dim_producto_p6_producto_sk ......................... [RUN]
-- 02:55:07  13 of 22 PASS unique_dim_producto_p6_producto_sk ............................... [PASS in 0.05s]
-- 02:55:07  14 of 22 START test not_null_dim_canal_p6_canal ................................ [RUN]
-- 02:55:07  14 of 22 PASS not_null_dim_canal_p6_canal ...................................... [PASS in 0.20s]
-- 02:55:07  15 of 22 START test unique_dim_canal_p6_canal .................................. [RUN]
-- 02:55:07  15 of 22 PASS unique_dim_canal_p6_canal ........................................ [PASS in 0.07s]
-- 02:55:07  16 of 22 START sql incremental model dbt_diego_dev.fct_ventas_p6 ............... [RUN]
-- 02:55:07  16 of 22 OK created sql incremental model dbt_diego_dev.fct_ventas_p6 .......... [SELECT 9 in 0.13s]
-- 02:55:07  17 of 22 START test not_null_fct_ventas_p6_producto_sk ......................... [RUN]
-- 02:55:07  17 of 22 PASS not_null_fct_ventas_p6_producto_sk ............................... [PASS in 0.06s]
-- 02:55:07  18 of 22 START test p6_conciliacion_fuente ..................................... [RUN]
-- 02:55:07  18 of 22 PASS p6_conciliacion_fuente ........................................... [PASS in 0.05s]
-- 02:55:07  19 of 22 START test p6_grano_unico ............................................. [RUN]
-- 02:55:07  19 of 22 PASS p6_grano_unico ................................................... [PASS in 0.05s]
-- 02:55:07  20 of 22 START test relationships_fct_ventas_p6_canal__canal__ref_dim_canal_p6_  [RUN]
-- 02:55:07  20 of 22 PASS relationships_fct_ventas_p6_canal__canal__ref_dim_canal_p6_ ...... [PASS in 0.06s]
-- 02:55:07  21 of 22 START test relationships_fct_ventas_p6_fecha__fecha__ref_dim_fecha_p6_  [RUN]
-- 02:55:07  21 of 22 PASS relationships_fct_ventas_p6_fecha__fecha__ref_dim_fecha_p6_ ...... [PASS in 0.06s]
-- 02:55:07  22 of 22 START test relationships_fct_ventas_p6_producto_sk__producto_sk__ref_dim_producto_p6_  [RUN]
-- 02:55:08  22 of 22 PASS relationships_fct_ventas_p6_producto_sk__producto_sk__ref_dim_producto_p6_  [PASS in 0.06s]
-- 02:55:08  
-- 02:55:08  Finished running 1 incremental model, 3 seeds, 3 table models, 13 data tests, 2 view models in 0 hours 0 minutes and 2.59 seconds (2.59s).
-- 02:55:08  
-- 02:55:08  Completed successfully
-- 02:55:08  
-- 02:55:08  Done. PASS=22 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=22