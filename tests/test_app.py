import json

import pytest

from app.main import create_app
from app.routes import DATA_FILE


@pytest.fixture
def client():
    app = create_app()
    app.config.update({"TESTING": True})

    original_data = DATA_FILE.read_text(encoding="utf-8")

    DATA_FILE.write_text("[]", encoding="utf-8")

    with app.test_client() as test_client:
        yield test_client

    DATA_FILE.write_text(original_data, encoding="utf-8")


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_crear_cliente_valido(client):
    payload = {
        "nombre": "Juan Pérez",
        "email": "juan@email.com",
        "rfc": "JUAP900101ABC",
        "telefono": "8123456789",
    }

    response = client.post(
        "/api/clientes",
        data=json.dumps(payload),
        content_type="application/json",
    )

    data = response.get_json()

    assert response.status_code == 201
    assert data["nombre"] == "Juan Pérez"
    assert data["email"] == "juan@email.com"
    assert data["rfc"] == "JUAP900101ABC"


def test_listar_clientes(client):
    payload = {
        "nombre": "Juan Pérez",
        "email": "juan@email.com",
        "rfc": "JUAP900101ABC",
        "telefono": "8123456789",
    }

    client.post(
        "/api/clientes",
        data=json.dumps(payload),
        content_type="application/json",
    )

    response = client.get("/api/clientes")
    data = response.get_json()

    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["nombre"] == "Juan Pérez"


def test_obtener_cliente_por_id(client):
    payload = {
        "nombre": "Juan Pérez",
        "email": "juan@email.com",
        "rfc": "JUAP900101ABC",
        "telefono": "8123456789",
    }

    create_response = client.post(
        "/api/clientes",
        data=json.dumps(payload),
        content_type="application/json",
    )

    cliente_id = create_response.get_json()["id"]

    response = client.get(f"/api/clientes/{cliente_id}")
    data = response.get_json()

    assert response.status_code == 200
    assert data["id"] == cliente_id
    assert data["nombre"] == "Juan Pérez"


def test_rfc_invalido_debe_fallar(client):
    payload = {
        "nombre": "Juan Pérez",
        "email": "juan@email.com",
        "rfc": "RFCINVALIDO",
        "telefono": "8123456789",
    }

    response = client.post(
        "/api/clientes",
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert response.status_code == 400
    assert "RFC" in response.get_json()["error"]


def test_actualizar_cliente(client):
    payload = {
        "nombre": "Juan Pérez",
        "email": "juan@email.com",
        "rfc": "JUAP900101ABC",
        "telefono": "8123456789",
    }

    create_response = client.post(
        "/api/clientes",
        data=json.dumps(payload),
        content_type="application/json",
    )

    cliente_id = create_response.get_json()["id"]

    update_payload = {
        "nombre": "Juan Pérez Actualizado",
        "email": "juan.actualizado@email.com",
        "rfc": "JUAP900101ABC",
        "telefono": "8188889999",
    }

    response = client.put(
        f"/api/clientes/{cliente_id}",
        data=json.dumps(update_payload),
        content_type="application/json",
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["nombre"] == "Juan Pérez Actualizado"
    assert data["telefono"] == "8188889999"


def test_eliminar_cliente(client):
    payload = {
        "nombre": "Juan Pérez",
        "email": "juan@email.com",
        "rfc": "JUAP900101ABC",
        "telefono": "8123456789",
    }

    create_response = client.post(
        "/api/clientes",
        data=json.dumps(payload),
        content_type="application/json",
    )

    cliente_id = create_response.get_json()["id"]

    response = client.delete(f"/api/clientes/{cliente_id}")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Cliente eliminado correctamente."
