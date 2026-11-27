{{ config(
    materialized = 'incremental',
    unique_key = 'fila_id',
    incremental_strategy = 'delete+insert'  
) }}

SELECT * FROM {{ ref('fct_ventas_219') }}

{% if is_incremental() %}
    {% if var('reproceso_desde', none) %}
WHERE fecha >= '{{ var('reproceso_desde') }}'
    {% else %}
WHERE fecha >= (SELECT MAX(fecha) FROM {{ this }})
    {% endif %}
{% endif %}