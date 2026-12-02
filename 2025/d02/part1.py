from typing import List


def solve(data: List[str]):
    ranges = []
    for part in ",".join(data).split(","):
        part = part.strip()
        if not part:
            continue
        lo, hi = part.split("-")
        ranges.append((int(lo), int(hi)))

    total = 0
    for lo, hi in ranges:
        # An invalid ID is s repeated twice. Generate candidates by half-length.
        for half_len in range(1, 6):
            start = 1 if half_len == 1 else 10 ** (half_len - 1)
            for s in range(start, 10 ** half_len):
                n = int(str(s) * 2)
                if lo <= n <= hi:
                    total += n
    return total


def get_test_data():
    return """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124
"""
