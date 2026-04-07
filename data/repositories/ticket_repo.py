from data.db import get_connection
from data.models.ticket import Ticket

class TicketRepository:
    def __init__(self):
        self.conn = get_connection()
        self.init_table()

    def init_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT,
                hora TEXT,
                numero TEXT,
                solicitante TEXT,
                estado TEXT,
                categoria TEXT,
                descripcion TEXT,
                notas TEXT
            )
        """)
        self.conn.commit()

    def create(self, ticket: Ticket):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO tickets (fecha, hora, numero, solicitante, estado, categoria, descripcion, notas)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (ticket.fecha, ticket.hora, ticket.numero, ticket.solicitante,
              ticket.estado, ticket.categoria, ticket.descripcion, ticket.notas))
        self.conn.commit()

    def update(self, ticket: Ticket):
        cursor = self.conn.cursor()
        cursor.execute("""
            UPDATE tickets
            SET estado=?, notas=?
            WHERE id=?
        """, (ticket.estado, ticket.notas, ticket.id))
        self.conn.commit()

    def get_all(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM tickets ORDER BY id")
        rows = cursor.fetchall()
        tickets = []
        for r in rows:
            tickets.append(Ticket(
                id=r["id"], fecha=r["fecha"], hora=r["hora"], numero=r["numero"],
                solicitante=r["solicitante"], estado=r["estado"], categoria=r["categoria"],
                descripcion=r["descripcion"], notas=r["notas"] or ""
            ))
        return tickets