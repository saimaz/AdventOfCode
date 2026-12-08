from typing import List


def find_rating(data: List[str], keep_most_common: bool) -> int:
    candidates = data
    for index in range(len(data[0])):
        if len(candidates) == 1:
            break
        ones = sum(line[index] == "1" for line in candidates)
        zeros = len(candidates) - ones
        if ones >= zeros:
            keep = "1" if keep_most_common else "0"
        else:
            keep = "0" if keep_most_common else "1"
        candidates = [line for line in candidates if line[index] == keep]
    return int(candidates[0], 2)


def solve(data: List[str]):
    oxygen = find_rating(data, True)
    co2 = find_rating(data, False)
    return oxygen * co2


def get_test_data():
    return """
00100
11110
10110
10111
10101
01111
00111
11100
10000
11001
00010
01010
"""
