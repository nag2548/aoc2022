from aoc2022.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    pairs = [
        tuple(tuple(map(int, parts.split("-"))) for parts in line.split(","))
        for line in input_data.splitlines()
    ]
    return sum(
        1
        for (s1, e1), (s2, e2) in pairs
        if s1 <= s2 <= e1 and s1 <= e2 <= e1 or s2 <= s1 <= e2 and s2 <= e1 <= e2
    )


def part2(input_data: str) -> int:
    pairs = [
        tuple(tuple(map(int, parts.split("-"))) for parts in line.split(","))
        for line in input_data.splitlines()
    ]
    return sum(
        1
        for (s1, e1), (s2, e2) in pairs
        if not s2 > e1 and not e2 < s1 or not s1 > e2 and not e1 < s2
    )


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(4)))
    print("part 2:", part2(read_input_as_string(4)))
