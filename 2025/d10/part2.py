import re
from typing import List

from z3 import Int, Optimize, Sum, sat


def parse_machine(line):
    buttons = []
    for body in re.findall(r"\(([^)]*)\)", line):
        buttons.append([int(index) for index in body.split(",")])

    target_body = re.search(r"\{([^}]*)\}", line).group(1)
    targets = [int(value) for value in target_body.split(",")]

    return buttons, targets


def fewest_presses(buttons, targets):
    presses = [Int(f"press{i}") for i in range(len(buttons))]

    solver = Optimize()
    for press in presses:
        solver.add(press >= 0)
    for counter, target in enumerate(targets):
        affected = [press for button, press in zip(buttons, presses) if counter in button]
        solver.add(Sum(affected) == target)

    solver.minimize(Sum(presses))
    assert solver.check() == sat

    return sum(solver.model()[press].as_long() for press in presses)


def solve(data: List[str]):
    total = 0

    for line in data:
        if line.strip():
            buttons, targets = parse_machine(line)
            total += fewest_presses(buttons, targets)

    return total


def get_test_data():
    return """
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""
