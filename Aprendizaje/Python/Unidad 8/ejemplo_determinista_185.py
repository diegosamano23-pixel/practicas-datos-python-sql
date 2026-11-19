def limpiar_ciudad(registro):
    limpio = registro.copy()
    ciudad = limpio.get("ciudad")
    limpio["ciudad"] = (ciudad or "").strip().lower() or "sin_ciudad"
    return limpio


original = {"cliente": "Ana", "ciudad": "  Culiacán  "}
limpio = limpiar_ciudad(original)

print(repr(original["ciudad"]))
print(limpio["ciudad"])
print(limpiar_ciudad(limpio) == limpio)
