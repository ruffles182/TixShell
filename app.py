import curses
from core.router import Router
from ui.screens import screen_tickets, screen_edit_notes
from theme import theme
from data.repositories.ticket_repo import TicketRepository

def app(stdscr):
    curses.curs_set(0)
    theme.init()

    repo = TicketRepository()
    tickets = repo.get_all()
    screens = {
        "tickets": screen_tickets,
        "edit_notes": screen_edit_notes
    }

    # Inicializa state con tickets y seleccionados
    state = {"tickets": tickets, "selected": 0}

    router = Router(screens, "tickets")
    router.state = state  # <- importante!
    router.run(stdscr)

if __name__ == "__main__":
    curses.wrapper(app)