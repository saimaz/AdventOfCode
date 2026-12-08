from typing import List


def count_increases(depths: List[int]) -> int:
    count = 0
    for previous, current in zip(depths, depths[1:]):
        if current > previous:
            count += 1

    return count


def solve(data: List[str]):
    depths = [int(line) for line in data]
    return count_increases(depths)


def get_test_data():
    return """
199
200
208
210
200
207
240
269
260
263
"""
