from typing import List


def parse_ranges(data: List[str]):
    ranges = []
    for line in data:
        if "-" in line:
            start, end = map(int, line.split("-"))
            ranges.append((start, end))
    return ranges


def solve(data: List[str]):
    ranges = sorted(parse_ranges(data))
    total = 0
    covered_until = ranges[0][0] - 1

    for start, end in ranges:
        start = max(start, covered_until + 1)
        if end >= start:
            total += end - start + 1
            covered_until = end

    return total


def get_test_data():
    return """
3-5
10-14
16-20
12-18

1
5
8
11
17
32
"""
