import pytest

from game import Game, evaluate_guess


def test_fully_correct_guess() -> None:
    result = evaluate_guess("apple", "apple")

    assert result.results == [
        "correct",
        "correct",
        "correct",
        "correct",
        "correct",
    ]


def test_mix_of_results() -> None:
    result = evaluate_guess("spine", "speed")

    assert result.results == [
        "correct",
        "correct",
        "present",
        "absent",
        "absent",
    ]


def test_duplicate_letters() -> None:
    result = evaluate_guess("spine", "speed")

    assert result.results[2] == "present"
    assert result.results[3] == "absent"


def test_invalid_word() -> None:
    game = Game("apple", ["apple", "grape", "peach"])

    with pytest.raises(ValueError):
        game.make_guess("xxxxx")


def test_game_is_won() -> None:
    game = Game("apple", ["apple", "grape"])

    game.make_guess("apple")

    assert game.is_won is True


def test_game_is_over_after_six_failed_guesses() -> None:
    game = Game("apple", ["grape"])

    for _ in range(6):
        game.make_guess("grape")

    assert game.is_over is True