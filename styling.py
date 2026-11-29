# I use os to check the operating system and its settings.
import os
# I use sys to check and prepare the terminal output.
import sys


# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

# I keep the width in one place so the design stays consistent.
WIDTH = 60


# --------------------------------------------------
# COLOURS AND STYLING
# --------------------------------------------------

# I keep all my colour codes together so I can reuse them.
class C:
    """ANSI escape codes for terminal styling."""

    # Reset stops the colour or style affecting the next text.
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    # These codes change the colour of the text.
    BLACK = "\033[30m"
    WHITE = "\033[97m"
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    GREY = "\033[90m"

    # These codes change the colour behind the text.
    BG_NAVY = "\033[48;5;17m"
    BG_TEAL = "\033[48;5;30m"
    BG_GREEN = "\033[48;5;34m"
    BG_YELLOW = "\033[48;5;220m"
    BG_RED = "\033[48;5;160m"


# I only use colours for interactive terminal output unless NO_COLOR is set.
COLOUR_ENABLED = sys.stdout.isatty() and "NO_COLOR" not in os.environ


# I use a dictionary to match each difficulty to a background colour.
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

    # If colours are disabled, I return the original text.
    if not COLOUR_ENABLED:
        return text

    # I join the style codes, add the text and reset the style at the end.
    return "".join(styles) + text + C.RESET


def setup_terminal() -> None:
    """Prepare the terminal for colours and UTF-8."""

    # This is intended to help enable terminal escape codes on Windows.
    if os.name == "nt":
        os.system("")

    # I try to enable UTF-8 so symbols can be displayed properly.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, OSError):
        # If this setting is unavailable, I let the program continue.
        pass


def clear_screen() -> None:
    """Clear the terminal screen."""

    # These escape codes clear the screen and move the cursor to the top.
    if COLOUR_ENABLED:
        print("\033[2J\033[H", end="")


# --------------------------------------------------
# DISPLAY FUNCTIONS
# --------------------------------------------------

def banner(title: str, subtitle: str = "") -> None:
    """Display a coloured header."""

    # I use equals signs for the header when colours are disabled.
    filler = " " if COLOUR_ENABLED else "="

    print(paint(filler * WIDTH, C.BG_NAVY))
    print(paint(title.center(WIDTH), C.BG_NAVY, C.BOLD, C.WHITE))

    # I only show a subtitle if one has been provided.
    if subtitle:
        print(paint(subtitle.center(WIDTH), C.BG_NAVY, C.CYAN))

    print(paint(filler * WIDTH, C.BG_NAVY))


def progress_bar(current: int, total: int, width: int = 24) -> str:
    """Create a visual progress bar."""

    # I calculate how many blocks should be filled based on progress.
    filled = int(width * current / total)

    # I join the filled and empty blocks to make the progress bar.
    return (
        paint("█" * filled, C.GREEN)
        + paint("░" * (width - filled), C.GREY)
    )


def badge(text: str, *styles: str) -> str:
    """Display a coloured label."""

    # I add spaces around the label and pass the styles to paint().
    return paint(f" {text} ", *styles)


def divider() -> str:
    """Create a horizontal separator."""

    # I repeat the line character to match the width of the header.
    return paint("─" * WIDTH, C.GREY)
