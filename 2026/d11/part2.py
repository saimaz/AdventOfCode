import math
import re
from typing import List

INSTRUCTION_RE = re.compile(r"^acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?$")


def parse_line(line: str):
    offset, minuend, cond, limit = INSTRUCTION_RE.match(line).groups()
    limit = None if limit is None else int(limit)
    if offset is not None:
        return "add", int(offset), cond, limit
    return "sub", int(minuend), cond, limit


def clip(intervals, low, high):
    clipped = []
    for start, end in intervals:
        start, end = max(start, low), min(end, high)
        if start <= end:
            clipped.append([start, end])
    return clipped


def merge(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def reverse_step(targets, op, value, cond, limit):
    if op == "add":
        sources = [[start - value, end - value] for start, end in targets]
    else:
        sources = [[value - end, value - start] for start, end in targets]

    if cond is None:
        return merge(sources)

    if cond == "<":
        taken = clip(sources, -math.inf, limit - 1)
        skipped = clip(targets, limit, math.inf)
    else:
        taken = clip(sources, limit + 1, math.inf)
        skipped = clip(targets, -math.inf, limit)

    return merge(taken + skipped)


def solve(data: List[str]):
    instructions = [parse_line(line.strip()) for line in data if line.strip()]

    intervals = [[2026, 2026]]
    for instruction in reversed(instructions):
        intervals = reverse_step(intervals, *instruction)

    return sum(end - start + 1 for start, end in intervals)


def get_test_data():
    return """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""
