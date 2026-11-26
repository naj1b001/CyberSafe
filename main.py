"""Cyber Cafe Quiz (CyberSafe) - A Python command-line quiz application

A command-line multiple-choice quiz about computers, the internet
and staying safe online, styled with ANSI colours.
"""

import os
import random
import sys
from dataclasses import dataclass
import questions


# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

LETTERS = "ABCD"
WIDTH = 60


# --------------------------------------------------
# COLOURS AND STYLING
# --------------------------------------------------

class C:
    """ANSI escape codes. Printing one changes the style of all text after it."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    # Text colours
    BLACK = "\033[30m"
    WHITE = "\033[97m"
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    GREY = "\033[90m"

    # Background colours (256-colour palette)
    BG_NAVY = "\033[48;5;17m"
    BG_TEAL = "\033[48;5;30m"
    BG_GREEN = "\033[48;5;34m"
    BG_YELLOW = "\033[48;5;220m"
    BG_RED = "\033[48;5;160m"


# Colours are switched off when output is not a real terminal
# (for example when redirected to a file) or when NO_COLOR is set.
COLOUR_ENABLED = sys.stdout.isatty() and "NO_COLOR" not in os.environ

DIFFICULTY_BG = {
    "Easy": C.BG_GREEN,
    "Medium": C.BG_YELLOW,
    "Hard": C.BG_RED,
}


def paint(text: str, *styles: str) -> str:
    """Wrap text in colour codes, then reset so the style doesn't leak."""
    if not COLOUR_ENABLED:
        return text
    return "".join(styles) + text + C.RESET


def setup_terminal() -> None:
    """Prepare the terminal: enable colours on Windows and use UTF-8."""
    if os.name == "nt":
        os.system("")  # switches on ANSI support in the Windows console
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, OSError):
        pass


def clear_screen() -> None:
    if COLOUR_ENABLED:
        print("\033[2J\033[H", end="")





# --------------------------------------------------
# DISPLAY HELPERS
# --------------------------------------------------

def banner(title: str, subtitle: str = "") -> None:
    """Print a full-width coloured header bar."""
    filler = " " if COLOUR_ENABLED else "="
    print(paint(filler * WIDTH, C.BG_NAVY))
    print(paint(title.center(WIDTH), C.BG_NAVY, C.BOLD, C.WHITE))
    if subtitle:
        print(paint(subtitle.center(WIDTH), C.BG_NAVY, C.CYAN))
    print(paint(filler * WIDTH, C.BG_NAVY))


def progress_bar(current: int, total: int, width: int = 24) -> str:
    filled = int(width * current / total)
    return paint("█" * filled, C.GREEN) + paint("░" * (width - filled), C.GREY)


def badge(text: str, *styles: str) -> str:
    return paint(f" {text} ", *styles)


def divider() -> str:
    return paint("─" * WIDTH, C.GREY)


def read_choice(prompt: str, valid: str) -> str:
    """Keep asking until the player enters one of the valid letters."""
    choice = input(prompt).strip().upper()
    while choice not in valid or len(choice) != 1:
        print(paint(f"  Invalid answer. Please choose from: {', '.join(valid)}.", C.RED))
        choice = input(prompt).strip().upper()
    return choice


# --------------------------------------------------
# QUIZ LOGIC
# --------------------------------------------------

def welcome(total_questions: int) -> str:
    clear_screen()
    banner("CYBER CAFE QUIZ", "Test your computer and internet knowledge")

    print()
    name = input(paint("  Enter your name: ", C.BOLD, C.YELLOW)).strip()
    while not name:
        print(paint("  Name cannot be empty.", C.RED))
        name = input(paint("  Enter your name: ", C.BOLD, C.YELLOW)).strip()

    print()
    print(paint(f"  Welcome, {name}!", C.BOLD, C.GREEN))
    print(f"  There are {total_questions} questions: "
          f"{badge('EASY', C.BG_GREEN, C.BOLD, C.WHITE)} "
          f"{badge('MEDIUM', C.BG_YELLOW, C.BOLD, C.BLACK)} "
          f"{badge('HARD', C.BG_RED, C.BOLD, C.WHITE)}")
    print("  Choose A, B, C or D for each one.\n")
    input(paint("  Press Enter to start...", C.DIM))
    return name


