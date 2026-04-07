from datetime import datetime
from data.models.ticket import Ticket
from data.repositories.ticket_repo import TicketRepository

repo = TicketRepository()

tickets = [
    Ticket(id=None, fecha="2026-04-06", hora="09:15", numero="001", solicitante="Juan", estado="abierto",
           categoria="PC", descripcion="La PC no enciende.", notas=""),
    Ticket(id=None, fecha="2026-04-06", hora="10:00", numero="002", solicitante="Ana", estado="cerrado",
           categoria="Red", descripcion="El internet está caído en oficina.", notas="Conectado de nuevo."),
    Ticket(id=None, fecha="2026-04-06", hora="11:30", numero="003", solicitante="Luis", estado="abierto",
           categoria="Impresora", descripcion="La impresora imprime con manchas.", notas=""),
    Ticket(id=None, fecha="2026-04-06", hora="13:45", numero="004", solicitante="Pablo", estado="cerrado",
           categoria="PC", descripcion="Actualización de software requerida.", notas="Actualizado con éxito."),
    Ticket(id=None, fecha="2026-04-06", hora="15:20", numero="005", solicitante="Agustín", estado="abierto",
           categoria="Red", descripcion="VPN no conecta desde casa.", notas=""),
]

for t in tickets:
    repo.create(t)

print("5 tickets de ejemplo creados con éxito.")