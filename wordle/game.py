MAX_GUESSES = 6
WORD_LENGTH = 5


class GuessResult:
    """Represents the result of evaluating one guess."""

    def __init__(self, guess: str, results: list[str]) -> None:
        self.guess = guess
        self.results = results

    def __str__(self) -> str:
        """Display the guess and its results."""

        symbols = {
            "correct": "✓",
            "present": "~",
            "absent": "✗",
        }

        letters = "  ".join(self.guess.upper())

        result_line = "  ".join(
            symbols[result] for result in self.results
        )

        return f"{letters}\n{result_line}"


def evaluate_guess(secret: str, guess: str) -> GuessResult:
    """Evaluate a guess against the secret word."""

    secret = secret.lower()
    guess = guess.lower()

    results = ["absent"] * WORD_LENGTH
    remaining_letters = list(secret)

    # First pass: find correct letters
    for i in range(WORD_LENGTH):
        if guess[i] == secret[i]:
            results[i] = "correct"
            remaining_letters[i] = ""

        # Second pass: find present letters
    for i in range(WORD_LENGTH):
        if results[i] == "correct":
            continue

        if guess[i] in remaining_letters:
            results[i] = "present"
            remaining_letters.remove(guess[i])

    return GuessResult(guess, results)

class Game:
    """Represents a Wordle game."""

    def __init__(self, secret: str, words: list[str]) -> None:
        self.secret = secret.lower()
        self.words = [word.lower() for word in words]
        self.guesses: list[GuessResult] = []

    def make_guess(self, word: str) -> GuessResult:
        """Validate and evaluate a player's guess."""

        word = word.lower().strip()

        if self.is_over:
            raise ValueError("The game is already over.")

        if len(word) != WORD_LENGTH:
            raise ValueError(
                f"Guess must be exactly {WORD_LENGTH} letters."
            )

        if word not in self.words:
            raise ValueError("That word is not in the word list.")

        result = evaluate_guess(self.secret, word)
        self.guesses.append(result)

        return result

    @property
    def is_won(self) -> bool:
        """Return True if the player guessed the secret word."""

        return bool(
            self.guesses
            and self.guesses[-1].guess == self.secret
        )

    @property
    def is_over(self) -> bool:
        """Return True if the game has ended."""

        return self.is_won or len(self.guesses) >= MAX_GUESSES

    def __str__(self) -> str:
        """Display the current game board."""

        lines = []

        for result in self.guesses:
            lines.append(str(result))
            lines.append("")

        remaining = MAX_GUESSES - len(self.guesses)

        lines.append(f"Attempts remaining: {remaining}")

        return "\n".join(lines)