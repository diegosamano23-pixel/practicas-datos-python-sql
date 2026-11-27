# Ejercicio 212. Dimensión que se actualiza (SCD tipo 1)

## La idea (una sola)

Los datos de una dimensión cambian: un cliente se muda o se corrige un nombre mal escrito. Hay que decidir **qué hacer con el valor anterior**. La opción más sencilla es **sobrescribirlo**: se guarda el valor nuevo y el anterior se pierde.

A eso se le llama **SCD tipo 1**. SCD significa *slowly changing dimension*: dimensión que cambia lentamente.

- **Ejemplo aplicado:** un cliente estaba registrado en Puebla y se muda a Atlixco. Con tipo 1, la dimensión solo dice Atlixco.
- **La consecuencia:** los hechos apuntan a esa misma fila, así que **los reportes del pasado también cambian**.
- **Por qué se usa en equipos reales:** es simple y sirve bien para corregir errores. Como borra historia, la decisión se deja escrita. A eso se le llama **política de sobrescritura**.

## Sintaxis (repaso)

No hay instrucciones nuevas. Es el *upsert* del ejercicio 191, ahora sobre la clave natural (208):

```sql
INSERT INTO dimension (codigo, atributo)
VALUES (...)
ON CONFLICT (codigo) DO UPDATE      -- el código ya existe: actualiza
SET atributo = EXCLUDED.atributo;   -- EXCLUDED = la fila que se intentó insertar
```

`ON CONFLICT (codigo)` necesita que `codigo` sea `UNIQUE`.

## Ejemplo ejecutable

Una biblioteca guarda la sede de cada socio. Ejecútalo en una pestaña nueva.

```sql
CREATE TEMP TABLE dim_socio_demo (
    socio_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo TEXT NOT NULL UNIQUE,
    nombre TEXT NOT NULL,
    sede TEXT NOT NULL
);

INSERT INTO dim_socio_demo (codigo, nombre, sede)
VALUES ('S01', 'Rosa', 'Centro'), ('S02', 'Iván', 'Sur');

CREATE TEMP TABLE prestamos_scd_demo (
    prestamo_id INTEGER PRIMARY KEY,
    socio_key INTEGER NOT NULL REFERENCES dim_socio_demo(socio_key),
    dias INTEGER NOT NULL
);

INSERT INTO prestamos_scd_demo (prestamo_id, socio_key, dias)
VALUES (1, 1, 7), (2, 2, 14), (3, 1, 7);

-- Política: la sede se sobrescribe (tipo 1); no se conserva la anterior.
INSERT INTO dim_socio_demo (codigo, nombre, sede)
VALUES ('S01', 'Rosa', 'Norte')
ON CONFLICT (codigo) DO UPDATE
SET nombre = EXCLUDED.nombre,
    sede = EXCLUDED.sede;

SELECT s.sede, SUM(p.dias) AS dias
FROM prestamos_scd_demo AS p
INNER JOIN dim_socio_demo AS s ON p.socio_key = s.socio_key
GROUP BY s.sede
ORDER BY s.sede;
```

Resultado: `Norte | 14` y `Sur | 14`. Antes del cambio, los 14 días de Rosa aparecían en Centro.

## Tu práctica (3 pasos)

Guarda el script como `212_scd_tipo1.sql` en la carpeta `Unidad 9`.

**Paso 1. Tablas y reporte inicial.**

- `dim_cliente_212`, con `cliente_key` (sustituta, `IDENTITY`), `codigo` (natural, `UNIQUE`), `nombre` y `ciudad`: C01 Ana Puebla y C02 Luis Cholula. Reciben las claves 1 y 2.
- `ventas_212`, con `pedido_id` como clave primaria, `cliente_key` con `REFERENCES` e `importe` como `NUMERIC(10, 2)`:

  | pedido_id | cliente_key | importe |
  | ---: | ---: | ---: |
  | 901 | 1 | 300.00 |
  | 902 | 2 | 200.00 |
  | 903 | 1 | 100.00 |

Calcula el importe por ciudad. Esperado: Cholula 200.00 y Puebla 400.00.

**Paso 2. Llega un lote con cambios.** Escribe primero, en un comentario, la política de sobrescritura de `ciudad`. Después carga las dos filas con un solo *upsert*:

| codigo | nombre | ciudad |
| --- | --- | --- |
| C01 | Ana | Atlixco |
| C03 | Eva | Puebla |

Consulta la dimensión. Esperado: **3 filas**, con Ana en Atlixco y **todavía con la clave 1**. La clave de Eva puede saltarse el 3; es normal, porque el intento de insertar a Ana también gasta un número.

**Paso 3. Compara.**

1. Repite el reporte por ciudad. Esperado: Atlixco 400.00 y Cholula 200.00. El total sigue siendo **600.00**.
2. Ejecuta el *upsert* otra vez y cuenta las filas de la dimensión. Deben seguir siendo **3** (idempotencia, 190).

## Preguntas de comprensión

1. Las dos ventas de Ana se hicieron cuando vivía en Puebla. ¿En qué ciudad aparecen ahora y por qué? ¿Se perdió algún dato?
2. ¿Por qué no hubo que modificar `ventas_212` aunque Ana cambió de ciudad?
3. Compara dos casos: (a) la ciudad decía «Pubela» y se corrige a «Puebla»; (b) Ana se mudó de verdad. ¿En cuál te parece adecuado el tipo 1 y en cuál puede ser un problema? ¿Por qué?

**Lo que repasas:** *upsert* (191), idempotencia (190), claves natural y sustituta (208), `REFERENCES` (207) y conciliación de totales (206).
