import pandas as pd

try:
    resumen = pd.read_csv('resumen_diario_diferencias.csv')
    resumen['fecha'] = pd.to_datetime(
        resumen['fecha'],
        format='%Y-%m-%d',
        errors='coerce'
    )
    resumen['anio'] = resumen['fecha'].dt.year
    resumen['mes'] = resumen['fecha'].dt.month
    resumen['dia'] = resumen['fecha'].dt.day
    print(resumen)
    print(resumen.dtypes)
    meses = {
    "1": "Enero", "2": "Febrero", "3": "Marzo", "4": "Abril",
    "5": "Mayo", "6": "Junio", "7": "Julio", "8": "Agosto",
    "9": "Septiembre", "10": "Octubre", "11": "Noviembre", "12": "Diciembre"
    }
    print("Seleccione un mes:")
    for num, nombre in meses.items():
        print(f"[{num}] {nombre}")
    mes = input("Ingrese el número del mes: ")
    anio = input("Ingrese el año: ")
    if mes in meses:
        mes = int(mes)
    else:
        print("Mes no válido.")
        mes = False
    try:
        anio = int(anio)
    except ValueError:
        anio = False
        print("No se ingresó un año válido.")

    if mes != False and anio != False:
        condicion = (resumen['mes'] == mes) & (resumen['anio'] == anio)
        print(resumen[condicion])
        print(resumen[condicion]['importe'].sum())
        resumen.to_csv(
            'resumen_componentes_fecha.csv',
            index=False,
            encoding='utf-8'
        )

except FileNotFoundError:
    print("Archivo no encontrado")
