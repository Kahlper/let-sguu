"""Number Guessing Game.

Structure (a pattern you will see in many well-organized programs):
    1. Constants        -> settings in one place, easy to change
    2. Game logic       -> a class with NO input()/print(), so it is testable
    3. User interface   -> functions that talk to the player
    4. Entry point      -> main() wired up under `if __name__ == "__main__"`

Run locally:   python number_guess.py
Run in Colab:  %run number_guess.py       (not !python: it cannot read input())
"""

from __future__ import annotations

import random
from enum import Enum

# ---------------------------------------------------------------------------
# 1. Constants
# ---------------------------------------------------------------------------
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7


# ---------------------------------------------------------------------------
# 2. Game logic (pure: no printing, no input)
# ---------------------------------------------------------------------------
class Result(Enum):
    """Possible outcomes of a single guess."""

    TOO_LOW = "too low"
    TOO_HIGH = "too high"
    CORRECT = "correct"


class Game:
    """Holds the state of one round."""

    def __init__(
        self,
        low: int = MIN_NUMBER,
        high: int = MAX_NUMBER,
        max_attempts: int = MAX_ATTEMPTS,
        rng: random.Random | None = None,
    ) -> None:
        rng = rng or random.Random()  # inject an RNG so tests can use a seed
        self.low = low
        self.high = high
        self.max_attempts = max_attempts
        self.secret = rng.randint(low, high)
        self.attempts = 0
        self.won = False

    @property
    def attempts_left(self) -> int:
        return self.max_attempts - self.attempts

    @property
    def is_over(self) -> bool:
        return self.won or self.attempts_left <= 0

    def guess(self, number: int) -> Result:
        """Check one guess and update the game state."""
        if self.is_over:
            raise RuntimeError("The game is already over.")
        self.attempts += 1
        if number < self.secret:
            return Result.TOO_LOW
        if number > self.secret:
            return Result.TOO_HIGH
        self.won = True
        return Result.CORRECT


# ---------------------------------------------------------------------------
# 3. User interface (all input()/print() lives here)
# ---------------------------------------------------------------------------
def ask_int(prompt: str, low: int, high: int) -> int:
    """Keep asking until the player types a whole number in [low, high]."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"Please pick a number between {low} and {high}.")


def ask_yes_no(prompt: str) -> bool:
    return input(prompt).strip().lower().startswith("y")


def play_round() -> None:
    game = Game()
    print(f"\nI'm thinking of a number from {game.low} to {game.high}.")
    print(f"You have {game.max_attempts} attempts.\n")

    while not game.is_over:
        number = ask_int(
            f"Guess ({game.attempts_left} left): ", game.low, game.high
        )
        result = game.guess(number)
        if result is not Result.CORRECT:
            print(f"  {result.value.capitalize()}!")

    if game.won:
        print(f"\nYou got it in {game.attempts} attempts!")
    else:
        print(f"\nOut of attempts. The number was {game.secret}.")


# ---------------------------------------------------------------------------
# 4. Entry point
# ---------------------------------------------------------------------------
def main() -> None:
    print("=== Number Guessing Game ===")
    while True:
        play_round()
        if not ask_yes_no("\nPlay again? (y/n): "):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
