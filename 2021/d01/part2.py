from typing import List


def count_increases(values: List[int]) -> int:
    count = 0
    for previous, current in zip(values, values[1:]):
        if current > previous:
            count += 1

    return count


def window_sums(depths: List[int], window_size: int) -> List[int]:
    return [sum(depths[i:i + window_size]) for i in range(len(depths) - window_size + 1)]


def solve(data: List[str]):
    depths = [int(line) for line in data]
    sums = window_sums(depths, 3)
    return count_increases(sums)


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
