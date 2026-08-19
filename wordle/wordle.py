import random

from game import MAX_GUESSES, Game
from history import GameHistory


def load_words(filename: str = "words.txt") -> list[str]:
    """Load and validate words from a file."""

    with open(filename, "r", encoding="utf-8") as file:
        words = [line.strip().lower() for line in file if line.strip()]

    for word in words:
        if len(word) != 5:
            raise ValueError(
                f"Invalid word '{word}'. "
                "Every word must contain exactly 5 letters."
            )

    return words


def main() -> None:
    """Run the Wordle game."""

    words = load_words()

    secret = random.choice(words)

    game = Game(secret, words)
    history = GameHistory()

    print("Welcome to Wordle!")
    print(f"Guess the {len(secret)}-letter word.")
    print(f"You have {MAX_GUESSES} attempts.\n")

    while not game.is_over:
        print(game)

        guess = input("Enter your guess: ")

        try:
            result = game.make_guess(guess)
            print()
            print(result)
            print()

        except ValueError as error:
            print(f"Error: {error}")
            print()

    print(game)

    if game.is_won:
        attempts = len(game.guesses)
        print(f"You got it in {attempts}/{MAX_GUESSES}!")
    else:
        print(f"The word was {secret.upper()}.")

    history.record_game(
        won=game.is_won,
        attempts=len(game.guesses),
        word=secret,
    )

    print("\nYour stats:")
    print(f"Games played: {history.total_games}")
    print(f"Wins: {history.total_wins}")
    print(f"Win percentage: {history.win_percentage:.1f}%")
    print(f"Current streak: {history.current_streak}")
    print(f"Best streak: {history.best_streak}")


if __name__ == "__main__":
    main()