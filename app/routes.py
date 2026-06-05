import json
from pathlib import Path

from flask import Blueprint, jsonify, request

from .models import Cliente
from .validators import validate_email, validate_phone, validate_rfc

clientes_bp = Blueprint("clientes", __name__)

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "clientes.json"


def load_clientes() -> list[dict]:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def save_clientes(clientes: list[dict]) -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(
        json.dumps(clientes, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def next_id(clientes: list[dict]) -> int:
    if not clientes:
        return 1
    return max(cliente["id"] for cliente in clientes) + 1


def validate_payload(data: dict) -> tuple[bool, str]:
    required_fields = ["nombre", "email", "rfc", "telefono"]
    for field in required_fields:
        if field not in data or not str(data[field]).strip():
            return False, f"El campo '{field}' es obligatorio."

    if not validate_email(data["email"]):
        return False, "El email no tiene un formato válido."

    if not validate_rfc(data["rfc"]):
        return False, "El RFC no tiene un formato válido."

    if not validate_phone(data["telefono"]):
        return False, "El teléfono debe contener 10 dígitos."

    return True, ""


@clientes_bp.get("/clientes")
def listar_clientes():
    return jsonify(load_clientes()), 200


@clientes_bp.post("/clientes")
def crear_cliente():
    data = request.get_json(silent=True) or {}
    is_valid, message = validate_payload(data)
    if not is_valid:
        return jsonify({"error": message}), 400

    clientes = load_clientes()
    nuevo_cliente = Cliente(
        id=next_id(clientes),
        nombre=data["nombre"].strip(),
        email=data["email"].strip(),
        rfc=data["rfc"].strip().upper(),
        telefono=data["telefono"].strip(),
    ).to_dict()

    clientes.append(nuevo_cliente)
    save_clientes(clientes)
    return jsonify(nuevo_cliente), 201


@clientes_bp.get("/clientes/<int:cliente_id>")
def obtener_cliente(cliente_id: int):
    clientes = load_clientes()

    cliente = next(
        (item for item in clientes if item["id"] == cliente_id),
        None,
    )

    if cliente is None:
        return jsonify({"error": "Cliente no encontrado."}), 404

    return jsonify(cliente), 200


@clientes_bp.put("/clientes/<int:cliente_id>")
def actualizar_cliente(cliente_id: int):
    data = request.get_json(silent=True) or {}
    is_valid, message = validate_payload(data)
    if not is_valid:
        return jsonify({"error": message}), 400

    clientes = load_clientes()
    for index, cliente in enumerate(clientes):
        if cliente["id"] == cliente_id:
            clientes[index] = Cliente(
                id=cliente_id,
                nombre=data["nombre"].strip(),
                email=data["email"].strip(),
                rfc=data["rfc"].strip().upper(),
                telefono=data["telefono"].strip(),
            ).to_dict()
            save_clientes(clientes)
            return jsonify(clientes[index]), 200

    return jsonify({"error": "Cliente no encontrado."}), 404


@clientes_bp.delete("/clientes/<int:cliente_id>")
def eliminar_cliente(cliente_id: int):
    clientes = load_clientes()
    cliente = next(
        (item for item in clientes if item["id"] == cliente_id),
        None,
    )

    if cliente is None:
        return jsonify({"error": "Cliente no encontrado."}), 404

    clientes = [item for item in clientes if item["id"] != cliente_id]
    save_clientes(clientes)
    return jsonify({"message": "Cliente eliminado correctamente."}), 200
