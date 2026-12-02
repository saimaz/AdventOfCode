from typing import List


def parse_ranges(data: List[str]):
    ranges = []
    for part in "".join(data).split(","):
        if part.strip():
            lo, hi = part.strip().split("-")
            ranges.append((int(lo), int(hi)))
    return ranges


def solve(data: List[str]):
    total = 0
    for lo, hi in parse_ranges(data):
        found = set()
        for length in range(len(str(lo)), len(str(hi)) + 1):
            for size in range(1, length // 2 + 1):
                if length % size != 0:
                    continue
                for chunk in range(10 ** (size - 1), 10 ** size):
                    n = int(str(chunk) * (length // size))
                    if lo <= n <= hi:
                        found.add(n)
        total += sum(found)
    return total


def get_test_data():
    return """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124
"""
