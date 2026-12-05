import re
from typing import List


def press(value: int, button: str, limit: int) -> int:
    if button == "oct":
        pressed = int(format(value, "o"))
    elif button == "bksp":
        digits = str(value)
        pressed = int(digits[:-1]) if len(digits) > 1 else 0
    elif button.startswith("*"):
        pressed = value * int(button[1:])
    elif button.startswith("/"):
        pressed = value // int(button[1:])
    elif "->" in button:
        old, new = button.split("->")
        pressed = int(str(value).replace(old, new))
    elif value == 0:
        pressed = int(button)
    else:
        pressed = int(str(value) + button)

    return pressed if pressed <= limit else value


def solve(data: List[str]):
    buttons = re.findall(r"\[([^\]]+)\]", data[0])
    limit = 10 ** 4 - 1
    reachable = {0}
    frontier = [0]

    while frontier:
        next_frontier = []
        for value in frontier:
            for button in buttons:
                pressed = press(value, button, limit)
                if pressed not in reachable:
                    reachable.add(pressed)
                    next_frontier.append(pressed)
        frontier = next_frontier

    return sum(reachable)


def get_test_data():
    return """
[9] [*9] [/2] [1->9] [oct] [bksp]
"""
