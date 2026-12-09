from typing import List
from collections import Counter

COLORS = "roygbv"


def travel_distance(start, target):
    steps = (COLORS.index(target) - COLORS.index(start)) % len(COLORS)
    return steps or len(COLORS)


def furthest_available(position, remaining):
    options = [color for color in COLORS if remaining[color] > 0]
    return max(options, key=lambda color: travel_distance(position, color))


def solve(data: List[str]):
    program = "".join(line.strip() for line in data if line.strip())
    remaining = Counter(program)
    position = COLORS[0]
    total = 0
    while sum(remaining.values()):
        target = furthest_available(position, remaining)
        total += travel_distance(position, target)
        position = target
        remaining[target] -= 1
    return total


def get_test_data():
    return """
rybryb
"""
