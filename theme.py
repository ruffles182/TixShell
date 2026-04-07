import curses

class Theme:
    def __init__(self):
        self.styles = {}

    def init(self):
        curses.start_color()
        curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_GREEN, curses.COLOR_BLACK)  # cerrado
        curses.init_pair(4, curses.COLOR_YELLOW, curses.COLOR_BLACK) # abierto

        self.styles = {
            "text": curses.color_pair(1),
            "title": curses.color_pair(2) | curses.A_BOLD,
            "muted": curses.A_DIM,
            "success": curses.color_pair(3) | curses.A_BOLD,
            "warning": curses.color_pair(4) | curses.A_BOLD,
        }

    def get(self, name: str):
        return self.styles.get(name, curses.A_NORMAL)

theme = Theme()