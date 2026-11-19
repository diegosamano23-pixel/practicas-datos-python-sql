# Ejercicio 187. ETL y ELT

En los ejercicios anteriores extrajiste datos de una API, limpiaste y validaste filas, y practicaste cargas en PostgreSQL. **ETL** ordena esas etapas como extraer, transformar y cargar. **ELT** las ordena como extraer, cargar y transformar. En ELT, el destino recibe primero los datos brutos y la transformación se realiza allí para generar la salida de consumo. [AWS, diferencia entre ETL y ELT](https://aws.amazon.com/compare/the-difference-between-etl-and-elt/).

## Ejemplo

Una empresa recibe un CSV de envíos con minutos de entrega. Quiere una tabla que contenga envíos con tiempos válidos.

```mermaid
flowchart LR
    A["CSV de envíos"] --> B["ETL · Validar en Python"]
    B --> C["Cargar tabla de envíos"]
    A --> D["ELT · Cargar tabla bruta"]
    D --> E["Validar y transformar con SQL"]
    E --> F["Tabla de envíos"]
```

En ETL, Python comprueba los minutos y carga las filas válidas. En ELT, la plataforma de datos guarda primero el contenido bruto y SQL crea la tabla validada dentro del destino. Los rechazos pueden registrarse en cada ruta, junto al paso de validación. Para dibujar puedes usar flechas de texto o un bloque Mermaid. La actividad se entrega en Markdown y se puede leer sin instalar paquetes.

## Tu práctica

1. Crea `187_etl_elt.md` en Unidad 8. El caso es el pipeline de pedidos. La API entrega JSON anidado. El resultado final es una tabla de PostgreSQL con una fila por producto de cada pedido, cantidad entera positiva y el identificador y origen de cada fila.
2. Dibuja la ruta **ETL** con la API como fuente, Python para aplanar y validar, y PostgreSQL como destino de las filas válidas. Marca dónde conservarías los rechazos con su motivo, como en el 184.
3. Dibuja la ruta **ELT** para el mismo caso, suponiendo que PostgreSQL puede guardar también una tabla de datos brutos. Muestra dónde entra el JSON original, dónde se transforma con SQL y dónde quedan las filas válidas y los rechazos.
4. Para el caso actual, el equipo ya tiene sus validaciones en Python y PostgreSQL solo dispone de la tabla final. Elige qué ruta usarías hoy y justifica tu elección en tres a cinco líneas. Menciona qué tendría que cambiar en el destino para poder usar la otra ruta.

## Preguntas de comprensión

1. Si la API trae `cantidad = "2"` y tu regla exige un entero, ¿en qué paso y en qué lugar se detectaría en cada ruta?
2. Si ya cargaste el JSON bruto en PostgreSQL y cambias la regla de validación, ¿desde qué datos podrías repetir la transformación?
