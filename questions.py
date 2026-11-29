# I use a dataclass to give every question the same structure.
from dataclasses import dataclass


# frozen=True prevents me from changing a question's fields after creating it.
@dataclass(frozen=True)
class Question:
    # This stores the difficulty level as text.
    difficulty: str
    # This is the question shown to the player.
    text: str
    # I use a tuple to keep the original answer options unchanged.
    options: tuple[str, ...]
    # I store the correct answer as text because the letters change when shuffled.
    answer: str
    # This is the explanation shown after the player answers.
    explanation: str

# I keep all questions in a list so main.py can go through them with a loop.
# Each question uses the same five fields in the order shown above.
QUESTIONS = [
    # ---------------------------- EASY ----------------------------
    Question(
        "Easy",
        "What does WWW stand for?",
        ("World Wide Web", "World Wide Wire", "Web Wide World", "Wide World Web"),
        "World Wide Web",
        "WWW stands for World Wide Web, the system of linked pages on the internet.",
    ),
    Question(
        "Easy",
        "Which device do you use to type text into a computer?",
        ("Mouse", "Keyboard", "Monitor", "Speaker"),
        "Keyboard",
        "A keyboard is the main input device for typing.",
    ),
    Question(
        "Easy",
        "Which device moves the pointer (cursor) on the screen?",
        ("Printer", "Scanner", "Mouse", "Headphones"),
        "Mouse",
        "A mouse controls the on-screen pointer.",
    ),
    Question(
        "Easy",
        "Which of these is a web browser?",
        ("Google Chrome", "Microsoft Word", "Windows", "Adobe Reader"),
        "Google Chrome",
        "Google Chrome is a browser used to view websites.",
    ),
    Question(
        "Easy",
        "Which device prints documents onto paper?",
        ("Router", "Printer", "Webcam", "Modem"),
        "Printer",
        "A printer produces a paper copy of digital documents.",
    ),
    Question(
        "Easy",
        "What does Wi-Fi let your device do?",
        ("Charge its battery", "Print photos",
         "Connect to the internet wirelessly", "Clean the screen"),
        "Connect to the internet wirelessly",
        "Wi-Fi provides a wireless connection to a network and the internet.",
    ),
    Question(
        "Easy",
        "Which key creates a space between words?",
        ("Enter", "Shift", "Tab", "Spacebar"),
        "Spacebar",
        "The long key at the bottom of the keyboard is the spacebar.",
    ),

    # --------------------------- MEDIUM ---------------------------
    Question(
        "Medium",
        "What does URL stand for?",
        ("Uniform Resource Locator", "Universal Radio Link",
         "United Resource Line", "User Region Login"),
        "Uniform Resource Locator",
        "A URL is the address of a web page, such as www.example.com.",
    ),
    Question(
        "Medium",
        "Which of these is a search engine?",
        ("Excel", "Google", "Paint", "Notepad"),
        "Google",
        "Google is a search engine used to find information online.",
    ),
    Question(
        "Medium",
        "On Windows, which shortcut copies selected text?",
        ("Ctrl + V", "Ctrl + X", "Ctrl + C", "Ctrl + Z"),
        "Ctrl + C",
        "Ctrl + C copies; Ctrl + V pastes, Ctrl + X cuts and Ctrl + Z undoes.",
    ),
    Question(
        "Medium",
        "What does USB stand for?",
        ("Universal Serial Bus", "United System Board",
         "Ultra Speed Broadband", "Universal Storage Box"),
        "Universal Serial Bus",
        "USB is a standard connection for devices such as flash drives and keyboards.",
    ),
    Question(
        "Medium",
        "Which file extension is used for a PDF document?",
        (".docx", ".pdf", ".jpg", ".mp3"),
        ".pdf",
        "PDF files end in .pdf and keep their layout on any device.",
    ),
    Question(
        "Medium",
        "Which of these is the strongest password?",
        ("password123", "John2005", "qwerty", "T7#kP9!mLq2$"),
        "T7#kP9!mLq2$",
        "Strong passwords are long and mix letters, numbers and symbols.",
    ),
    Question(
        "Medium",
        "Why should you log out of your accounts on a shared computer?",
        ("To make the computer faster", "To protect your private information",
         "To save electricity", "To clear the keyboard"),
        "To protect your private information",
        "Logging out stops the next user from accessing your accounts.",
    ),

    # ---------------------------- HARD ----------------------------
    Question(
        "Hard",
        "What does the 'IP' in IP address stand for?",
        ("Internet Protocol", "Internal Program", "Instant Print", "Information Path"),
        "Internet Protocol",
        "An IP address identifies a device on a network.",
    ),
    Question(
        "Hard",
        "What is phishing?",
        ("A way of speeding up the internet",
         "A type of computer keyboard",
         "Fake messages that trick you into giving personal information",
         "A program that cleans viruses"),
        "Fake messages that trick you into giving personal information",
        "Phishing uses fake emails or websites to steal passwords and details.",
    ),
    Question(
        "Hard",
        "What does HTTPS in a web address indicate?",
        ("The site is free to use", "The connection is encrypted",
         "The site has no adverts", "The site loads faster"),
        "The connection is encrypted",
        "The 'S' stands for Secure: data between you and the site is encrypted.",
    ),
    Question(
        "Hard",
        "Which unit is commonly used to measure internet speed?",
        ("Mbps", "Kilograms", "Volts", "Pixels"),
        "Mbps",
        "Mbps means megabits per second.",
    ),
    Question(
        "Hard",
        "What is malware?",
        ("A type of fast internet cable",
         "Software designed to harm or exploit a computer",
         "A tool for typing faster",
         "A kind of web browser"),
        "Software designed to harm or exploit a computer",
        "Viruses, spyware and ransomware are all examples of malware.",
    ),
    Question(
        "Hard",
        "What does a VPN mainly do?",
        ("Increases your screen size",
         "Encrypts your connection and hides your IP address",
         "Prints documents wirelessly",
         "Deletes old files automatically"),
        "Encrypts your connection and hides your IP address",
        "A Virtual Private Network protects your traffic, especially on public Wi-Fi.",
    ),
]
