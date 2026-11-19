from pathlib import Path
from tempfile import TemporaryDirectory
import json
import csv
import logging
from time import perf_counter
from uuid import uuid4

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

def transformar_filas(filas):
    limpias = []
    vistos = set()

    for fila in filas:
        fila_limpia = fila.copy()
        origen = fila_limpia.get("origen")
        fila_limpia["origen"] = (origen or "").strip().lower() or ""
        canal = fila_limpia.get("canal")
        fila_limpia["canal"] = (canal or "").strip().lower() or "sin_canal"
        pedido_id = fila_limpia.get("pedido_id")
        fila_limpia["pedido_id"] = (pedido_id or "").strip().upper() or ""
        producto_id = fila_limpia.get("producto_id")
        fila_limpia["producto_id"] = (producto_id or "").strip().upper() or ""
        cantidad = fila_limpia.get("cantidad")
        fila_limpia["cantidad"] = cantidad

        clave_unica = (
                fila_limpia.get("origen"),
                fila_limpia.get("pedido_id"),
                fila_limpia.get("canal"),
                fila_limpia.get("producto_id"),
                fila_limpia.get("cantidad")
            )
        if clave_unica not in vistos:
            vistos.add(clave_unica)
            limpias.append(fila_limpia)
    return limpias

def guardar_json_completo(destino, datos):
    destino.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destino.parent) as carpeta:
        temporal = Path(carpeta) / "salida.json"
        with open(temporal, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=2)
        temporal.replace(destino)

def leer_ventas_csv(ruta_csv):
    filas = []
    with open(ruta_csv, "r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            diccionario = {
                "origen": "archivo_sucursal",
                "pedido_id": fila["pedido_id"],
                "canal": fila["canal"],
                "producto_id": fila["producto_id"],
                "cantidad": int(fila["cantidad"])
            }
            filas.append(diccionario)
    return filas

def ejecutar_pipeline(ruta_bruta, ruta_csv, ruta_final, simular_fallo=False):
    with open(ruta_bruta, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    filas_json = aplanar_pedidos(datos)
    filas_csv = leer_ventas_csv(ruta_csv)
    filas_combinadas = filas_json + filas_csv
    filas_limpias = transformar_filas(filas_combinadas)
    if simular_fallo:
        raise OSError("Falla temporal encontrada")
    guardar_json_completo(ruta_final, filas_limpias)
    with open(ruta_final, "r", encoding="utf-8") as archivo_final:
        datos_leidos = json.load(archivo_final)
    if datos_leidos != filas_limpias:
        raise ValueError("El contenido del archivo final no coincide con las filas transformadas")
    return {
        "filas_json": len(filas_json),
        "filas_csv": len(filas_csv),
        "filas_procesadas": len(filas_combinadas),
        "filas_cargadas": len(datos_leidos),
        "ruta_final": str(ruta_final),
    }

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )
    ejecucion_id = uuid4()
    inicio = perf_counter()

    carpeta = Path(__file__).resolve().parent
    fecha = "2026-11-11"

    ruta_bruta = carpeta / f"188_datos/bruto/fecha={fecha}/pedidos.json"
    ruta_csv = carpeta / "199_datos/bruto/ventas_sucursal.csv"
    ruta_final = carpeta / f"199_datos/procesado/fecha={fecha}/filas.json"

    logging.info("[%s] Inicio del pipeline para fecha: %s", ejecucion_id, fecha)

    try:
        resumen = ejecutar_pipeline(ruta_bruta, ruta_csv, ruta_final, simular_fallo=False)
    except (OSError, ValueError, KeyError) as error:
        logging.error("[%s] Error en el pipeline: %s", ejecucion_id, error)
        raise SystemExit(1)

    duracion = perf_counter() - inicio
    logging.info(
        "[%s] Fin del pipeline | filas_json=%s -- filas_csv=%s -- filas_cargadas=%s -- ruta_final=%s -- duracion=%.3f s",
        ejecucion_id,
        resumen["filas_json"],
        resumen["filas_csv"],
        resumen["filas_cargadas"],
        resumen["ruta_final"],
        duracion
    )

    # antes = ruta_final.read_bytes()

    # try:
    #     ejecutar_pipeline(ruta_bruta, ruta_csv, ruta_final, simular_fallo=True)
    # except OSError as error:
    #     print("Fallo capturado: ", error)

    # despues = ruta_final.read_bytes()
    # print("Archivo intacto tras el fallo: ", antes == despues)

    # resumen = ejecutar_pipeline(ruta_bruta, ruta_csv, ruta_final, simular_fallo=False)
    # print(resumen)

    # with open(ruta_final, "r", encoding="utf-8") as archivo_final:
    #     filas_finales = json.load(archivo_final)

    # claves_unicas = {
    #     (fila["origen"], fila["pedido_id"], fila["producto_id"])
    #     for fila in filas_finales
    # }

    # print(f"Claves únicas: {len(claves_unicas)} | Filas cargadas: {len(filas_finales)}")
