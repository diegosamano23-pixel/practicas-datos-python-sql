import pandas as pd
import matplotlib.pyplot as plt

try:
    ventas = pd.read_csv('126_ventas_sucursal.csv')
    ventas['fecha'] = pd.to_datetime(ventas['fecha'], format='%Y-%m-%d', errors="coerce")
    ventas['categoria_limpia'] = ventas['categoria'].str.strip().str.upper()
    ventas['periodo'] = ventas['fecha'].dt.to_period('M')
    condicion = (ventas['fecha'] >= '2026-07-01') & (ventas['fecha']<'2026-08-01')
    aceptadas = ventas[condicion]
    rechazadas = ventas[~condicion]
    filtro = (aceptadas['pedido_id']==105) & (aceptadas['importe'] == 330)
    ventas_duplicadas = aceptadas[aceptadas.duplicated('pedido_id', keep=False)]
    ventas_aceptadas = aceptadas[~filtro]
    ventas_rechazadas = pd.concat([rechazadas, aceptadas[filtro]], ignore_index= True)
    ventas_rechazadas.loc[ventas_rechazadas['pedido_id'] == 105, 'motivo_exclusion'] = "Existe evidencia de venta por un importe de $300"
    ventas_rechazadas.loc[ventas_rechazadas['pedido_id'] == 111, 'motivo_exclusion'] = "Venta no perteneciente al mes de julio"
    if len(ventas_aceptadas) + len(ventas_rechazadas) == len(ventas):
        print("La suma de filas de ventas aceptadas más rechazadas es igual al del archivo original")
        print("Archivo original: \n", ventas)
        print("Ventas aceptadas: \n", ventas_aceptadas)
        print("Ventas rechazadas: \n", ventas_rechazadas)
        ventas_acep_dup = ventas_aceptadas.duplicated('pedido_id', keep=False)
        if len(ventas_aceptadas[ventas_acep_dup]) != 0:
            print("Se encontraron ventas duplicadas en el archivo.")
        else:
            registros = len(ventas_aceptadas)
            importe_total = ventas_aceptadas['importe'].sum()
            reporte_mensual = ventas_aceptadas.sort_values('fecha', ascending=True)
            reporte_gral = pd.DataFrame([{"registros": registros, "importe_total":importe_total}])
            print("Reporte general del mes: \n", reporte_gral)
            print("Reporte mensual: \n", reporte_mensual)
            reporte_cat = ventas_aceptadas.groupby('categoria_limpia', as_index=False).agg(
                registros = ('importe', 'count'),
                importe_total = ('importe', 'sum')
            )
            print("Reporte por categorías: \n", reporte_cat)
            if ventas_aceptadas['importe'].sum() == reporte_cat['importe_total'].sum():
                print("Coinciden la suma de los importes - ventas aceptadas con ventas aceptadas por categoría")
                reporte_mensual.to_csv('126_ventas_julio_revisadas.csv', index=False, encoding='utf-8')
                ventas_rechazadas.to_csv('126_filas_excluidas.csv', index=False, encoding='utf-8')
                reporte_cat.to_csv('126_resumen_categoria.csv', index=False, encoding='utf-8')

                plt.boxplot(ventas_aceptadas['importe'], tick_labels = ['importe'])
                plt.title("Caja de importes - Datos de práctica  \n(126_ventas_julio_revisadas.csv)")
                plt.ylabel("Importe (Unidades monetarias)")
                plt.tight_layout()
                plt.savefig("126_caja_importes_julio.png")
                plt.show()
            else:
                print("No coinciden la suma de los importes - ventas aceptadas con ventas aceptadas por categoría")
    else:
        print("Registros no coinciden")

except FileNotFoundError:
    print("No se encontró el archivo")
