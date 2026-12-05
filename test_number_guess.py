"""Tests for the game logic. Run with:  pytest   (or in Colab: !pip install -q pytest && !pytest)"""

import random

import pytest

from number_guess import Game, Result


def make_game(secret: int, max_attempts: int = 3) -> Game:
    """Helper: build a game, then force the secret so the test is predictable."""
    game = Game(max_attempts=max_attempts, rng=random.Random(0))
    game.secret = secret
    return game


def test_too_low():
    assert make_game(50).guess(10) is Result.TOO_LOW


def test_too_high():
    assert make_game(50).guess(90) is Result.TOO_HIGH


def test_correct_guess_wins():
    game = make_game(50)
    assert game.guess(50) is Result.CORRECT
    assert game.won and game.is_over


def test_loses_after_max_attempts():
    game = make_game(50, max_attempts=2)
    game.guess(1)
    game.guess(2)
    assert game.is_over and not game.won


def test_cannot_guess_after_game_over():
    game = make_game(50, max_attempts=1)
    game.guess(1)
    with pytest.raises(RuntimeError):
        game.guess(2)


def test_secret_is_in_range():
    for seed in range(100):
        game = Game(low=1, high=10, rng=random.Random(seed))
        assert 1 <= game.secret <= 10
