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

    total_score = 0
    for other, me in rounds:
        total_score = total_score + me
        if other == me:
            total_score = total_score + 3
        elif ((me - 2) % 3) == (other - 1):
            total_score = total_score + 6
    return total_score


def part2(input_data: str) -> int:
    point_map: dict[str, int] = {
        "A": 1,  # Rock
        "B": 2,  # Paper
        "C": 3,  # Scissors
        "X": 0,  # Lose
        "Y": 3,  # Draw
        "Z": 6,  # Win
    }
    rounds = [
        (point_map.get(x) for x in row.split(" ")) for row in input_data.splitlines()
    ]

    total_score = 0
    for other, round_result in rounds:
        total_score = total_score + round_result
        match round_result:
            case 0:
                me = ((other + 4) % 3) + 1
            case 3:
                me = other
            case 6:
                me = (other % 3) + 1
        total_score = total_score + me
    return total_score


if __name__ == "__main__":
    print("part 1: ", part1(read_input_as_string(2)))
    print("part 2: ", part2(read_input_as_string(2)))
