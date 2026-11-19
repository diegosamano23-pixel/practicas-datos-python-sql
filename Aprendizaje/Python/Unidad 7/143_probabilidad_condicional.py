tabla = [
    {"zona": "Cercana", "a_tiempo": 8, "retrasados": 2},
    {"zona": "Lejana", "a_tiempo": 3, "retrasados": 7},
]

def calcular_probabilidad(casos_favorables, casos_referencia):
    if casos_referencia == 0:
        return None
    return casos_favorables/casos_referencia

print(tabla)
tCerca = 0
tLejos = 0
retra = 0
tiempo = 0
retraLejos = 0
tiempoLejos = 0
retraCerca = 0
tiempoCerca = 0
for dato in tabla:
    if dato["zona"] == "Cercana":
        tCerca += dato['a_tiempo']
        tCerca += dato['retrasados']
        retraCerca += dato['retrasados']
        tiempoCerca += dato['a_tiempo']
    if dato["zona"] == "Lejana":
        tLejos += dato['a_tiempo']
        tLejos += dato['retrasados']
        retraLejos += dato['retrasados']
        tiempoLejos += dato['a_tiempo']
    retra += dato['retrasados']
    tiempo += dato['a_tiempo']
todos = retra + tiempo
print("Cercanos: ", tCerca)
print("Lejanos: ", tLejos)
print("A tiempo: ", tiempo)
print("Retrasados: ", retra)
print("Total general: ", todos)

pRetra = calcular_probabilidad(retra, todos)
print("Entre todos, cuál se retrasó")
print(f"P(retrasado): {retra}/{todos} = {pRetra:.4f}")

pTodosRetraLejos = calcular_probabilidad(retraLejos, todos)
print("Entre todos, cuál cumple ambas condiciones")
print(f"P(Lejana y retrasado): {retraLejos}/{todos} = {pTodosRetraLejos:.4f}")

pLejosRetra = calcular_probabilidad(retraLejos, tLejos)
print("Entre los lejanos, cuál se retrasó")
print(f"P(retrasado | Lejana): {retraLejos}/{tLejos} = {pLejosRetra:.4f}")

pRetraLejos = calcular_probabilidad(retraLejos, retra)
print(f"Entre los retrasados, cuál es lejano")
print(f"P(Lejana | retrasado): {retraLejos}/{retra} = {pRetraLejos:.4f}")

nulos = calcular_probabilidad(0, 0)
if nulos is None:
    print("No calculable")
