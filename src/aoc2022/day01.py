from aoc2022.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    return max(sum(map(int, group.splitlines())) for group in input_data.split("\n\n"))


if __name__ == "__main__":
    print("part 1: ", part1(read_input_as_string(1)))
