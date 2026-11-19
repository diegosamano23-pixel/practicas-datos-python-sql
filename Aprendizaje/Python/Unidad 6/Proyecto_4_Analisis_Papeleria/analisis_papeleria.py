import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

def cargar_datos(ventas, catalogo):
    ventas = pd.read_csv(ventas, dtype= str)
    catalogo = pd.read_csv(catalogo, dtype= str)

    return ventas, catalogo

def limpiar_datos(ventas_c: pd.DataFrame, catalogo_c: pd.DataFrame, inicio, fin):
    ventas = ventas_c.copy()
    catalogo = catalogo_c.copy()
    if "nombre_producto" not in catalogo.columns:
        raise ValueError("El catálogo no contiene la columna 'nombre_producto'")
    if "producto_id" not in catalogo.columns:
        raise ValueError("El catálogo no contiene la columna 'producto_id'")
    if "categoria" not in catalogo.columns:
        raise ValueError("El catálogo no contiene la columna 'categoria'")
    else:
        catalogo['categoria_limpia'] = catalogo['categoria'].str.strip().str.upper()
        catalogo['categoria_limpia'] = catalogo['categoria_limpia'].fillna('SIN CATEGORIA')
        catalogo['categoria_limpia'] = catalogo['categoria_limpia'].replace('', 'SIN CATEGORIA')
    ventas.insert(0, 'fila_origen', None)
    for indice, _ in ventas.iterrows():
        ventas.loc[ventas.index == indice, 'fila_origen'] = indice + 1

    ventas['fecha_validada'] = pd.to_datetime(ventas['fecha'], format="%Y-%m-%d", errors="coerce")
    ventas['cantidad_validada'] = pd.to_numeric(ventas['cantidad'], errors="coerce")
    ventas['precio_unitario_validado'] = pd.to_numeric(ventas['precio_unitario'], errors="coerce")
    ventas['venta_id_validada'] = pd.to_numeric(ventas['venta_id'], errors="coerce")
    ventas['producto_id_validado'] = pd.to_numeric(ventas['producto_id'], errors="coerce")
    ventas['importe_validado'] = pd.to_numeric(ventas['importe'], errors = "coerce")

    duplicadas = ventas.duplicated(subset = ['venta_id', 'producto_id', 'fecha_validada', 'cantidad_validada', 'precio_unitario_validado', 'importe'])
    duplicadas_motivo = ventas[duplicadas].copy()
    duplicadas_motivo['motivo_exclusion'] = ("Producto duplicado, se conserva una copia. Problema de calidad.")

    ventas = ventas.drop_duplicates(subset = ['venta_id', 'producto_id', 'fecha_validada', 'cantidad_validada', 'precio_unitario_validado', 'importe'])

    duplicadas_ventas = ventas.duplicated(subset = ['venta_id'], keep = False)
    duplicadas_ventas_motivo = ventas[duplicadas_ventas].copy()
    duplicadas_ventas_motivo['motivo_exclusion'] = "Identificador de venta duplicado, campos distintos. Problema de calidad"

    ventas = ventas.drop_duplicates(subset = ['venta_id'], keep = False)

    condicion = (ventas['fecha_validada'].notna() & ventas['cantidad_validada'].notna() & ventas['precio_unitario_validado'].notna() & ventas['venta_id_validada'].notna()
                 & ventas['producto_id_validado'].notna() & ventas['importe_validado'].notna()
                & (ventas['cantidad_validada'] > 0) & (ventas['cantidad_validada'] % 1 == 0) & (ventas['precio_unitario_validado'] > 0)
                & (ventas['fecha_validada'] >= inicio) & (ventas['fecha_validada'] < fin) & (ventas['venta_id_validada'] > 0)
                & (ventas['producto_id_validado'] % 1 == 0) & (ventas['producto_id']).isin(catalogo['producto_id'])
                & np.isclose(ventas['precio_unitario_validado'], ventas['precio_unitario_validado'].round(2), rtol=0, atol=1e-8)
                & (np.isclose(ventas['importe_validado'], ventas['cantidad_validada'] * ventas['precio_unitario_validado'], rtol=0, atol=1e-8))
                & (ventas['venta_id_validada'] % 1 == 0) & (ventas['producto_id_validado'] > 0) & (ventas['importe_validado'] > 0))

    ventas_acep = ventas[condicion]
    ventas_rech = ventas[~condicion]

    duplicadas_motivo = pd.concat([duplicadas_motivo, duplicadas_ventas_motivo], ignore_index=True)

    ventas_rech = pd.concat([ventas_rech, ventas_acep[ventas_acep['venta_id'].isna()]], ignore_index= True)
    ventas_rech = pd.concat([ventas_rech, duplicadas_motivo], ignore_index = True)

    for indice, producto in ventas_rech.iterrows():
        if pd.isna(producto['fecha_validada']):
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Fecha nula. Problema de calidad."
        elif (producto['fecha_validada'] < inicio) | (producto['fecha_validada'] >= fin):
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Fecha fuera de rango. Problema de alcance."
        elif (producto['cantidad_validada'] <= 0) | (producto['cantidad_validada'] % 1 != 0):
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Cantidad inválida. Problema de calidad."
        elif (producto['precio_unitario_validado'] <= 0) | pd.isna(producto['precio_unitario_validado']):
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Precio inválido. Problema de calidad."
        elif (pd.isna(producto['venta_id_validada'])):
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Identificador de venta nulo. Problema de calidad."
        elif str(producto['producto_id']) not in catalogo['producto_id'].values:
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "No inventar producto. Problema de calidad"
        elif pd.isna(producto['producto_id']):
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Sin producto registrado. Problema de calidad"
        elif round(producto['precio_unitario_validado'], 2) != producto['precio_unitario_validado']:
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Precio con más de 2 decimales. Problema de calidad"
        elif producto['venta_id_validada'] <= 0:
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Identificador de venta inválido. Problema de calidad"
        elif pd.isna(producto['importe_validado']):
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Importe original inválido. Problema de calidad"
        elif not np.isclose(producto['importe_validado'], producto['cantidad_validada'] * producto['precio_unitario_validado'], rtol=0, atol=1e-8):
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Importe original incoherente. Problema de calidad"
        elif producto['venta_id_validada'] % 1 != 0:
            ventas_rech.loc[ventas_rech.index == indice, 'motivo_exclusion'] = "Identificador de venta inválido. Problema de calidad"

    catalogo_prod_num = catalogo['producto_id'].apply(pd.to_numeric, errors='coerce')

    if catalogo['nombre_producto'].isna().any():
        raise ValueError("El catálogo contiene productos sin nombre")
    elif catalogo_prod_num.isna().any():
        raise ValueError("El catálogo contiene algun producto sin identificador o con identificador inválido")
    elif catalogo_prod_num.duplicated().any():
        raise ValueError("El catálogo contiene productos duplicados")
    elif catalogo['producto_id'].duplicated().any():
        raise ValueError("El catálogo contiene productos duplicados")
    elif (catalogo_prod_num <= 0).any():
        raise ValueError("El catálogo contiene productos con identificadores inválidos")
    elif (catalogo_prod_num % 1 != 0).any():
        raise ValueError("El catálogo contiene productos con identificadores inválidos")
    elif catalogo['nombre_producto'].str.strip().eq('').any():
        raise ValueError("El catálogo contiene productos sin nombre")
    elif catalogo['categoria_limpia'].eq('SIN CATEGORIA').any():
        print("El catálogo contiene productos sin categoría")

    ventas_acep['importe_calculado'] = (ventas_acep['cantidad_validada'] * ventas_acep['precio_unitario_validado']).round(2)
    ventas_acep = ventas_acep.merge(catalogo, on = "producto_id", how = "left")

    return ventas_acep, ventas_rech, catalogo

