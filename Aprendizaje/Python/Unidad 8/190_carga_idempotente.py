from hashlib import sha256
import json
from tempfile import TemporaryDirectory
from pathlib import Path

def guardar_json_completo(destino, datos):
    destino.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destino.parent) as carpeta:
        temporal = Path(carpeta) / "salida.json"
        with open(temporal, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=2)
        temporal.replace(destino)

def aplanar_pedidos(datos):
    filas = []

    origen = datos.get("origen")
    if not origen:
        raise ValueError("Campo de origen sin datos")

    if "pedidos" not in datos:
        raise ValueError("Falta la clave pedidos")

    for pedido in datos["pedidos"]:
        pedido_id = pedido.get("pedido_id")
        if not pedido_id:
            raise ValueError("Campo de identificador de pedido sin datos")
        if "detalles" not in pedido:
            raise ValueError("Falta la clave detalles")

        canal = pedido.get("canal", "sin_canal")

        detalles = pedido.get("detalles", [])

        for detalle in detalles:
            producto_id = detalle.get("producto_id")
            if not producto_id:
                raise ValueError("Campo de ifentificador de producto sin datos")

            cantidad = detalle.get("cantidad")
            if cantidad is None:
                raise ValueError("Campo de cantidad sin datos")

            filas.append({
                "origen": origen,
                "pedido_id": pedido_id,
                "canal": canal,
                "producto_id": producto_id,
                "cantidad": cantidad,
            })

    return filas

def cargar_pedidos(archivo, ruta_estado):
    contenido_bytes = archivo.read_bytes()
    huella = sha256(contenido_bytes).hexdigest()

    if ruta_estado.exists():
        with open(ruta_estado, "r", encoding="utf-8") as archivo:
            estado = json.load(archivo)
    else:
        estado = {"huellas_procesadas":[], "filas":[]}
    huellas = estado["huellas_procesadas"]
    if huella in huellas:
        return False

    datos = json.loads(contenido_bytes)
    nuevas_filas = aplanar_pedidos(datos)

    estado["filas"].extend(nuevas_filas)
    estado["huellas_procesadas"].append(huella)

    guardar_json_completo(ruta_estado, estado)

    return True

if __name__ == "__main__":
    with TemporaryDirectory() as carpeta:
        carpeta_prueba = Path(carpeta)
        ruta_estado = carpeta_prueba / "estado.json"

        archivo_prueba = carpeta_prueba / "pedidos_prueba.json"
        json_valido = {
            "origen": "api_pedidos",
            "pedidos": [
                {
                    "pedido_id": "P101",
                    "canal": "web",
                    "detalles": [
                        {"producto_id": "A1", "cantidad": 2},
                        {"producto_id": "B2", "cantidad": 1}
                    ]
                },
                {
                    "pedido_id": "P102",
                    "detalles": [
                        {"producto_id": "C3", "cantidad": 4}
                    ]
                }
            ]
        }

        archivo_prueba = carpeta_prueba / "pedidos_bruto.json"
        archivo_prueba.write_text(json.dumps(json_valido, indent=2), encoding="utf-8")

        print("--- Demostración de Carga Idempotente ---")

        # Primera carga con el archivo original -> Debe devolver True
        res_1 = cargar_pedidos(archivo_prueba, ruta_estado)
        print(f"Primera carga (original): {res_1} (Esperado: True)")

        # 2. Verificar que el estado tenga exactamente tres filas y una huella, y guardar sus bytes
        with open(ruta_estado, "r", encoding="utf-8") as f:
            estado_cargado = json.load(f)

        print(f"Conteo en estado -> Filas: {len(estado_cargado['filas'])} (Esperado: 3) | Huellas: {len(estado_cargado['huellas_procesadas'])} (Esperado: 1)")

        # Guardar los bytes estables del estado correcto
        bytes_estado_correcto = ruta_estado.read_bytes()

        # 3. Pruebas posteriores:
        # A. Probar el archivo original otra vez (idempotencia -> debe devolver False y no alterar el estado)
        res_original_repetido = cargar_pedidos(archivo_prueba, ruta_estado)
        print(f"Reintento con archivo original: {res_original_repetido} (Esperado: False)")
        assert ruta_estado.read_bytes() == bytes_estado_correcto

        # B. Probar una copia con otro nombre pero idénticos bytes (misión huella repetida -> False)
        archivo_copia = carpeta_prueba / "copia_pedidos.json"
        archivo_copia.write_bytes(archivo_prueba.read_bytes())
        res_copia = cargar_pedidos(archivo_copia, ruta_estado)
        print(f"Carga con copia de otro nombre: {res_copia} (Esperado: False)")
        assert ruta_estado.read_bytes() == bytes_estado_correcto

        # C. Probar un JSON inválido (debe lanzar json.JSONDecodeError y dejar el estado intacto)
        archivo_invalido = carpeta_prueba / "invalido.json"
        archivo_invalido.write_text("{ contenido truncado y malformado ...", encoding="utf-8")

        try:
            cargar_pedidos(archivo_invalido, ruta_estado)
        except json.JSONDecodeError:
            print("JSONDecodeError capturado correctamente con el archivo inválido.")

        # Comprobar final que el estado sigue exactamente igual a los bytes guardados
        assert ruta_estado.read_bytes() == bytes_estado_correcto
        print("¡Todas las verificaciones de integridad y bytes pasaron con éxito!")
