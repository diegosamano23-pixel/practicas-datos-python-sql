### Diagnostico de corridas con tabla de 200,000 filas

## SIN ÍNDICE
1. Primer corrida
- Seq Scan on ventas_226  (cost=0.00..3780.00 rows=400 width=14) (actual time=0.066..16.630 rows=400.00 loops=1)
- Rows Removed by Filter: 199600
- Execution Time: **16.669 ms**

2. Segunda corrida
- Seq Scan on ventas_226  (cost=0.00..3780.00 rows=400 width=14) (actual time=0.112..19.993 rows=400.00 loops=1)
- Rows Removed by Filter: 199600
- Execution Time: **20.040 ms**

3. Tercer corrida
- Seq Scan on ventas_226  (cost=0.00..3780.00 rows=400 width=14) (actual time=0.083..18.211 rows=400.00 loops=1)
- Rows Removed by Filter: 199600
- Execution Time: 18.251 ms


## CON ÍNDICE
1. Primer corrida
- Bitmap Index Scan on idx_ventas_226_producto  (cost=0.00..7.29 rows=399 width=0) (actual time=0.112..0.112 rows=400.00 loops=1)
- Execution Time: **1.933 ms**

2. Segunda corrida
- Bitmap Index Scan on idx_ventas_226_producto  (cost=0.00..7.29 rows=399 width=0) (actual time=0.075..0.075 rows=400.00 loops=1)
- Execution Time: **0.426 ms**

3. Tercer corrida
- Bitmap Index Scan on idx_ventas_226_producto  (cost=0.00..7.29 rows=399 width=0) (actual time=0.059..0.059 rows=400.00 loops=1)
- Execution Time: **0.379 ms**

## ESPACIO QUE OCUPA EL ÍNDICE

- 1352 kB

## CONCLUSIÓN
- Con el índice, el plan pasó de un Seq Scan (descartando 199,600 filas) a un Bitmap Index Scan sobre idx_ventas_226_producto. El tiempo promedio de ejecución bajó de 18.32 ms sin índice a 0.91 ms con índice (una reducción de unos 17.41 ms, cerca de 20 veces más rápido). Este beneficio tiene un costo en almacenamiento de 1352 kB para el índice.