from typing import List, Tuple


def parse_command(line: str) -> Tuple[str, int]:
    direction, amount = line.split()
    return direction, int(amount)


def final_position(data: List[str]) -> Tuple[int, int]:
    horizontal = 0
    depth = 0
    aim = 0

    for line in data:
        direction, amount = parse_command(line)
        if direction == "forward":
            horizontal += amount
            depth += aim * amount
        elif direction == "down":
            aim += amount
        elif direction == "up":
            aim -= amount

    return horizontal, depth


def solve(data: List[str]):
    horizontal, depth = final_position(data)
    return horizontal * depth


def get_test_data():
    return """
forward 5
down 5
forward 8
up 3
down 8
forward 2
"""
