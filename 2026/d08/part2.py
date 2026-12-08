from math import isqrt
from typing import List

OFFSET = 100000000000000


def parse_parameters(data: List[str]):
    parameters = {}
    for line in data:
        label, value = line.split(":", 1)
        parameters[label.strip()] = value.strip()
    return parameters["Seed"], int(parameters["Password start"]), int(parameters["Password length"])


def length_after(base: int, steps: int) -> int:
    return base + steps * (steps + 1) // 2


def block_step(base: int, position: int) -> int:
    low, high = 1, isqrt(2 * (position - base)) + 1
    while low < high:
        middle = (low + high) // 2
        if length_after(base, middle) >= position:
            high = middle
        else:
            low = middle + 1
    return low


def character_at(seed: str, position: int) -> str:
    base = len(seed)

    # Each appended block is the reverse of an earlier slice, so a position in
    # the final string maps back to a position in a shorter prefix.
    while position > base:
        step = block_step(base, position)
        offset = position - length_after(base, step - 1)
        position = 2 * step - offset

    return seed[position - 1]


def solve(data: List[str]):
    seed, start, length = parse_parameters(data)
    start += OFFSET
    return "".join(character_at(seed, position) for position in range(start, start + length))


def get_test_data():
    return """
Seed: abcde
Password start: 60
Password length: 8
"""
