from typing import List


def best_joltage(bank: str) -> int:
    first = max(bank[:-1])
    second = max(bank[bank.index(first) + 1:])
    return int(first + second)


def solve(data: List[str]):
    banks = [line.strip() for line in data if line.strip()]
    return sum(best_joltage(bank) for bank in banks)


def get_test_data():
    return """
987654321111111
811111111111119
234234234234278
818181911112111
"""
