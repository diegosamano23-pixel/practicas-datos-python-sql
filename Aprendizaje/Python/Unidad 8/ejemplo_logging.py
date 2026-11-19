import logging
from uuid import uuid4

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

ejecucion_id = uuid4()

logging.info("[%s] Inicio de revisión del inventario", ejecucion_id)
logging.debug("[%s] Revisando columna cantidad", ejecucion_id)
logging.error("[%s] Falta la columna cantidad", ejecucion_id)
