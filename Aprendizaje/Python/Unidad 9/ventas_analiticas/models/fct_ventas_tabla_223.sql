{{ config(materialized = 'table') }}

SELECT * FROM {{ ref('fct_ventas_219') }}