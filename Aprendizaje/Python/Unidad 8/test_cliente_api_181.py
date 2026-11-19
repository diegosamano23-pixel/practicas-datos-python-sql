from io import BytesIO
from urllib.error import HTTPError
import urllib.request
import pytest
from cliente_api_181 import consultar_pedidos

URL_PRUEBA = "https://ejemplo.invalid/pedidos"

def test_token_configurado(monkeypatch):
    def abrir_simulado(peticion, timeout):
        assert peticion.get_header("Authorization") == "Bearer token_de_prueba"
        assert timeout == 5
        return BytesIO(b'{"pedidos":[101]}')

    monkeypatch.setenv("PEDIDOS_TOKEN", "token_de_prueba")
    monkeypatch.setattr(urllib.request, "urlopen", abrir_simulado)

    assert consultar_pedidos(URL_PRUEBA) == {"pedidos":[101]}

def test_token_ausente(monkeypatch):
    def abrir_simulado_fallo(*args, **kwargs):
        raise AssertionError("No debería llamarse urlopen si el token falta")

    monkeypatch.delenv("PEDIDOS_TOKEN", raising=False)
    monkeypatch.setattr(urllib.request, "urlopen", abrir_simulado_fallo)

    with pytest.raises(ValueError):
        consultar_pedidos(URL_PRUEBA)

def test_http_401(monkeypatch):
    def abrir_simulado_401(peticion, timeout):
        raise HTTPError(peticion.full_url, 401, "Unauthorized", None, None)

    monkeypatch.setenv("PEDIDOS_TOKEN", "token_de_prueba")
    monkeypatch.setattr(urllib.request, "urlopen", abrir_simulado_401)

    with pytest.raises(HTTPError) as error:
        consultar_pedidos(URL_PRUEBA)

    assert error.value.code == 401
