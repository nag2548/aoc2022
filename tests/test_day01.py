import pytest

from aoc2022.day01 import part1, part2


@pytest.fixture(name="example")
def example_fixture():
    return """1000
2000
3000

4000

5000
6000

7000
8000
9000

10000
"""


def test_part1(example):
    assert part1(example) == 24000


def test_part2(example):
    assert part2(example) == 45000
