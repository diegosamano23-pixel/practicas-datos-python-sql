import pandas as pd

try:
    ventas_a = pd.read_csv('ventas_lote_a.csv')
    ventas_a['origen'] = 'ventas_lote_a.csv'
    ventas_b = pd.read_csv('ventas_lote_b.csv')
    ventas_b['origen'] = 'ventas_lote_b.csv'
    ventas = pd.concat([ventas_a, ventas_b], ignore_index=True)
    print(ventas)
    print(ventas.shape[0])
    print(f"La suma del importe total con elementos duplicados es de: ${ventas['importe'].sum()}")
    ventas_duplicadas = ventas.duplicated(keep=False, subset=('pedido_id', 'fecha', 'importe'))
    print(ventas[ventas_duplicadas])
    ventas_sin_dup = ventas.drop_duplicates(subset=('pedido_id', 'fecha', 'importe'))
    print(ventas_sin_dup)
    print(ventas_sin_dup.shape[0])
    print(f"La suma del importe total sin elementos duplicados es de: ${ventas_sin_dup['importe'].sum()}")
    ventas.to_csv('ventas_concatenadas.csv', index=False, encoding='utf-8')
    ventas_sin_dup.to_csv('ventas_consolidadas.csv', index=False, encoding='utf-8')
except FileNotFoundError:
    print('Archivo(s) no encontrado(s)')
