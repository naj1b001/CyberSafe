
"""
CyberSafe - A Python command-line quiz application.

This quiz helps users improve their knowledge of computers,
the internet and online safety.
"""

# I use random to change the order of the answers.
import random

# I import my questions from a separate Python file.
import questions

# I import these functions and colours from my styling file.
# This helps me keep the design separate from the quiz logic.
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

# These are the four letters the player can choose from.
LETTERS = "ABCD"


# --------------------------------------------------
# INPUT VALIDATION
# --------------------------------------------------

def read_choice(prompt: str, valid: str) -> str:
    """Ask the player for a valid answer."""

    # I use strip() to remove extra spaces.
    # upper() changes lowercase letters to uppercase.
    choice = input(prompt).strip().upper()

    # I use a while loop because the player might enter
    # an incorrect letter more than once.
    while choice not in valid or len(choice) != 1:

        # I show an error message with the available letters.
        print(paint(
            f"  Invalid answer. Please choose from: {', '.join(valid)}.",
            C.RED
        ))

        # I ask the player to enter their answer again.
        choice = input(prompt).strip().upper()

    # Once the answer is valid, I return it.
    return choice


# --------------------------------------------------
# WELCOME SCREEN
# --------------------------------------------------

def welcome(total_questions: int) -> str:
    """Welcome the player and ask for their name."""

    # I clear the terminal to make the screen look cleaner.
    clear_screen()

    # This displays the name and purpose of my quiz.
    banner(
        "CYBERSAFE QUIZ",
        "Test your computer and internet knowledge"
    )

    print()

    # Here I ask the player to enter their name.
    name = input(
        paint("  Enter your name: ", C.BOLD, C.YELLOW)
    ).strip()

    # I do not want the player to leave their name empty.
    # The loop continues until they enter something.
    while not name:
        print(paint("  Name cannot be empty.", C.RED))

        name = input(
            paint("  Enter your name: ", C.BOLD, C.YELLOW)
        ).strip()

    print()

    # I use an f-string to include the player's name.
    print(paint(f"  Welcome, {name}!", C.BOLD, C.GREEN))

    # Here I show the total number of questions
    # and the three difficulty levels.
    print(
        f"  There are {total_questions} questions: "
        f"{badge('EASY', C.BG_GREEN, C.BOLD, C.WHITE)} "
        f"{badge('MEDIUM', C.BG_YELLOW, C.BOLD, C.BLACK)} "
        f"{badge('HARD', C.BG_RED, C.BOLD, C.WHITE)}"
    )

    print("  Choose A, B, C or D for each one.\n")

    # I give the player time to read the instructions.
    input(paint("  Press Enter to start...", C.DIM))

    # I return the name so I can use it in other functions.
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
    """Display a question and check the player's answer."""

    # I convert the answer options into a list
    # because I need to change their order.
    options = list(question.options)

    # I shuffle the answers so the correct answer
    # is not always in the same position.
    random.shuffle(options)

    clear_screen()

    # I display the player's name at the top of the screen.
    banner("CYBERSAFE QUIZ", f"Player: {player_name}")

    # This shows the question number, progress and current score.
    # I use number - 1 because the current question
    # has not been answered yet.
    print(
        f"\n  Question {number}/{total}  "
        f"{progress_bar(number - 1, total)}"
        f"  Score: {paint(str(score), C.BOLD, C.GREEN)}"
    )

    print(divider())

    # I get the background colour for the difficulty level
    # from my dictionary in the styling file.
    diff_bg = DIFFICULTY_BG[question.difficulty]

    # I use black text for medium questions
    # because the yellow background is easier to read this way.
    text_colour = (
        C.BLACK if question.difficulty == "Medium"
        else C.WHITE
    )

    # I display the difficulty level of the current question.
    print(
        f"\n  {badge(question.difficulty.upper(), diff_bg, C.BOLD, text_colour)}"
    )

    # Here I display the actual question.
    print(f"\n  {paint(question.text, C.BOLD, C.WHITE)}\n")

    # I use zip() to match each letter with an answer.
    # This gives me A, B, C and D without repeating code.
    for letter, option in zip(LETTERS, options):
        print(
            f"   {badge(letter, C.BG_TEAL, C.BOLD, C.WHITE)}"
            f"  {option}"
        )

    print()

    # I call my read_choice function to make sure
    # the player enters a valid answer.
    choice = read_choice(
        paint("  Your answer ▸ ", C.BOLD, C.YELLOW),
        LETTERS
    )

    # Here I find the position of the selected letter.
    # For example, A is position 0 and B is position 1.
    # I use that position to find the selected answer.
    chosen_text = options[LETTERS.index(choice)]

    print()

    # I compare the selected answer with the correct answer.
    # I compare the actual text because the answers are shuffled.
    if chosen_text == question.answer:

        print(
            f"  {badge('✔ CORRECT', C.BG_GREEN, C.BOLD, C.WHITE)}"
            "  Well done!"
        )

        # True means the player answered correctly.
        is_correct = True

    else:

        # If the answer is wrong, I find the letter
        # of the correct answer after shuffling.
        correct_letter = LETTERS[options.index(question.answer)]

        # I show the correct answer so the player
        # can learn from their mistake.
        print(
            f"  {badge('✘ INCORRECT', C.BG_RED, C.BOLD, C.WHITE)}"
            f"  The answer is "
            f"{paint(correct_letter + '. ' + question.answer, C.BOLD, C.GREEN)}"
        )

        # False means the player's answer was incorrect.
        is_correct = False

    # I display an explanation after every question.
    # The purpose of my quiz is to help people learn.
    print(paint(f"\n  Tip: {question.explanation}", C.CYAN))

    print()

    # I wait for the player before moving to the next question.
    input(paint("  Press Enter to continue...", C.DIM))

    # I return True or False to my main function
    # so it knows whether to increase the score.
    return is_correct


