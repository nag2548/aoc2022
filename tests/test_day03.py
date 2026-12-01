import pytest

from aoc2022.day03 import part1, part2


@pytest.fixture(name="example")
def example_fixture():
    return """vJrwpWtwJgWrhcsFMMfFFhFp
jqHRNqRjqzjGDLGLrsFMfFZSrLrFZsSL
PmmdzqPrVvPwwTWBwg
wMqvLMZHhHMvwLHjbvcjnnSBnvTQFn
ttgJtRGJQctTZtZT
CrZsJsPPZsGzwwsLwLmpwMDw
"""


def test_part1(example):
    assert part1(example) == 157


def test_part2(example):
    assert part2(example) == 70
