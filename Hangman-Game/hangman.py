
import random


def play_game():
    print("================================")
    print("       WELCOME TO HANGMAN")
    print("================================")
    print("Guess the hidden word!")

    # Read words from words.txt
    try:
        with open("words.txt", "r", encoding="utf-8") as file:
            words = [
                word.strip().lower()
                for word in file
                if word.strip().isalpha()
            ]
    except FileNotFoundError:
        print("Error: words.txt file not found!")
        return

    if not words:
        print("No valid words found in words.txt!")
        return

    # Select a random word
    secret_word = random.choice(words)

    print("The secret word has", len(secret_word), "letters.")

    guessed_letters = set()
    attempts = 6

    hangman_stages = [
        """
         -----
         |   |
             |
             |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
             |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
         |   |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|   |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
        /    |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
        / \\  |
        =========
        """
    ]

    while attempts > 0:

        guess = input("\nGuess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            continue

        # Duplicate check
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.add(guess)

        # Check the guess
        if guess in secret_word:
            print("Correct guess!")
        else:
            attempts -= 1
            print("Wrong guess!")

        print("Attempts remaining:", attempts)
        print("Guessed letters:", ", ".join(sorted(guessed_letters)))

        # Display Hangman art
        print(hangman_stages[6 - attempts])

        # Display hidden word
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)

        # Winning condition
        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You won!")
            break

    # Losing condition
    if attempts == 0:
        print("\nGame Over!")
        print("The word was:", secret_word)


# Play Again option
while True:

    play_game()

    choice = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if choice != "yes":
        print("\nThanks for playing Hangman!")
        break
