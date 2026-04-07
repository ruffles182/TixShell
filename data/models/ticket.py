from dataclasses import dataclass

@dataclass
class Ticket:
    id: int | None
    fecha: str
    hora: str
    numero: str
    solicitante: str
    estado: str       # "abierto" | "cerrado"
    categoria: str
    descripcion: str
    notas: str        # editable