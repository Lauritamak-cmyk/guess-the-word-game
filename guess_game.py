import random
import os


def main():
    try:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    except NameError:
        BASE_DIR = os.getcwd()

    file_path = os.path.join(BASE_DIR, "words.txt")

    print("Welcome to the word guessing game!")
    name = input("Type your name: ")
    print("Hello, " + name + "! Let's get started.")

    # Game loop
    play_again = "yes"  # Start the loop

    while play_again.lower() == "yes":
        print("\nStarting a new game...")

        # Read words from file
        words = []

        try:
            with open(file_path, "r") as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue

                    parts = [p.strip() for p in line.split(",", 1)]
                    if len(parts) != 2:
                        continue

                    word, hint = parts
                    words.append((word.lower(), hint))
        except FileNotFoundError:
            print("Word list file not found.")
            return

        if not words:
            print("ERROR: No valid words loaded from file.")
            print("Check that each line follows: word,hint")
            return

        secret_word, hint = random.choice(words)
        hidden = ["_"] * len(secret_word)
        guessed_letters = []
        score = 100  # starting score
        print("Score:", score)

        print("I have picked a secret word!")
        print("The word has", len(secret_word), "letters.")
        print("You can guess letters, the whole word, ask for a hint, or quit.")

        while "_" in hidden:
            print("\nCurrent word:", " ".join(hidden))
            print("Guessed letters:", " ".join(guessed_letters))

            choice = input(
                "Type a letter, 'word' to guess the whole word, 'hint' for a hint, or 'quit' to give up: "
            ).strip().lower()

            # Option 1: quit
            if choice == "quit":
                print("You've chosen to quit the game.")
                print("Better luck next time, " + name + "!")
                print("The secret word was: " + secret_word)
                print("Your final score is:", score)
                break

            # Option 2: guess the whole word
            if choice == "word":
                full_guess = input(
                    "Enter your guess for the whole word: "
                ).strip().lower()
                if full_guess == secret_word:
                    hidden = list(secret_word)
                    print("Amazing, " + name +
                          "! You've guessed the secret word: " + secret_word)
                    print("Your final score is:", score)
                    break
                else:
                    print("Wrong guess, try again.")
                    score -= 10  # penalty for wrong full word guess
                    print("Score:", score)  # reduced by 10 points
                continue

            # Option 3: ask for a hint
            if choice == "hint":
                print("Hint:", hint)
                score -= 5  # penalty for using a hint
                print("Score reduced by 5 points.")
                print("Score:", score)
                continue

            # Otherwise, must be a single letter
            if len(choice) != 1 or not choice.isalpha():
                print("Please enter a single letter.")
                continue

            letter = choice

            if letter in guessed_letters:
                print("You already guessed that letter. Try again.")
                continue

            guessed_letters.append(letter)

            if letter in secret_word:
                print("Good guess!")
                print("Score:", score)  # no score change for correct guess
                for index, char in enumerate(secret_word):
                    if char == letter:
                        hidden[index] = letter
            else:
                print("Wrong guess, try again.")
                score -= 5  # penalty for wrong letter
                print("Score:", score)  # reduced by 5 points

            # If the word is fully revealed and we didn't quit
            if "_" not in hidden:
                print("\nCongratulations, " + name +
                      "! You've guessed the secret word: " + secret_word)
                print("Your final score is:", score)

        play_again = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

    print("Thanks for playing, " + name + "!")
    input("Press Enter to exit...")


if __name__ == "__main__":
    main()
