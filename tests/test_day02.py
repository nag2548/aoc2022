import pytest

from aoc2022.day02 import part1, part2


@pytest.fixture(name="example")
def example_fixture():
    return """A Y
B X
C Z
"""


def test_part1(example):
    assert part1(example) == 15


def test_part2(example):
    assert part2(example) == 12
