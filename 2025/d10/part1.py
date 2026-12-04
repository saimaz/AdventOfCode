import re
from typing import List
from collections import deque


def parse_machine(line):
    diagram = re.search(r"\[([^\]]*)\]", line).group(1)
    target = 0
    for index, light in enumerate(diagram):
        if light == "#":
            target |= 1 << index

    buttons = []
    for body in re.findall(r"\(([^)]*)\)", line):
        mask = 0
        for index in body.split(","):
            mask |= 1 << int(index)
        buttons.append(mask)

    return target, buttons


def fewest_presses(target, buttons):
    queue = deque([0])
    presses = {0: 0}

    while queue:
        state = queue.popleft()
        if state == target:
            return presses[state]
        for button in buttons:
            next_state = state ^ button
            if next_state not in presses:
                presses[next_state] = presses[state] + 1
                queue.append(next_state)


def solve(data: List[str]):
    total = 0

    for line in data:
        if line.strip():
            target, buttons = parse_machine(line)
            total += fewest_presses(target, buttons)

    return total


def get_test_data():
    return """
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""
