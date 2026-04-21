"""Tests for bowling score calculator."""
import pytest
from bowling import calculate_score, parse_game


def rolls(game_str: str) -> list[int]:
    return parse_game(game_str)


class TestCalculateScore:
    def test_gutter_game(self):
        assert calculate_score([0] * 20) == 0

    def test_all_ones(self):
        assert calculate_score([1] * 20) == 20

    def test_spare_adds_next_roll_as_bonus(self):
        assert calculate_score([5, 5, 3] + [0] * 17) == 16

    def test_strike_adds_next_two_rolls_as_bonus(self):
        assert calculate_score([10, 3, 4] + [0] * 16) == 24

    def test_perfect_game(self):
        assert calculate_score([10] * 12) == 300

    def test_all_spares(self):
        assert calculate_score([5, 5] * 10 + [5]) == 150

    def test_all_nines(self):
        assert calculate_score([9, 0] * 10) == 90

    def test_spare_in_10th_frame(self):
        assert calculate_score([0] * 18 + [5, 5, 7]) == 17

    def test_strike_in_10th_frame(self):
        assert calculate_score([0] * 18 + [10, 3, 4]) == 17


class TestParseGame:
    def test_gutter_game(self):
        assert parse_game("-- -- -- -- -- -- -- -- -- --") == [0] * 20

    def test_perfect_game(self):
        assert parse_game("X X X X X X X X X XXX") == [10] * 12

    def test_spare(self):
        result = parse_game("5/ -- -- -- -- -- -- -- -- --")
        assert result[:3] == [5, 5, 0]

    def test_mixed_game(self):
        game = "X 7/ 7/ X -- X 23 6/ 7/ 6/3"
        score = calculate_score(parse_game(game))
        assert score == 133

    def test_all_spares(self):
        score = calculate_score(parse_game("5/ 5/ 5/ 5/ 5/ 5/ 5/ 5/ 5/ 5/5"))
        assert score == 150
