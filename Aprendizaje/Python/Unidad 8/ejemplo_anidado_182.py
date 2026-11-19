datos = {
    "origen": "inventario",
    "sucursales": [
        {"sucursal_id": "NORTE", "productos": [{"codigo": "A1"}, {"codigo": "B2"}]},
        {"sucursal_id": "SUR", "productos": [{"codigo": "C3"}]},
    ],
}

filas = []
for sucursal in datos["sucursales"]:
    for producto in sucursal["productos"]:
        filas.append({
            "origen": datos["origen"],
            "sucursal_id": sucursal["sucursal_id"],
            "codigo": producto["codigo"],
        })

for fila in filas:
    print(fila)
