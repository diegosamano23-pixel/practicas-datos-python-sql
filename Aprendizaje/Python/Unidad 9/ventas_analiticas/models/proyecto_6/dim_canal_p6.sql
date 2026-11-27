{{ config(materialized='table' )}}

SELECT DISTINCT canal FROM {{ ref('stg_p6_pedidos') }}