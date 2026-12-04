from typing import List
from collections import defaultdict


def conflicting_distances(barcode: str) -> List[bool]:
    known = 0
    by_color = defaultdict(int)
    for i, color in enumerate(barcode):
        if color != "?":
            known |= 1 << i
            by_color[color] |= 1 << i

    conflicts = [False] * len(barcode)
    for distance in range(1, len(barcode)):
        pairs = ((known >> distance) & known).bit_count()
        same_color_pairs = sum(((mask >> distance) & mask).bit_count() for mask in by_color.values())
        conflicts[distance] = pairs > same_color_pairs
    return conflicts


def min_period(barcode: str) -> int:
    conflicts = conflicting_distances(barcode)
    # A length is valid exactly when no multiple of it is a conflicting distance.
    for length in range(1, len(barcode) + 1):
        if not any(conflicts[length::length]):
            return length
    return len(barcode)


def solve(data: List[str]):
    return min_period("".join(line.strip() for line in data))


def get_test_data():
    return """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""
