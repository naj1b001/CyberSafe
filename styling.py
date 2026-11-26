import os
import sys
import styling
import questions
def styling() -> None:
    setup_terminal()
    total = len(questions.QUESTIONS)
    player_name = welcome(total)

    score = 0
    breakdown: dict[str, list[int]] = {}   # difficulty -> [correct, asked]

    for number, question in enumerate(questions.QUESTIONS, start=1):
        correct = questions.ask_question(question, number, total, score, player_name)

        stats = breakdown.setdefault(question.difficulty, [0, 0])
        stats[1] += 1
        if correct:
            stats[0] += 1
            score += 1

    show_results(player_name, score, total, breakdown)
    print(paint("  Thank you for playing!\n", C.CYAN))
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


def welcome(total: int) -> str:
    """Introduce the quiz and return the player's name."""
    print(paint("\n  Welcome to CyberSafe!", C.BOLD, C.CYAN))
    print(paint(f"  There are {total} questions.\n", C.GREY))
    player_name = input("  What is your name? ").strip()
    return player_name or "Player"


def show_results(
    player_name: str, score: int, total: int, breakdown: dict[str, list[int]]
) -> None:
    """Display the player's final score and results by difficulty."""
    print(paint(f"\n  Results for {player_name}", C.BOLD, C.CYAN))
    print(paint(f"  Final score: {score}/{total}", C.BOLD))
    for difficulty, (correct, asked) in breakdown.items():
        print(f"  {difficulty}: {correct}/{asked} correct")
