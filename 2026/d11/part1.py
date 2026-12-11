import re
from typing import List

INSTRUCTION_RE = re.compile(r"^acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?$")


def run_instruction(acc: int, line: str) -> int:
    offset, minuend, cond, limit = INSTRUCTION_RE.match(line).groups()
    if cond == "<" and not acc < int(limit):
        return acc
    if cond == ">" and not acc > int(limit):
        return acc
    if offset is not None:
        return acc + int(offset)
    return int(minuend) - acc


def solve(data: List[str]):
    acc = 2026
    for line in data:
        if line.strip():
            acc = run_instruction(acc, line.strip())
    return acc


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
