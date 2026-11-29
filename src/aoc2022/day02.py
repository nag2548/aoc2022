from aoc2022.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    item_map: dict[str, int] = {
        "A": 1,  # Rock
        "B": 2,  # Paper
        "C": 3,  # Scissors
        "X": 1,  # Rock
        "Y": 2,  # Paper
        "Z": 3,  # Scissors
    }
    rounds = [
        (item_map.get(x) for x in row.split(" ")) for row in input_data.splitlines()
    ]

    result = 0
    for other, me in rounds:
        result = result + me
        if other == me:
            result = result + 3
        elif ((me - 2) % 3) == (other - 1):
            result = result + 6
    return result


if __name__ == "__main__":
    print("part 1: ", part1(read_input_as_string(2)))
