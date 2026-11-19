import pandas as pd

ejemplo = pd.DataFrame([{"pedido_id":"P01", "nombre":"Pluma", "categoria":"PAPELERIA"},
           {"pedido_id":"P02", "nombre":"Cuaderno", "categoria":"PAPELERIA"},
           {"pedido_id":"L01", "nombre":"Jabón", "categoria":"LIMPIEZA"},
           {"pedido_id":"T01", "nombre":"Memoria USB", "categoria":"TECNOLOGIA"},
           {"pedido_id":"P02", "nombre":"Cuaderno", "categoria":"PAPELERIA"}])

duplicados = ejemplo.duplicated()

for indice, producto in ejemplo.iterrows():
    print (indice)
    if pd.isna(producto['pedido_id']):
        print("El producto está vacío")
    else:
        print(producto['nombre'])
        if producto['nombre'] == "Pluma":
            ejemplo.loc[ejemplo.index == indice, 'nuevo_nombre'] = "Lapiz"
        if duplicados.loc[indice]:
            print("Está repetido")
    print(producto)
print(ejemplo)



print(ejemplo[duplicados])
print(ejemplo.drop_duplicates())
