import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

def leer_archivo(detalle, catalogo):
    return pd.read_csv(detalle), pd.read_csv(catalogo)

def validar_archivo(detalle_c, catalogo_c, inicio, fin):
    detalle = detalle_c.copy()
    catalogo = catalogo_c.copy()
    detalle['fecha_validada'] = pd.to_datetime(detalle['fecha'], format='%Y-%m-%d', errors="coerce")
    detalle['cantidad_validada'] = pd.to_numeric(detalle['cantidad'], errors="coerce")
    detalle['precio_unitario_validado'] = pd.to_numeric(detalle['precio_unitario'], errors="coerce")
    condicion = (pd.notna(detalle['fecha_validada']) & (detalle['cantidad_validada'] > 0) & (detalle['cantidad_validada'] % 1 == 0) & (detalle['precio_unitario_validado'] > 0)
    & (detalle['producto_id'].isin(catalogo['producto_id'])) & pd.notna(detalle['precio_unitario_validado']))
    aceptadas = detalle[condicion]
    rechazadas = detalle[~condicion]
    condicion_rango = (aceptadas['fecha_validada'] >= inicio) & (aceptadas['fecha_validada'] < fin)
    rechazadas = pd.concat([rechazadas, aceptadas[~condicion_rango]], ignore_index= True)
    aceptadas = aceptadas[condicion_rango]
    duplicadas = (aceptadas.sort_values('captura_id', ascending = True)).duplicated(subset=['linea_id', 'pedido_id', 'fecha', 'producto_id', 'cantidad', 'precio_unitario'], keep = "first")
    duplicadas_motivo = aceptadas[duplicadas].copy()
    duplicadas_motivo['motivo_exclusion'] = ("Producto duplicado. Exclusión por problema de calidad")
    aceptadas = (aceptadas.sort_values('captura_id', ascending = True)).drop_duplicates(subset=['linea_id', 'pedido_id', 'fecha', 'producto_id', 'cantidad', 'precio_unitario'])
    for indice, producto in rechazadas.iterrows():
        if pd.isna(producto['fecha_validada']):
            rechazadas.loc[rechazadas.index == indice, 'motivo_exclusion'] = "Fecha inválida. Exclusión por problema de calidad"
        elif (producto['fecha_validada'] < inicio) | (producto['fecha_validada'] >= fin):
            rechazadas.loc[rechazadas.index == indice, 'motivo_exclusion'] = "Fecha fuera del rango. Exclusión por alcance"
        elif (producto['cantidad_validada'] <= 0) | (producto['cantidad_validada'] % 1 != 0):
            rechazadas.loc[rechazadas.index == indice,'motivo_exclusion'] = "Cantidad inválida. Exclusión por problema de calidad"
        elif producto['precio_unitario_validado'] <= 0:
            rechazadas.loc[rechazadas.index == indice, 'motivo_exclusion'] = "Precio inválido. Exclusión por problema de calidad"
        elif pd.isna(producto['precio_unitario_validado']):
            rechazadas.loc[rechazadas.index == indice, 'motivo_exclusion'] = "Precio inválido. Exclusión por problema de calidad"
        elif producto['producto_id'] not in catalogo['producto_id'].values:
            rechazadas.loc[rechazadas.index == indice,'motivo_exclusion'] = "No inventar nombre ni categoria. Exclusión por problema de calidad"
        else:
            rechazadas.loc[rechazadas.index == indice, 'motivo_exclusion'] = "Producto inválido. Revisar la causa."
    rechazadas = pd.concat([rechazadas, duplicadas_motivo], ignore_index = True)
    if catalogo['producto_id'].duplicated().any():
        raise ValueError("El catálogo contiene productos duplicados")
    else:
        aceptadas['importe'] = aceptadas['cantidad_validada'] * aceptadas['precio_unitario_validado']
        aceptadas = aceptadas.merge(catalogo, on = "producto_id", how = "left")

    return aceptadas, rechazadas

