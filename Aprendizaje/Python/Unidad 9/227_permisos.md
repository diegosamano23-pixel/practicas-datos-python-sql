# Matriz de permisos — `lab_227`

| Acción | `lector_227` | `transformador_227` | `postgres` |
| :--- | :--- | :--- | :--- |
| Leer raw (`lab_227.ventas_raw`) | Denegado | Permitido | Permitido |
| Leer mart (`lab_227.mart_ventas`) | Permitido | Permitido | Permitido |
| Escribir mart (`lab_227.mart_ventas`) | Denegado | Permitido | Permitido |
| Borrar tabla (`DROP TABLE`) | Denegado | Denegado | Permitido |

## Errores obtenidos

### 1. Sintaxis incorrecta en `GRANT` (`ON SCHEMA` en lugar de `ON TABLE`)
ERROR:  syntax error at or near "."
LINE 1: GRANT SELECT, INSERT, DELETE ON SCHEMA lab_227.mart_ventas TO transformador_227;
                                                       ^

### 2. Permiso denegado al leer `lab_227.ventas_raw` (`lector_227`)
ERROR:  permission denied for table ventas_raw

### 3. Permiso denegado al escribir en `lab_227.mart_ventas` (`lector_227`)
ERROR:  permission denied for table mart_ventas

### 4. Permiso denegado al borrar tabla (`DROP TABLE` con `lector_227` o `transformador_227`)
ERROR:  must be owner of table mart_ventas