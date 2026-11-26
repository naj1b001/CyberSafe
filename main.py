
"""
CyberSafe - A Python command-line quiz application.

A multiple-choice quiz about computers, the internet
and staying safe online.
"""

import random
import questions

from styling import (
    C,
    DIFFICULTY_BG,
    paint,
    setup_terminal,
    clear_screen,
    banner,
    progress_bar,
    badge,
    divider,
)


# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

LETTERS = "ABCD"


# --------------------------------------------------
# INPUT VALIDATION
# --------------------------------------------------

def read_choice(prompt: str, valid: str) -> str:
    """Keep asking until the player enters a valid letter."""

    choice = input(prompt).strip().upper()

    while choice not in valid or len(choice) != 1:
        print(paint(
            f"  Invalid answer. Please choose from: {', '.join(valid)}.",
            C.RED
        ))

        choice = input(prompt).strip().upper()

    return choice


# --------------------------------------------------
# WELCOME SCREEN
# --------------------------------------------------

def welcome(total_questions: int) -> str:
    """Introduce the quiz and return the player's name."""

    clear_screen()

    banner(
        "CYBER CAFE QUIZ",
        "Test your computer and internet knowledge"
    )

    print()

    name = input(
        paint("  Enter your name: ", C.BOLD, C.YELLOW)
    ).strip()

    while not name:
        print(paint("  Name cannot be empty.", C.RED))

        name = input(
            paint("  Enter your name: ", C.BOLD, C.YELLOW)
        ).strip()

    print()

    print(paint(f"  Welcome, {name}!", C.BOLD, C.GREEN))

    print(
        f"  There are {total_questions} questions: "
        f"{badge('EASY', C.BG_GREEN, C.BOLD, C.WHITE)} "
        f"{badge('MEDIUM', C.BG_YELLOW, C.BOLD, C.BLACK)} "
        f"{badge('HARD', C.BG_RED, C.BOLD, C.WHITE)}"
    )

    print("  Choose A, B, C or D for each one.\n")

    input(paint("  Press Enter to start...", C.DIM))

    return name


# --------------------------------------------------
# QUIZ LOGIC
# --------------------------------------------------

def ask_question(
    question: questions.Question,
    number: int,
    total: int,
    score: int,
    player_name: str
) -> bool:
    """Display a question and return whether the answer is correct."""

    options = list(question.options)
    random.shuffle(options)

    clear_screen()

    banner("CYBER CAFE QUIZ", f"Player: {player_name}")

    print(
        f"\n  Question {number}/{total}  "
        f"{progress_bar(number - 1, total)}"
        f"  Score: {paint(str(score), C.BOLD, C.GREEN)}"
    )

    print(divider())

    diff_bg = DIFFICULTY_BG[question.difficulty]

    text_colour = (
        C.BLACK if question.difficulty == "Medium"
        else C.WHITE
    )

    print(
        f"\n  {badge(question.difficulty.upper(), diff_bg, C.BOLD, text_colour)}"
    )

    print(f"\n  {paint(question.text, C.BOLD, C.WHITE)}\n")

    # Display the available answers
    for letter, option in zip(LETTERS, options):
        print(
            f"   {badge(letter, C.BG_TEAL, C.BOLD, C.WHITE)}"
            f"  {option}"
        )

    print()

    # Validate the player's answer
    choice = read_choice(
        paint("  Your answer ▸ ", C.BOLD, C.YELLOW),
        LETTERS
    )

    chosen_text = options[LETTERS.index(choice)]

    print()

    # Check whether the answer is correct
    if chosen_text == question.answer:

        print(
            f"  {badge('✔ CORRECT', C.BG_GREEN, C.BOLD, C.WHITE)}"
            "  Well done!"
        )

        is_correct = True

    else:

        correct_letter = LETTERS[options.index(question.answer)]

        print(
            f"  {badge('✘ INCORRECT', C.BG_RED, C.BOLD, C.WHITE)}"
            f"  The answer is "
            f"{paint(correct_letter + '. ' + question.answer, C.BOLD, C.GREEN)}"
        )

        is_correct = False

    # Explain the correct answer
    print(paint(f"\n  Tip: {question.explanation}", C.CYAN))

    print()

    input(paint("  Press Enter to continue...", C.DIM))

    return is_correct


# --------------------------------------------------
# PERFORMANCE FEEDBACK
# --------------------------------------------------

def get_feedback(percentage: float) -> tuple[str, str]:
    """Return feedback based on the player's percentage."""

    if percentage >= 80:
        return "Excellent performance! You're a true tech pro.", C.GREEN

    if percentage >= 50:
        return "Good progress. Keep practising!", C.YELLOW

    return "You need more practice. Don't give up!", C.RED


# --------------------------------------------------
# FINAL RESULTS
# --------------------------------------------------

def show_results(
    player_name: str,
    score: int,
    total: int,
    breakdown: dict[str, list[int]]
) -> None:
    """Display the final score and difficulty breakdown."""

    percentage = score / total * 100

    message, colour = get_feedback(percentage)

    clear_screen()

    banner("FINAL RESULTS", f"Player: {player_name}")

    print(
        f"\n  Score:       {paint(f'{score}/{total}', C.BOLD, colour)}"
        f"   ({percentage:.1f}%)"
    )

    print(f"  Progress:    {progress_bar(score, total, 30)}")

    print(f"  Incorrect:   {total - score}")

    print(f"\n{divider()}")

    print(paint("  Results by difficulty", C.BOLD, C.WHITE))

    for level in ("Easy", "Medium", "Hard"):

        correct, asked = breakdown.get(level, [0, 0])

        label = badge(
            level.upper().ljust(6),
            DIFFICULTY_BG[level],
            C.BOLD,
            C.BLACK if level == "Medium" else C.WHITE
        )

        print(f"   {label}  {correct}/{asked}")

    print(divider())

    print(f"\n  {paint(message, C.BOLD, colour)}\n")


# --------------------------------------------------
# MAIN APPLICATION
# --------------------------------------------------

def main() -> None:
    """Control the execution of the quiz."""

    setup_terminal()

    total = len(questions.QUESTIONS)

    player_name = welcome(total)

    score = 0

    # Store correct answers and attempted questions by difficulty
    breakdown: dict[str, list[int]] = {}

    for number, question in enumerate(
        questions.QUESTIONS,
        start=1
    ):

        correct = ask_question(
            question,
            number,
            total,
            score,
            player_name
        )

        stats = breakdown.setdefault(
            question.difficulty,
            [0, 0]
        )

        stats[1] += 1

        if correct:
            stats[0] += 1
            score += 1

    show_results(player_name, score, total, breakdown)

    print(paint("  Thank you for playing!\n", C.CYAN))


# --------------------------------------------------
# PROGRAM ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print(
            paint(
                "\n\n  Quiz cancelled. Goodbye!",
                C.YELLOW
            )
        )
