# REQUISITOS DEL ANALIZADOR DE VENTAS

## 1. Venta válida
- Requisito: El programa debe de calcular cantidad * precio para una fila válida
- Prueba: con Cuaderno, cantidad 2 y precio 25, el importe esperado es 50

## 2. Fila inválida
- Requisito: El programa debe de mostrar al usuario las filas inválidas.
- Prueba: con Goma, cantidad 0, debe de mostrar que es una cantidad inválida y no debe de sumarse ni contarse como válida.

## 3. Total por categoría
- Requisito: El programa debe de calcular el valor total por cada categoría.
- Prueba: Con `ventas_caro.csv`, Papelería contiene la venta de Hoja: 100 unidades × 0.5 de precio = 50. El total esperado para Papelería es 50. El total general esperado del archivo es 1005 (Ropa 620 + Comida 335 + Papelería 50).