def resumen_archivo(archivo_validado_c):
    archivo_validado = archivo_validado_c.copy()
    archivo_validado['periodo'] = archivo_validado['fecha_validada'].dt.to_period('M')
    resumen_men = archivo_validado.groupby('periodo', as_index = False).agg(
        pedidos_distintos = ('pedido_id','nunique'),
        unidades = ('cantidad_validada', 'sum'),
        importe_total = ('importe', 'sum')
    )

    resumen_cat = archivo_validado.groupby(['periodo', 'categoria'], as_index = False).agg(
        pedidos_distintos = ('pedido_id','nunique'),
        unidades = ('cantidad_validada', 'sum'),
        importe_total = ('importe', 'sum')
    )
    return resumen_men, resumen_cat

if __name__ == '__main__':
    try:
        while (True):
            inicio = input("Ingrese la fecha de inicio (YYYY-MM-DD): ")
            final = input("Ingrese la fecha final (YYYY-MM-DD): ")
            try:
                datetime.strptime(inicio, "%Y-%m-%d")
                datetime.strptime(final, "%Y-%m-%d")
                break
            except ValueError:
                print("Ingrese fechas válidas")
        inicio = pd.to_datetime(inicio)
        final = pd.to_datetime(final)
        detalle, catalogo = leer_archivo('127_detalle_pedidos.csv', '127_catalogo_productos.csv')
        aceptadas, rechazadas = validar_archivo(detalle, catalogo, inicio, final)
        resumen_men, resumen_cat = resumen_archivo(aceptadas)
        if (pd.concat([aceptadas, rechazadas], ignore_index= True)['captura_id'].nunique() == len(pd.concat([aceptadas, rechazadas], ignore_index= True))):
            print("El identificador de captura no se repite para datos aceptados ni rechazados.")
            if len(detalle) == (len(aceptadas) + len(rechazadas)):
                print("No se perdieron registros a la hora de filtrar datos.")
                if len(aceptadas) == aceptadas['linea_id'].nunique():
                    print("No se encontraron lineas duplicadas dentro del archivo aceptado.")
                    if (aceptadas['importe'].sum() == resumen_men['importe_total'].sum()) & (aceptadas['cantidad_validada'].sum() == resumen_men['unidades'].sum()):
                        print("Las unidades e importes de los resúmenes coinciden con el detalle aceptado.")
                        if (resumen_cat['importe_total'].sum() == resumen_men['importe_total'].sum()) & (resumen_cat['unidades'].sum() == resumen_men['unidades'].sum()):
                            print("Las sumas de cantidades e importes de los resumenes coinciden.")
                            importes_det = (aceptadas.groupby(aceptadas['fecha_validada'].dt.to_period('M'))['importe'].sum().values)
                            importes_cat = resumen_cat.groupby('periodo')['importe_total'].sum().values
                            importes_men = resumen_men['importe_total'].values
                            if (np.equal(importes_cat, importes_men).all() and np.equal(importes_cat, importes_det).all()):
                                print("Los importes por mes coinciden entre ambos reportes y el detalle")
                                unidades_det = (aceptadas.groupby(aceptadas['fecha_validada'].dt.to_period('M'))['cantidad_validada'].sum().values)
                                unidades_cat = resumen_cat.groupby('periodo')['unidades'].sum().values
                                unidades_men = resumen_men['unidades'].values
                                if (np.equal(unidades_det, unidades_men).all() and np.equal(unidades_men, unidades_cat).all()):
                                    print("Las unidades por mes coinciden entre ambos reportes y el detalle")
                                    aceptadas.to_csv('127_lineas_aceptadas.csv', index = False, encoding = 'utf-8')
                                    rechazadas.to_csv('127_lineas_excluidas.csv', index = False, encoding = 'utf-8')
                                    resumen_men.to_csv('127_resumen_mensual.csv', index = False, encoding = 'utf-8')
                                    resumen_cat.to_csv('127_resumen_categoria.csv', index = False, encoding = 'utf-8')
                                    plt.boxplot(aceptadas['importe'], tick_labels = ['importe'])
                                    plt.title("Caja de importes - Datos de práctica  \n(127_lineas_aceptadas.csv)")
                                    plt.ylabel("Importe (Unidades monetarias)")
                                    plt.tight_layout()
                                    plt.savefig("127_caja_importes_julio_agosto.png")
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
            print("El identificador de captura se repite para datos aceptados ni rechazados.")
    except FileNotFoundError:
        print("No se encontró el catalogo")
