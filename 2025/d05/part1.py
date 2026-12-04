from typing import List


def parse_ranges(data: List[str]):
    ranges = []
    for line in data:
        if "-" in line:
            start, end = map(int, line.split("-"))
            ranges.append((start, end))
    return ranges


def parse_ids(data: List[str]):
    return [int(line) for line in data if line.strip() and "-" not in line]


def solve(data: List[str]):
    ranges = parse_ranges(data)
    ids = parse_ids(data)
    return sum(any(start <= x <= end for start, end in ranges) for x in ids)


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
