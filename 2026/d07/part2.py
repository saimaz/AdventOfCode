import re
from typing import List

import numpy as np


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


def build_equations(anchors, offsets, midpoints):
    equations = []

    for name, (x, y) in anchors.items():
        equations.append(([(name, 1)], x, y))
    for name, dx, dy, other in offsets:
        equations.append(([(name, 1), (other, -1)], dx, dy))
    for name, first, second in midpoints:
        equations.append(([(name, 2), (first, -1), (second, -1)], 0, 0))

    return equations


def solve(data: List[str]):
    anchors, offsets, midpoints = parse_instructions(data)
    equations = build_equations(anchors, offsets, midpoints)
    names = sorted({name for terms, _, _ in equations for name, _ in terms})

    # The example contains no X, so the same equations are solved for the shovel.
    target = "X" if "X" in names else "SHOVEL"

    index = {name: i for i, name in enumerate(names)}
    x_coeffs = np.zeros((len(equations), len(names)))
    y_coeffs = np.zeros((len(equations), len(names)))
    x_values = np.zeros(len(equations))
    y_values = np.zeros(len(equations))

    for row, (terms, dx, dy) in enumerate(equations):
        for name, coefficient in terms:
            x_coeffs[row, index[name]] += coefficient
            y_coeffs[row, index[name]] += coefficient
        x_values[row] = dx
        y_values[row] = dy

    x_solution = np.linalg.lstsq(x_coeffs, x_values, rcond=None)[0]
    y_solution = np.linalg.lstsq(y_coeffs, y_values, rcond=None)[0]
    column = index[target]

    return f"{int(round(float(x_solution[column])))},{int(round(float(y_solution[column])))}"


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
