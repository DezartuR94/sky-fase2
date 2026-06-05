from dataclasses import dataclass, asdict


@dataclass
class Cliente:
    id: int
    nombre: str
    email: str
    rfc: str
    telefono: str

    def to_dict(self) -> dict:
        return asdict(self)
