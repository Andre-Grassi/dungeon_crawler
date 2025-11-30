import curses
from src.utils.path_util import get_project_root

WINDOW_WIDTH = 80
WINDOW_HEIGHT = 40


class GameWindow:
    def __init__(self):
        self.width = WINDOW_WIDTH
        self.height = WINDOW_HEIGHT
        stdscr = curses.initscr()
        curses.cbreak()
        stdscr.keypad(True)
        self.stdscr = stdscr
        # clamp to actual terminal size to avoid addch() out-of-bounds errors
        max_y, max_x = self.stdscr.getmaxyx()
        self.width = min(self.width, max_x)
        self.height = min(self.height, max_y)

        self.draw_border()

        # Write banner
        # Open banner_ascii.txt and read its contents
        project_root = get_project_root()
        banner_path = project_root / "assets" / "art" / "banner_ascii.txt"
        try:
            with open(banner_path, "r") as f:
                banner_lines = f.readlines()
            for i, line in enumerate(banner_lines):
                if i + 2 < self.height - 1:
                    self.add_str(i + 2, 2, line.rstrip())
        except FileNotFoundError:
            self.add_str(2, 2, "Dungeon Crawler")

    def close(self):
        curses.nocbreak()
        self.stdscr.keypad(False)
        curses.endwin()

    def refresh(self):
        # draw first, then refresh the screen
        self.draw_border()
        self.stdscr.refresh()

    def draw_border(self):
        # Guard addch calls against curses.error when terminal is small
        for x in range(self.width):
            try:
                self.stdscr.addch(0, x, "#")
            except curses.error:
                pass
            try:
                self.stdscr.addch(self.height - 1, x, "#")
            except curses.error:
                pass
        for y in range(self.height):
            try:
                self.stdscr.addch(y, 0, "#")
            except curses.error:
                pass
            try:
                self.stdscr.addch(y, self.width - 1, "#")
            except curses.error:
                pass

    def add_str(self, y, x, string):
        # Offset by 1 to avoid overwriting border
        y += 1
        x += 1
        try:
            self.stdscr.addstr(y, x, string)
        except curses.error:
            pass
