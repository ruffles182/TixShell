import curses
from theme import theme

def format_estado(estado: str):
    if estado.lower() == "abierto":
        return "○", "warning"
    else:
        return "✓", "success"

def split_columns(stdscr, left_ratio=0.4):
    h, w = stdscr.getmaxyx()
    left_w = int(w * left_ratio)
    return {"left": (0, 0, h, left_w), "right": (0, left_w, h, w-left_w)}

def draw_ticket_list(stdscr, tickets, selected_idx, area):
    y, x, h, w = area
    for i, t in enumerate(tickets[:h]):
        icon, style = format_estado(t.estado)
        line = f"{t.numero} | {t.categoria[:10]} | {t.solicitante[:10]} | "
        if i == selected_idx:
            stdscr.addstr(y+i, x+1, line, curses.A_REVERSE)
            stdscr.addstr(icon, theme.get(style) | curses.A_REVERSE)
        else:
            stdscr.addstr(y+i, x+1, line)
            stdscr.addstr(icon, theme.get(style))

def draw_ticket_detail(stdscr, ticket, area):
    y, x, h, w = area
    if not ticket:
        stdscr.addstr(y, x, "No seleccionado")
        return
    stdscr.addstr(y, x, f"Ticket: {ticket.numero}", curses.A_BOLD)
    stdscr.addstr(y+1, x, f"Estado: {ticket.estado}")
    stdscr.addstr(y+2, x, f"Categoria: {ticket.categoria}")
    stdscr.addstr(y+3, x, f"Solicitante: {ticket.solicitante}")
    stdscr.addstr(y+5, x, "Descripcion:", curses.A_BOLD)
    stdscr.addstr(y+6, x, ticket.descripcion[:w-1])
    stdscr.addstr(y+8, x, "Notas:", curses.A_BOLD)
    stdscr.addstr(y+9, x, ticket.notas[:w-1])
    stdscr.addstr(y+h-2, x, "[e] editar notas | [c] cambiar estado", curses.A_DIM)