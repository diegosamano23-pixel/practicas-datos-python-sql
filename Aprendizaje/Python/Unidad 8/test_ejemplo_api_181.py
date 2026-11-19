import json
import os
import urllib.request
from io import BytesIO


def leer_estado():
    formato = os.getenv("DEMO_FORMATO", "application/json")
    peticion = urllib.request.Request(
        "https://ejemplo.invalid/estado",
        headers={"Accept": formato},
    )
    with urllib.request.urlopen(peticion, timeout=3) as respuesta:
        return json.load(respuesta)


def test_estado(monkeypatch):
    def abrir_simulado(peticion, timeout):
        assert peticion.get_header("Accept") == "application/vnd.demo+json"
        assert timeout == 3
        return BytesIO(b'{"estado": "activo"}')

    monkeypatch.setenv("DEMO_FORMATO", "application/vnd.demo+json")
    monkeypatch.setattr(urllib.request, "urlopen", abrir_simulado)
    assert leer_estado() == {"estado": "activo"}