def resumen_archivo(archivo_validado_c: pd.DataFrame):
    archivo_validado = archivo_validado_c.copy()
    archivo_validado['periodo'] = archivo_validado['fecha_validada'].dt.to_period("M")
    resumen_mensual = archivo_validado.groupby('periodo', as_index = False).agg(
        ventas_distintas = ('venta_id', 'nunique'),
        productos_distintos = ('producto_id', 'nunique'),
        unidades = ('cantidad_validada', 'sum'),
        importe_total = ('importe_calculado', 'sum'),
    ).sort_values('periodo', ascending=True)

    resumen_mensual['variacion_absoluta'] = resumen_mensual['importe_total'].diff()
    anterior = resumen_mensual['importe_total'].shift(1).replace(0, np.nan)
    resumen_mensual['variacion_porcentual'] = (resumen_mensual['importe_total'] - anterior) / resumen_mensual['importe_total'].shift(1) * 100

    resumen_producto = archivo_validado.groupby(['producto_id', 'nombre_producto'], as_index = False).agg(
        ventas_distintas = ('venta_id', 'nunique'),
        productos_distintos = ('producto_id', 'nunique'),
        unidades = ('cantidad_validada', 'sum'),
        importe_total = ('importe_calculado', 'sum')
    )

    resumen_categoria = archivo_validado.groupby(['categoria_limpia', 'periodo'], as_index = False).agg(
        ventas_distintas = ('venta_id', 'nunique'),
        productos_distintos = ('producto_id', 'nunique'),
        unidades = ('cantidad_validada', 'sum'),
        importe_total = ('importe_calculado', 'sum')
    )
    resumen_categoria = resumen_categoria.sort_values('periodo', ascending=True)

    return resumen_mensual, resumen_producto, resumen_categoria

