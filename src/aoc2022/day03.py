from aoc2022.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    shared_items = [
        c
        for line in input_data.splitlines()
        for c in set(line[len(line) // 2 :])
        if c in set(line[: len(line) // 2])
    ]
    return sum(
        (ord(x) - ord("A") + 27 if x.isupper() else ord(x) - ord("a") + 1)
        for x in shared_items
    )


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(3)))
