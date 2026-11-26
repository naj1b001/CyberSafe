import os
import sys


# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

WIDTH = 60


# --------------------------------------------------
# COLOURS AND STYLING
# --------------------------------------------------

class C:
    """ANSI escape codes for terminal styling."""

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

    # Background colours
    BG_NAVY = "\033[48;5;17m"
    BG_TEAL = "\033[48;5;30m"
    BG_GREEN = "\033[48;5;34m"
    BG_YELLOW = "\033[48;5;220m"
    BG_RED = "\033[48;5;160m"


# Enable colours when supported by the terminal
COLOUR_ENABLED = sys.stdout.isatty() and "NO_COLOR" not in os.environ


# Background colours for each difficulty
DIFFICULTY_BG = {
    "Easy": C.BG_GREEN,
    "Medium": C.BG_YELLOW,
    "Hard": C.BG_RED,
}


# --------------------------------------------------
# TERMINAL FUNCTIONS
# --------------------------------------------------

def paint(text: str, *styles: str) -> str:
    """Apply colour and styling to text."""

    if not COLOUR_ENABLED:
        return text

    return "".join(styles) + text + C.RESET


def setup_terminal() -> None:
    """Prepare the terminal for colours and UTF-8."""

    if os.name == "nt":
        os.system("")

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, OSError):
        pass


def clear_screen() -> None:
    """Clear the terminal screen."""

    if COLOUR_ENABLED:
        print("\033[2J\033[H", end="")


# --------------------------------------------------
# DISPLAY FUNCTIONS
# --------------------------------------------------

def banner(title: str, subtitle: str = "") -> None:
    """Display a coloured header."""

    filler = " " if COLOUR_ENABLED else "="

    print(paint(filler * WIDTH, C.BG_NAVY))
    print(paint(title.center(WIDTH), C.BG_NAVY, C.BOLD, C.WHITE))

    if subtitle:
        print(paint(subtitle.center(WIDTH), C.BG_NAVY, C.CYAN))

    print(paint(filler * WIDTH, C.BG_NAVY))


def progress_bar(current: int, total: int, width: int = 24) -> str:
    """Create a visual progress bar."""

    filled = int(width * current / total)

    return (
        paint("█" * filled, C.GREEN)
        + paint("░" * (width - filled), C.GREY)
    )


def badge(text: str, *styles: str) -> str:
    """Display a coloured label."""

    return paint(f" {text} ", *styles)


def divider() -> str:
    """Create a horizontal separator."""

    return paint("─" * WIDTH, C.GREY)