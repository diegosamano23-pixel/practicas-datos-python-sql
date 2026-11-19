paginas_colores = {
    "/colores?pagina=1": {"items": ["azul"], "next": "/colores?pagina=2"},
    "/colores?pagina=2": {"items": ["verde"], "next": None},
}

pagina = paginas_colores["/colores?pagina=1"]
print(pagina["items"])

siguiente = pagina["next"]
if siguiente is not None:
    pagina = paginas_colores[siguiente]
    print(pagina["items"])
    print(pagina["next"])
