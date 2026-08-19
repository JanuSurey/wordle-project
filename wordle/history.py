import json
from pathlib import Path


class GameHistory:
    """Stores and calculates statistics for completed Wordle games."""

    def __init__(self, filename: str = "history.json") -> None:
        self.filename = Path(filename)
        self.games: list[dict] = []
        self.load()

    def load(self) -> None:
        """Load game history from the JSON file."""

        if not self.filename.exists():
            self.games = []
            return

        with self.filename.open("r", encoding="utf-8") as file:
            self.games = json.load(file)

    def save(self) -> None:
        """Save game history to the JSON file."""

        with self.filename.open("w", encoding="utf-8") as file:
            json.dump(self.games, file, indent=4)

    def record_game(
        self,
        won: bool,
        attempts: int,
        word: str,
    ) -> None:
        """Record a completed game."""    

        self.games.append(
            {
                "won": won,
                "attempts": attempts,
                "word": word,
            }
        )

        self.save()

    @property
    def total_games(self) -> int:
        """Return the total number of completed games."""

        return len(self.games)

    @property
    def total_wins(self) -> int:
        """Return the total number of games won."""

        return sum(game["won"] for game in self.games)

    @property
    def win_percentage(self) -> float:
        """Return the percentage of games won."""

        if self.total_games == 0:
            return 0.0

        return (self.total_wins / self.total_games) * 100

    @property
    def current_streak(self) -> int:
        """Return the number of consecutive wins up to the latest game."""

        streak = 0

        for game in reversed(self.games):
            if game["won"]:
                streak += 1
            else:
                break

        return streak
    @property
    def best_streak(self) -> int:
        """Return the longest winning streak."""

        best = 0
        current = 0

        for game in self.games:
            if game["won"]:
                current += 1
                best = max(best, current)
            else:
                current = 0

        return best