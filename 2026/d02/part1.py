from typing import List

COLORS = "roygbv"


def travel_distance(start, target):
    steps = (COLORS.index(target) - COLORS.index(start)) % len(COLORS)
    return steps or len(COLORS)


def solve(data: List[str]):
    program = "".join(line.strip() for line in data if line.strip())
    position = COLORS[0]
    total = 0
    for target in program:
        total += travel_distance(position, target)
        position = target
    return total


def get_test_data():
    return """
obbvb
"""
