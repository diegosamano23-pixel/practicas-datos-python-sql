# Ejercicio 133: derivada y gradiente intuitivos

Estado: En proceso. El alumno crea 133_derivada_gradiente.py. No requiere paquetes externos ni demostraciones formales con límites. Refuerza funciones, return, potencias, for y actualización de una variable.

## Explicación previa

Una derivada es la pendiente local de una función: indica cómo cambia su resultado si modificamos un poco una entrada. No es el resultado de la función. Para f(x)=x², la derivada es 2x.

Definimos una función de pérdida: una regla que mide el desacierto de una estimación. En un solo caso usaremos E(p)=(p-y)². p es la estimación ajustable e y el dato observado, fijo. La diferencia puede tener signo; su cuadrado es no negativo. Si el dato está en minutos, el error cuadrático está en minutos².

Para ESTA función, la derivada respecto de p es g=2*(p-y). Si p está por debajo de y, g es negativo; si está por encima, es positivo; si coincide, es cero.

El gradiente reúne las derivadas respecto de los parámetros. Como aquí solo hay uno, usamos su única derivada como un número. En varias dimensiones será un vector. Señala la dirección de aumento local de la pérdida; para reducirla se intenta avanzar en sentido contrario:

p_nuevo = p - tasa * g

La tasa de aprendizaje controla el tamaño del paso. Un paso demasiado grande puede aumentar la pérdida, así que no se garantiza mejora para cualquier tasa o problema.

Ejemplo distinto del encargo: estimación 4, real 10 y tasa 0.1.
- Error inicial: (4-10)² = 36.
- Gradiente: 2*(4-10) = -12.
- Nueva estimación: 4-0.1*(-12) = 5.2.
- Nuevo error: (5.2-10)² = 23.04 aproximadamente.

Al restar un número negativo la estimación aumenta y se acerca al objetivo. Al repetir, se recalcula el gradiente con la nueva estimación. No se cambia el valor real.

```python
estimacion = 4.0
real = 10.0
tasa = 0.1
gradiente = 2 * (estimacion - real)
nueva = estimacion - tasa * gradiente
print(nueva)  # 5.2
```

Esto demuestra una actualización numérica sobre un dato conocido; no constituye un modelo entrenado y validado para predecir casos nuevos.

## Actividad

1. Usa estimacion=8.0, real=12.0 y tasa=0.1. Calcula a mano el error inicial, gradiente y primera actualización antes de programar.
2. Escribe calcular_error(estimacion, real): devuelve el error cuadrático. Escribe calcular_gradiente(estimacion, real): devuelve la derivada explicada para ese error.
3. Muestra estimación y error iniciales. Después realiza exactamente tres actualizaciones con un for. En cada paso: calcula gradiente desde la estimación actual, actualiza esa estimación con la regla explicada y calcula de nuevo el error para la estimación actualizada. Muestra número de paso, gradiente usado, estimación nueva y error nuevo, con cuatro decimales. Conserva la precisión interna; no uses round para alimentar la siguiente actualización.
4. Fuera de ese recorrido, llama a calcular_gradiente con estos tres pares (estimacion,real): (8,12), (14,12) y (12,12). Muestra los resultados para interpretar signo negativo, positivo y cero. No es necesario actualizar estos tres casos adicionales.

Los valores dados son válidos. No se piden input, gráficos, NumPy, archivos de datos, pruebas automáticas ni reglas para pérdidas distintas de la explicada.

Desde Unidad 7:

```powershell
py 133_derivada_gradiente.py
```

## Preguntas de comprensión

1. Si el gradiente es negativo y la tasa positiva, ¿por qué restarlo aumenta la estimación?
2. ¿Por qué debes recalcular el gradiente después de cada actualización?
3. Si estimación y valor real coinciden, ¿qué valores tienen el error y el gradiente? ¿Cambiaría la estimación con esta regla?

Revisar código y comprensión antes de 134. No acreditar entrenamiento o capacidad predictiva con este solo ejercicio.
