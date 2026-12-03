import pytest
from part1 import solve as solve_part1
from part2 import solve as solve_part2


@pytest.mark.parametrize(
    "program, solution",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_examples_part1(program, solution):
    result = solve_part1(program)
    assert result == solution, (
        f"ERROR For input {program}: Expected {solution}, got {result}."
    )


@pytest.mark.parametrize(
    "program, solution",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_examples_part2(program, solution):
    result = solve_part2(program)
    assert result == solution, (
        f"ERROR For input {program}: Expected {solution}, got {result}."
    )
