from datetime import date, timedelta

marca = date.fromisoformat("2026-11-06")
inicio = marca - timedelta(days=2)

fecha_envio = date.fromisoformat("2026-11-04")
print(inicio)
print(fecha_envio >= inicio)
