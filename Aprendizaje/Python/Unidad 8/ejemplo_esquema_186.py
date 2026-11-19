def proyectar_contacto(registro):
    campos_destino = ("nombre", "pais")
    extras = [campo for campo in registro if campo not in campos_destino]
    contacto = {
        "nombre": registro["nombre"],
        "pais": registro.get("pais", "sin_pais"),
    }
    return contacto, extras


original = {"nombre": "Ana", "campana": "verano"}
contacto, extras = proyectar_contacto(original)
print(contacto)
print(extras)
print(original)
