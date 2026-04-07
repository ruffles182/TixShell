class Router:
    def __init__(self, screens, start):
        self.screens = screens
        self.current = start
        self.state = {}

    def run(self, stdscr):
        while True:
            stdscr.clear()  # <--- limpia la pantalla
            screen_func = self.screens[self.current]
            new_state, next_screen = screen_func(stdscr, self.state)
            if new_state:
                self.state.update(new_state)
            stdscr.refresh()  # <--- actualiza pantalla

            if next_screen == "quit":
                break
            elif next_screen:
                self.current = next_screen