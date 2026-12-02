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
        for half_len in range(1, len(str(hi)) // 2 + 1):
            for half in range(10 ** (half_len - 1), 10 ** half_len):
                n = int(str(half) * 2)
                if lo <= n <= hi:
                    total += n
    return total


def get_test_data():
    return """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124
"""
