from typing import List


def most_common_bits(data: List[str]) -> str:
    bits = []
    for column in zip(*data):
        ones = column.count("1")
        bits.append("1" if ones >= len(column) - ones else "0")
    return "".join(bits)


def solve(data: List[str]):
    gamma_bits = most_common_bits(data)
    epsilon_bits = "".join("0" if bit == "1" else "1" for bit in gamma_bits)
    return int(gamma_bits, 2) * int(epsilon_bits, 2)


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
