- Paso 2
    - Ruta antes: = Csv.Document(File.Contents("<carpeta_del_proyecto>\Aprendizaje\Python\Unidad 10\239_caja_norte.csv"),[Delimiter=",", Columns=6, Encoding=65001, QuoteStyle=QuoteStyle.None])
    - Ruta después: = Csv.Document(File.Contents(carpeta_datos & "caja_norte.csv"),[Delimiter=",", Columns=6, Encoding=65001, QuoteStyle=QuoteStyle.None])

- Paso 3
    - Fila totales de  la semana 2: 6
    - Importe total de la semana 2: 860
    - Sí coinciden los valores con la caja.
    - Sólo edité un parámetro para cambiar de semana. 
        - Inicio -> Transformar Datos -> Editar Parámetros -> <carpeta_del_proyecto>\Aprendizaje\Python\Unidad 10\240_semana2\
