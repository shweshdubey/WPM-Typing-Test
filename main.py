import curses
from curses import wrapper
import time
import random


def start_screen(stdscr):
    stdscr.clear()
    stdscr.addstr(0, 0, "Welcome to the Speed Typing Test!")
    stdscr.addstr(1, 0, "Press any key to begin!")
    stdscr.refresh()
    stdscr.getch()


def display_text(stdscr, target, current, wpm=0):
    for i, char in enumerate(target):

        # Not typed yet
        if i >= len(current):
            color = curses.color_pair(3)

        # Correct
        elif current[i] == char:
            color = curses.color_pair(1)

        # Wrong
        else:
            color = curses.color_pair(2)

        # Draw the character
        stdscr.addstr(0, i, char, color)

    # Underline ONLY the character currently being typed
    if len(current) < len(target):
        i = len(current)
        stdscr.addstr(
            0,
            i,
            target[i],
            curses.color_pair(3) | curses.A_UNDERLINE
        )

    stdscr.addstr(2, 0, f"WPM: {wpm}")


def load_text():
    with open("text.txt", "r") as f:
        lines = f.readlines()
        return random.choice(lines).strip()


def wpm_test(stdscr):
    target_text = load_text()
    current_text = []

    start_time = time.time()
    wpm = 0

    stdscr.nodelay(True)

    while True:

        time_elapsed = max(time.time() - start_time, 1)

        wpm = round(
            (len(current_text) / (time_elapsed / 60)) / 5
        )

        stdscr.clear()

        display_text(
            stdscr,
            target_text,
            current_text,
            wpm
        )

        stdscr.addstr(
            3,
            0,
            "Press ENTER to finish | ESC to cancel"
        )

        stdscr.refresh()

        # Automatically finish if entire text is typed
        if "".join(current_text) == target_text:
            break

        try:
            key = stdscr.getkey()
        except:
            continue

        # ENTER = finish test
        if key in ("\n", "\r", "KEY_ENTER"):
            break

        # ESC = cancel
        if key == "\x1b":
            return None

        # BACKSPACE
        if key in ("KEY_BACKSPACE", "\b", "\x7f"):
            if current_text:
                current_text.pop()

        # Normal character
        elif len(key) == 1 and len(current_text) < len(target_text):
            current_text.append(key)

    stdscr.nodelay(False)

    # Final score
    time_elapsed = max(time.time() - start_time, 1)

    wpm = round(
        (len(current_text) / (time_elapsed / 60)) / 5
    )

    correct = sum(
        1 for i, char in enumerate(current_text)
        if i < len(target_text) and char == target_text[i]
    )

    accuracy = round(
        (correct / len(current_text)) * 100
    ) if current_text else 0

    return wpm, accuracy


def main(stdscr):


    # Correct = Green
    curses.init_pair(
        1,
        curses.COLOR_YELLOW,
        curses.COLOR_BLACK
    )

    # Wrong = Red
    curses.init_pair(
        2,
        curses.COLOR_RED,
        curses.COLOR_BLACK
    )

    # Not typed = White
    curses.init_pair(
        3,
        curses.COLOR_WHITE,
        curses.COLOR_BLACK
    )

    start_screen(stdscr)

    while True:

        result = wpm_test(stdscr)

        if result is None:
            break

        wpm, accuracy = result

        stdscr.clear()

        stdscr.addstr(
            0,
            0,
            "Typing Test Complete!"
        )

        stdscr.addstr(
            2,
            0,
            f"WPM: {wpm}"
        )

        stdscr.addstr(
            3,
            0,
            f"Accuracy: {accuracy}%"
        )

        stdscr.addstr(
            5,
            0,
            "Press any key to try again."
        )

        stdscr.addstr(
            6,
            0,
            "Press ESC to exit."
        )

        stdscr.refresh()

        key = stdscr.getkey()

        if key == "\x1b":
            break


wrapper(main)