# --------------------------------------------------
# PERFORMANCE FEEDBACK
# --------------------------------------------------

def get_feedback(percentage: float) -> tuple[str, str]:
    """Give feedback based on the player's percentage."""

    # If the player gets 80% or more,
    # I return a positive message and a green colour.
    if percentage >= 80:
        return "Excellent performance! You're a true tech pro.", C.GREEN

    # If the player gets between 50% and below 80%,
    # I return a different message.
    if percentage >= 50:
        return "Good progress. Keep practising!", C.YELLOW

    # If neither condition is true, the score is below 50%.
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
    """Show the player's final results."""

    # I divide the correct answers by the total questions
    # and multiply by 100 to calculate the percentage.
    percentage = score / total * 100

    # I get both the feedback message and its colour
    # from my get_feedback function.
    message, colour = get_feedback(percentage)

    clear_screen()

    banner("FINAL RESULTS", f"Player: {player_name}")

    # Here I display the final score and percentage.
    # I use .1f to show one decimal place.
    print(
        f"\n  Score:       {paint(f'{score}/{total}', C.BOLD, colour)}"
        f"   ({percentage:.1f}%)"
    )

    # I display a progress bar based on the final score.
    print(f"  Progress:    {progress_bar(score, total, 30)}")

    # I subtract the correct answers from the total
    # to find the number of incorrect answers.
    print(f"  Incorrect:   {total - score}")

    print(f"\n{divider()}")

    print(paint("  Results by difficulty", C.BOLD, C.WHITE))

    # I use a for loop to display the results
    # for each of the three difficulty levels.
    for level in ("Easy", "Medium", "Hard"):

        # I get the correct and attempted questions
        # from my dictionary.
        # If the level does not exist, I use [0, 0].
        correct, asked = breakdown.get(level, [0, 0])

        # I give each difficulty level its own colour.
        # ljust(6) helps keep the labels aligned.
        label = badge(
            level.upper().ljust(6),
            DIFFICULTY_BG[level],
            C.BOLD,
            C.BLACK if level == "Medium" else C.WHITE
        )

        print(f"   {label}  {correct}/{asked}")

    print(divider())

    # Finally, I show feedback based on the player's score.
    print(f"\n  {paint(message, C.BOLD, colour)}\n")


# --------------------------------------------------
# MAIN APPLICATION
# --------------------------------------------------

def main() -> None:
    """Run the quiz from beginning to end."""

    # I prepare the terminal before starting the quiz.
    setup_terminal()

    # I use len() to count the questions automatically.
    # This means I do not need to manually enter the total.
    total = len(questions.QUESTIONS)

    # I check whether the question collection is empty.
    # This prevents the program from dividing by zero later.
    if total == 0:
        print("Error: No questions available.")
        return

    # I call the welcome function and store the player's name.
    player_name = welcome(total)

    # Every player starts with zero points.
    score = 0

    # I use a dictionary to store results by difficulty.
    # Each difficulty has two numbers:
    # the correct answers and the attempted questions.
    breakdown: dict[str, list[int]] = {}

    # I use a for loop to go through all the questions.
    # enumerate() gives me the question and its number.
    # I start from 1 instead of 0 for the player.
    for number, question in enumerate(
        questions.QUESTIONS,
        start=1
    ):

        # I call the ask_question function.
        # It returns True if the answer is correct
        # and False if the answer is wrong.
        correct = ask_question(
            question,
            number,
            total,
            score,
            player_name
        )

        # I use setdefault() to create a difficulty entry
        # if it does not already exist in the dictionary.
        stats = breakdown.setdefault(
            question.difficulty,
            [0, 0]
        )

        # Position 1 stores the number of attempted questions.
        # I increase it after every answered question.
        stats[1] += 1

        # If the answer is correct, I increase
        # the correct answers for this difficulty
        # and the player's overall score.
        if correct:
            stats[0] += 1
            score += 1

    # Once the loop finishes, I display the final results.
    show_results(player_name, score, total, breakdown)

    print(paint("  Thank you for playing!\n", C.CYAN))


# --------------------------------------------------
# PROGRAM ENTRY POINT
# --------------------------------------------------

# This makes sure the quiz starts when I run main.py,
# but not when I import this file into another program.
if __name__ == "__main__":

    # I use try and except to handle the player
    # closing the quiz unexpectedly.
    try:
        main()

    # KeyboardInterrupt happens when the player presses Ctrl+C.
    # EOFError can happen when the input stream is closed.
    # Instead of showing a Python error, I show a goodbye message.
    except (KeyboardInterrupt, EOFError):
        print(
            paint(
                "\n\n  Quiz cancelled. Goodbye!",
                C.YELLOW
            )
        )
