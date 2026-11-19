# Ejercicio 127: variación del periodo solicitado

## Situación

La entrega original de julio y agosto de 2026 ya fue revisada y Diego aprobó la redacción de 127_evaluacion.md. Falta defender la solución ante este cambio y preparar el diseño del proyecto 4; el ejercicio 127 todavía está en proceso.

La encargada solicita consultar también septiembre de 2026 con las mismas fuentes. El programa debe permitir elegir el periodo sin tener que buscar y reemplazar fechas dentro de la función de validación cada vez.

## Concepto que se refuerza

Parametrizar significa recibir como argumento un valor que antes estaba fijo dentro del código. No cambia las reglas de calidad: permite aplicar las mismas reglas a distintos periodos.

Ejemplo distinto del ejercicio:

```python
def alcanza_minimo(valor, minimo):
    return valor >= minimo

print(alcanza_minimo(8, 5))   # True
print(alcanza_minimo(8, 10))  # False
```

La función es la misma; cambia el mínimo recibido. En el ejercicio, los valores que cambian serán los límites del periodo. Los límites se comparan como fechas.

## Cambio solicitado

- Adaptar validar_archivo para recibir inicio y fin, además de detalle y catálogo.
- Usar esos límites tanto al seleccionar aceptadas como al asignar el motivo de fuera de periodo. No dejar una de esas dos decisiones con fechas antiguas fijas.
- Conservar inicio incluido y fin excluido.
- Mantener todas las reglas de calidad, duplicados y catálogo ya revisadas.
- Mantener el bloque principal y sus exportaciones originales en [2026-07-01, 2026-09-01), para conservar la comparación con el informe y el gráfico aprobados.
- Comprobar por separado la variante [2026-07-01, 2026-10-01), que incluye julio, agosto y septiembre completos. Esto puede hacerse mediante pruebas en memoria; no es necesario crear otra colección de CSV ni otro gráfico.
- No modificar los archivos de entrada ni suponer ventas de septiembre que no estén registradas.

## Antes de programar: responder en el chat

1. Si un pedido contiene productos de tres categorías, ¿cuánto suman sus aportaciones a los conteos por categoría y cuántos pedidos distintos representa globalmente? Explicar por qué.
2. ¿Qué debería pasar con la captura 17 al ampliar el periodo? ¿Por qué ese cambio de clasificación no significa corregir un problema de calidad?

## Evidencia para revisar después

Crear test_variacion_127.py con unittest y casos controlados a partir de las fuentes existentes:

- Periodo original: verificar que se mantienen las capturas y resultados ya aprobados.
- Periodo ampliado: comprobar aceptadas, excluidas, pedidos distintos, unidades e importe; identificar qué sucede con la captura 17.
- En ambos casos: comprobar que cada captura recibida aparece exactamente una vez entre aceptadas y excluidas y que las tablas originales no cambian.

Los valores esperados deben razonarse antes de escribir las comprobaciones. Una prueba que solo imprime resultados, o compara una salida consigo misma, no comprueba el cambio.

Desde Unidad 6, ejecutar:

```powershell
.\.venv\Scripts\python.exe -m unittest -v test_variacion_127.py
```

Después de revisar las pruebas, explicar qué cambió en los indicadores y qué reglas permanecieron iguales. Añadir al informe una sección de la variación solo cuando haya resultados comprobados.

## Paso posterior

Después de aprobar comprensión, variante y pruebas, preparar 127_diseno_proyecto4.md según el encargo original. No iniciar todavía la implementación del proyecto 4.
