## Valores a usar
- Fecha 1: 1996-07-01
- Fecha 2: 1996-08-01

## 1.- Resumen mensual
- Cantidad de pedidos: 22
- Cantidad de líneas: 59
- Unidades vendidas: 1462
- Importe antes de descuentos y sin envío: $30192.10

- La cantidad del reporte 1 y reporte 2 deben de ser iguales: 22.

- Resultados de prueba: Coinciden.

## 2.- Cinco clientes principales
| cliente_id   | cliente            | cantidad_pedidos   | unidades_totales   | importe_total   |
|:-------------|:-------------------|:-------------------|:-------------------|:----------------|
| ERNSH        | Ernst Handel       | 2                  | 305                | 4483.40         |
| FRANK        | Frankenversand     | 1                  | 135                | 4031.00         |
| SUPRD        | Suprêmes délices   | 1                  | 105                | 3730.00         |
| HANAR        | Hanari Carnes      | 2                  | 162                | 3257.80         |
| RICSU        | Richter Supermarkt | 1                  | 110                | 2490.50         |


- Comprobación: La suma de sus importes es de: 17992.70, la cual es menor al importe mensual de 30192.10.
- Resultados de prueba: Coinciden.

## 3.- Clientes sin pedidos.
- Total de clientes: 91.
    - Total de clientes sin pedido en esas fechas: 71
    - Total de clientes con pedido en esas fechas: 20
    - Suma de esos totales: 91. COINCIDEN

- Resultados de prueba: Coinciden.

## 4.- Evolucion diaria.
- El último registro del acumulado del reporte #5 debe de coincidir con el importe del resumen mensual del reporte #2: 30192.10.

- Resultados de prueba: Coinciden.

## 5.- Pruebas desde python.
| Período —fin excluido— | Pedidos | Líneas | Unidades | Importe |
|---|---:|---:|---:|---:|
| 1996-07-01 a 1996-08-01 | 22 | 59 | 1462 | 30192.10 |
| 2099-01-01 a 2099-02-02 | 0 | 0 | 0 | 0.00 |

- El periodo sin pedidos muestra los 0 en las sumas de unidades y del importe gracias al comando COALESCE.
