import curses
from ui.components import draw_ticket_list, draw_ticket_detail, split_columns

def screen_tickets(stdscr, state):
    stdscr.nodelay(False)
    tickets = state.get("tickets", [])
    selected = state.get("selected", 0)
    layout = split_columns(stdscr)

    draw_ticket_list(stdscr, tickets, selected, layout["left"])
    draw_ticket_detail(stdscr, tickets[selected] if tickets else None, layout["right"])

    key = stdscr.getch()
    if key == curses.KEY_UP:
        selected = max(0, selected-1)
    elif key == curses.KEY_DOWN:
        selected = min(len(tickets)-1, selected+1)
    elif key == ord("e") and tickets:
        return {"edit_ticket": tickets[selected]}, "edit_notes"
    elif key == ord("c") and tickets:
        ticket = tickets[selected]
        ticket.estado = "cerrado" if ticket.estado == "abierto" else "abierto"
        return {"selected": selected}, None
    elif key == ord("q"):
        return state, "quit"

    return {"selected": selected}, None

def screen_edit_notes(stdscr, state):
    ticket = state.get("edit_ticket")
    if not ticket:
        return state, "tickets"

    stdscr.clear()
    stdscr.addstr(0, 0, f"Editando notas de {ticket.numero}")
    curses.echo()
    stdscr.addstr(2, 0, "Notas: ")
    notas = stdscr.getstr(3, 0, 200).decode()
    curses.noecho()

    ticket.notas = notas
    return {"edit_ticket": None}, "tickets"