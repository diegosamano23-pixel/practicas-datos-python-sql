- Paso 1.
    - Tipo de datos que se le asignó a cada columna en 'Tipo Cambiado"
        - folio: texto
        - fecha: fecha
        - sucursal: texto
        - producto_id: numero
        - cantidad: numero
        - importe: texto
    - producto_id se ve como si fueran números como cantidades.
    - sucursal marca que tiene 7 valores distintos 

- Paso 2.
    - Al intentar cambiar importe a tipo decimal, muestra un porcentaje de error del 100%.

- Paso 3.
    - Pasos aplicados en orden.
        - Origen. Toma todo lo que contiene el documento .csv y toma las columnas por su separación de comas.
        - Encabezados promovidos. Toma la primera fila como los encabezados.
        - Tipo cambiado. Asigna automáticamente el tipo de dato por columna. (Aquí nosotros pasamos producto_id a texto, para conservar los 0 del inicio)
        - Texto recortado. Limpia los espacios al inicio y final de los valores de sucursal.
        - Texto en minúsculas. Pasa todos los textos a minúsculas en los valores de sucursal.
        - Valor reemplazado. Reemplazamos ' MXN' por un vacío, de la columna importe. 
        - Tipo cambiado1. Aquí se cambió el tipo de la columna importe a decimal. 
    - Valores distintos de sucrusal.
        - Antes: 7
        - Después: 2
    - Total de la tarjeta: 1.01 mil
    - El archivo 238_caja_sucia.csv sigue sin cambios, los cambios se aplicaron para los datos cargados en Power BI.

    