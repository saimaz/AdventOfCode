import re
from typing import List


def parse_instructions(data: List[str]):
    anchors = {}
    offsets = []
    midpoints = []

    for line in data:
        line = line.strip()
        if not line:
            continue
        match = re.match(r"^(\w+) is at (-?\d+),(-?\d+)$", line)
        if match:
            anchors[match[1]] = (int(match[2]), int(match[3]))
            continue
        match = re.match(r"^(\w+) is ([-+]\d+),([-+]\d+) from (\w+)$", line)
        if match:
            offsets.append((match[1], int(match[2]), int(match[3]), match[4]))
            continue
        match = re.match(r"^(\w+) is between (\w+) and (\w+)$", line)
        if match:
            midpoints.append((match[1], match[2], match[3]))
            continue
        raise ValueError("unparsed: " + line)

    return anchors, offsets, midpoints


def resolve(target, anchors, offsets, midpoints):
    known = dict(anchors)

    changed = True
    while changed and target not in known:
        changed = False
        for name, dx, dy, other in offsets:
            if name not in known and other in known:
                x, y = known[other]
                known[name] = (x + dx, y + dy)
                changed = True
        for name, first, second in midpoints:
            if name not in known and first in known and second in known:
                x1, y1 = known[first]
                x2, y2 = known[second]
                known[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
                changed = True

    return known[target]


def solve(data: List[str]):
    anchors, offsets, midpoints = parse_instructions(data)
    x, y = resolve("SHOVEL", anchors, offsets, midpoints)
    return f"{x},{y}"


def get_test_data():
    return """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
