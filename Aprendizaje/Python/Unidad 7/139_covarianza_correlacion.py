import numpy as np

casos = [
    {
        "nombre": "Positiva",
        "x": [1, 2, 3, 4, 5],
        "y": [12, 15, 18, 20, 25],
    },
    {
        "nombre": "Negativa",
        "x": [1, 2, 3, 4, 5],
        "y": [30, 27, 24, 20, 17],
    },
    {
        "nombre": "Curva",
        "x": [-2, -1, 0, 1, 2],
        "y": [4, 1, 0, 1, 4],
    },
]



def analizar_relacion(x, y):
    matriz_cov = np.cov(x, y, ddof=0)
    matriz_corr = np.corrcoef(x,y)
    return {'covarianza': matriz_cov, 'correlacion': matriz_corr}

for i, caso in enumerate(casos):
    analisis = analizar_relacion(caso['x'], caso['y'])
    print("Nombre: ", caso['nombre'])
    print("Serie x: ", caso['x'])
    print("Serie y: ", caso['y'])
    if i == 0:
        print(f"Matriz Covarianza: \n{analisis['covarianza']}")
        print(f"Matriz Correlacion: \n{analisis['correlacion']}")
    print(f"Covarianza: {analisis['covarianza'][0,1]:.4f}")
    print(f"Correlacion: {analisis['correlacion'][0,1]:.4f}")
    if caso['nombre'] == 'Curva':
        for indice, x in enumerate(caso['x'], start=1):
            print(f"Valor {indice}. Serie x: {x}, Serie y: {caso['y'][indice-1]}")
            if x**2 == caso['y'][indice-1]:
                print("Valor de serie y coincide con el cuadrado del valor de la serie x")
            else:
                print("Valor de serie y NO coincide con el cuadrado del valor de la serie x")
