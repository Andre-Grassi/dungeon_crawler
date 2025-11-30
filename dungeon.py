import curses
import src.game.game_window as gw


def main():
    game_window = gw.GameWindow()

    try:
        game_window.stdscr.addstr(0, 0, "Welcome to the Dungeon Crawler!")
        game_window.stdscr.addstr(1, 0, "Press 'q' to quit.")
        game_window.stdscr.refresh()

        while True:
            key = game_window.stdscr.getch()
            if key == ord("q"):
                break
            game_window.stdscr.addstr(2, 0, f"You pressed: {chr(key)}   ")
            game_window.refresh()
    finally:
        game_window.close()


if __name__ == "__main__":
    main()