if __name__ == '__main__':
    try:
        while (True):
            inicio = input("Ingrese la fecha de inicio (YYYY-MM-DD): ")
            final = input("Ingrese la fecha final (YYYY-MM-DD): ")
            try:
                datetime.strptime(inicio, "%Y-%m-%d")
                datetime.strptime(final, "%Y-%m-%d")
                if pd.to_datetime(inicio) >= pd.to_datetime(final):
                    print("La fecha de inicio debe ser menor a la fecha final.")
                else:
                    print("Fechas válidas.")
                    break
            except ValueError:
                print("Ingrese fechas válidas")
        inicio = pd.to_datetime(inicio)
        final = pd.to_datetime(final)
        detalle, catalogo = cargar_datos('datos/ventas_papeleria.csv', 'datos/catalogo_productos.csv')
        aceptadas, rechazadas, catalogo = limpiar_datos(detalle, catalogo, inicio, final)
        resumen_men, resumen_pro, resumen_cat = resumen_archivo(aceptadas)
        print(aceptadas)
        print(rechazadas)
        if (pd.concat([aceptadas, rechazadas], ignore_index= True)['fila_origen'].nunique() == len(pd.concat([aceptadas, rechazadas], ignore_index= True))):
            print("El identificador de captura no se repite para datos aceptados ni rechazados.")
            if len(detalle) == (len(aceptadas) + len(rechazadas)):
                print("No se perdieron registros a la hora de filtrar datos.")
                if len(aceptadas) == aceptadas['venta_id'].nunique():
                    print("No se encontraron lineas duplicadas dentro del archivo aceptado.")
                    if(np.isclose(aceptadas['importe_calculado'].sum(), resumen_men['importe_total'].sum(), rtol=0, atol=1e-8)
                       and np.isclose(resumen_men['importe_total'].sum(), resumen_pro['importe_total'].sum(), rtol=0, atol=1e-8)):
                        print("Las unidades e importes de los resúmenes coinciden con el detalle aceptado.")
                        if (np.isclose(resumen_cat['importe_total'].sum(), resumen_men['importe_total'].sum(), rtol=0, atol=1e-8)
                        & np.equal(resumen_cat['unidades'].sum(), resumen_men['unidades'].sum())
                        & np.isclose(resumen_men['importe_total'].sum(), resumen_pro['importe_total'].sum(), rtol=0, atol=1e-8)
                        & np.equal(resumen_men['unidades'].sum(), resumen_pro['unidades'].sum())):
                            print("Las sumas de cantidades e importes de los resumenes coinciden.")
                            importes_det = (aceptadas.groupby(aceptadas['fecha_validada'].dt.to_period('M'))['importe_calculado'].sum().values)
                            importes_cat = resumen_cat.groupby('periodo')['importe_total'].sum().values
                            importes_men = resumen_men['importe_total'].values
                            print(importes_cat, importes_men, importes_det)
                            if (np.isclose(importes_cat, importes_men, rtol=0, atol=1e-8).all() and np.isclose(importes_cat, importes_det, rtol=0, atol=1e-8).all()):
                                print("Los importes por mes coinciden entre ambos reportes y el detalle")
                                unidades_det = (aceptadas.groupby(aceptadas['fecha_validada'].dt.to_period('M'))['cantidad_validada'].sum().values)
                                unidades_cat = resumen_cat.groupby('periodo')['unidades'].sum().values
                                unidades_men = resumen_men['unidades'].values
                                if (np.equal(unidades_det, unidades_men).all() and np.equal(unidades_men, unidades_cat).all()):
                                    print("Las unidades por mes coinciden entre ambos reportes y el detalle")
                                    print(resumen_men)
                                    aceptadas.to_csv('salidas/ventas_limpias.csv', index = False, encoding = 'utf-8')
                                    rechazadas.to_csv('salidas/ventas_excluidas.csv', index = False, encoding = 'utf-8')
                                    resumen_men.to_csv('salidas/resumen_mensual.csv', index = False, encoding = 'utf-8')
                                    resumen_pro.to_csv('salidas/resumen_productos.csv', index = False, encoding = 'utf-8')
                                    resumen_cat.to_csv('salidas/resumen_categorias.csv', index = False, encoding = 'utf-8')
                                    resumen_pro = resumen_pro.sort_values(['unidades', 'nombre_producto', 'producto_id' ], ascending=[False, True, True])
                                    plt.figure(figsize=(12, 7))
                                    plt.bar(resumen_pro['nombre_producto'], resumen_pro['unidades'], color = "steelblue")
                                    plt.ylim(bottom = 0)
                                    plt.title(f"Unidades vendidas por producto - Datos de práctica \n Periodo: {inicio.strftime('%Y-%m-%d')} a {final.strftime('%Y-%m-%d')}\
                                               \nFuente ficticia: (ventas_papeleria.csv) y (catalogo_productos.csv)")
                                    plt.xlabel("Producto")
                                    plt.ylabel("Unidades vendidas")
                                    plt.xticks(rotation = 45, ha = "right")
                                    plt.tight_layout()
                                    plt.savefig("salidas/unidades_por_producto.png")
                                    plt.show()

                                    plt.figure(figsize=(12, 7))
                                    plt.plot(resumen_men['periodo'].astype(str), resumen_men['importe_total'], marker="o")
                                    plt.title(f"Periodo contra importe total \n Datos de práctica (ventas_papeleria.csv) y (catalogo_productos.csv) \n Periodo: {inicio.strftime('%Y-%m-%d')} a {final.strftime('%Y-%m-%d')}")
                                    plt.xlabel("Periodo")
                                    plt.ylabel("Importe - Pesos Mexicanos (MXN)")
                                    plt.xticks(rotation = 45, ha = "right")
                                    plt.tight_layout()
                                    plt.savefig("salidas/importe_mensual.png")
                                    plt.show()

                                    resumen_cat = resumen_cat.groupby('categoria_limpia', as_index = False)['importe_total'].sum().sort_values('importe_total', ascending = False)

                                    plt.figure(figsize=(12, 7))
                                    barras = plt.barh(resumen_cat['categoria_limpia'], resumen_cat['importe_total'], color = "steelblue")
                                    plt.bar_label(barras, fmt = '%.2f', padding = 3)
                                    plt.title(f"Importe total por categoría - Datos de práctica \n Periodo: {inicio.strftime('%Y-%m-%d')} a {final.strftime('%Y-%m-%d')} \nFuente ficticia: (ventas_papeleria.csv) y (catalogo_productos.csv)")
                                    plt.xlabel("Importe - Pesos Mexicanos (MXN)")
                                    plt.ylabel("Categoría")
                                    plt.tight_layout()
                                    plt.savefig("salidas/importe_por_categoria.png")
                                    plt.show()

                                else:
                                    print("Los importes por mes NO coinciden entre ambos reportes y el detalle")
                            else:
                                print("Los importes por mes NO coinciden entre ambos reportes")

                        else:
                            print("Las sumas de cantidades e importes de los resumenes NO coinciden.")
                    else:
                        print("Las unidades e importes de los resúmenes NO coinciden con el detalle aceptado.")
                else:
                    print("Se encontraron líneas duplicadas dentro del archivo aceptado.")
            else:
                print("Se perdieron registros a la hora de filtrar datos.")
        else:
            print("El identificador de captura se repite para datos aceptados y rechazados.")
    except FileNotFoundError:
        print("No se encontró algún archivo.")
