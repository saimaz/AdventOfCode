import re
from typing import List


def press(value: int, button: str) -> int:
    if button == "oct":
        return int(format(value, "o"))
    if button == "bksp":
        digits = str(value)
        return int(digits[:-1]) if len(digits) > 1 else 0
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    if value == 0:
        return int(button)
    return int(str(value) + button)


def solve(data: List[str]):
    buttons = re.findall(r"\[([^\]]+)\]", data[0])
    reachable = {0}
    frontier = {0}

    for _ in range(3):
        frontier = {press(value, button) for value in frontier for button in buttons}
        reachable |= frontier

    return sum(reachable)


def get_test_data():
    return """
[9] [*9] [/2] [1->9] [oct] [bksp]
"""
