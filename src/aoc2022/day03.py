from aoc2022.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    return sum(
        ord(c) - ord("A") + 27 if c.isupper() else ord(c) - ord("a") + 1
        for line in input_data.splitlines()
        for c in set(line[len(line) // 2 :])
        if c in set(line[: len(line) // 2])
    )


def part2(input_data: str) -> int:
    lines = input_data.splitlines()
    result = 0
    for i in range(0, len(lines), 3):
        for c in set(lines[i]):
            if c in set(lines[i + 1]) and c in set(lines[i + 2]):
                result = result + (
                    ord(c) - ord("A") + 27 if c.isupper() else ord(c) - ord("a") + 1
                )
    return result


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(3)))
    print("part 2:", part2(read_input_as_string(3)))
