from typing import List
from collections import Counter


def count_ids(data: List[str]):
    return Counter(line.strip() for line in data if line.strip())


def multiply(ids: List[str]) -> int:
    product = 1
    for item in ids:
        product *= int(item)

    return product


def solve(data: List[str]):
    counts = count_ids(data)
    ranking = sorted(counts, key=lambda item: (-counts[item], int(item)))

    return multiply(ranking[:3])


def get_test_data():
    return """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