def ask_question(question: questions.Question, number: int, total: int,
                 score: int, player_name: str) -> bool:
    """Show one question and return True if answered correctly."""
    options = list(question.options)
    random.shuffle(options)

    clear_screen()
    banner("CYBER CAFE QUIZ", f"Player: {player_name}")
    print(f"\n  Question {number}/{total}  {progress_bar(number - 1, total)}"
          f"  Score: {paint(str(score), C.BOLD, C.GREEN)}")
    print(divider())

    diff_bg = DIFFICULTY_BG[question.difficulty]
    text_colour = C.BLACK if question.difficulty == "Medium" else C.WHITE
    print(f"\n  {badge(question.difficulty.upper(), diff_bg, C.BOLD, text_colour)}")
    print(f"\n  {paint(question.text, C.BOLD, C.WHITE)}\n")

    for letter, option in zip(LETTERS, options):
        print(f"   {badge(letter, C.BG_TEAL, C.BOLD, C.WHITE)}  {option}")

    print()
    choice = read_choice(paint("  Your answer ▸ ", C.BOLD, C.YELLOW), LETTERS)
    chosen_text = options[LETTERS.index(choice)]

    print()
    if chosen_text == question.answer:
        print(f"  {badge('✔ CORRECT', C.BG_GREEN, C.BOLD, C.WHITE)}  Well done!")
        is_correct = True
    else:
        correct_letter = LETTERS[options.index(question.answer)]
        print(f"  {badge('✘ INCORRECT', C.BG_RED, C.BOLD, C.WHITE)}  "
              f"The answer is {paint(correct_letter + '. ' + question.answer, C.BOLD, C.GREEN)}")
        is_correct = False

    print(paint(f"\n  Tip: {question.explanation}", C.CYAN))
    print()
    input(paint("  Press Enter to continue...", C.DIM))
    return is_correct


def get_feedback(percentage: float) -> tuple[str, str]:
    """Return a message and the colour used to display it."""
    if percentage >= 80:
        return "Excellent performance! You're a true tech pro.", C.GREEN
    if percentage >= 50:
        return "Good progress. Keep practising!", C.YELLOW
    return "You need more practice. Don't give up!", C.RED


def show_results(player_name: str, score: int, total: int,
                 breakdown: dict[str, list[int]]) -> None:
    percentage = score / total * 100
    message, colour = get_feedback(percentage)

    clear_screen()
    banner("FINAL RESULTS", f"Player: {player_name}")

    print(f"\n  Score:       {paint(f'{score}/{total}', C.BOLD, colour)}"
          f"   ({percentage:.1f}%)")
    print(f"  Progress:    {progress_bar(score, total, 30)}")
    print(f"  Incorrect:   {total - score}")

    print(f"\n{divider()}")
    print(paint("  Results by difficulty", C.BOLD, C.WHITE))
    for level in ("Easy", "Medium", "Hard"):
        correct, asked = breakdown.get(level, [0, 0])
        label = badge(level.upper().ljust(6), DIFFICULTY_BG[level], C.BOLD,
                      C.BLACK if level == "Medium" else C.WHITE)
        print(f"   {label}  {correct}/{asked}")
    print(divider())

    print(f"\n  {paint(message, C.BOLD, colour)}\n")


def main() -> None:
    setup_terminal()
    total = len(questions.QUESTIONS)
    player_name = welcome(total)

    score = 0
    breakdown: dict[str, list[int]] = {}   # difficulty -> [correct, asked]

    for number, question in enumerate(questions.QUESTIONS, start=1):
        correct = ask_question(question, number, total, score, player_name)

        stats = breakdown.setdefault(question.difficulty, [0, 0])
        stats[1] += 1
        if correct:
            stats[0] += 1
            score += 1

    show_results(player_name, score, total, breakdown)
    print(paint("  Thank you for playing!\n", C.CYAN))


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print(paint("\n\n  Quiz cancelled. Goodbye!", C.YELLOW))