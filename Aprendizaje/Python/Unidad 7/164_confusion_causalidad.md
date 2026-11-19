# Análisis de Confusión y Causalidad

## 1. Influencias de la Zona (Diagrama Conceptual)
La zona actúa como una variable de confusión porque afecta tanto la elección del método como el timepo de entrega.

- **Flecha 1 (Zona --> Método):** La empresa prefirió usar el método nuevo principalmente en zonas cercanas.
- **Flecha 2 (Zona --> Tiempos de entrega):** Las entregas en zonas lejanas naturalmente tardan más debido a la distancia, independientemente del método utilizado.

---

## 2. Cálculos de Promedio Global y por Zona

### Promedio Global ponderado:
- **Método Actual:**
  Zona cercana = 20 entregas x 20 min = 400
  Zona lejana = 80 entregas x 50 min = 4000
  Total de Entregas = 20 + 80 = 100
  Promedio Global Actual = 4400 / 100 = 44 minutos
- **Método Nuevo:**
  Zona cercana = 80 entregas x 20 min = 1600
  Zona lejana = 20 entregas x 50 min = 1000
  Total de Entregas = 20 + 80 = 100
  Promedio Global Actual = 2600 / 100 = 26 minutos

### Comparación por Zona:
- **Zona Cercana:** Ambos métodos obtienen un promedio de **20 minutos**.
- **Zona Lejana:** Ambos métodos obtienen un promedio de **50 minutos**.

---

## 3. Conclusión y Asignación al Azar

### Conclusión:
Lo que se observa a simple vista (que el método nuevo es mucho más rápido con 26 min frente a 44 min) **no se puede atribuir al método**, sino a un sesgo de selección: el método nuevo se probó masivamente en zonas cercanas que de por sí son rápidas. Al controlar por zona, se descubre que ambos métodos son idénticos en rendimiento.

### Relación con el diseño A/B (Práctica 162):
Para evitar esta confusión causal, se debe aplicar una **asignación aleatoria (randomización) dentro de cada zona**. Es decir, para un pedido de una zona cercana, se decide al azar (con una semilla y división similar al script de Python anterior) si se usa el método Actual o el Nuevo, y de igual manera para las zonas lejanas. Esto garantiza que los grupos sean comparables y aísle el verdadero impacto del cambio.
