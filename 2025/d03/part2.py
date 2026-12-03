from typing import List


def best_joltage(bank: str, count: int = 12) -> int:
    to_drop = len(bank) - count
    stack = []
    for digit in bank:
        while to_drop > 0 and stack and stack[-1] < digit:
            stack.pop()
            to_drop -= 1
        stack.append(digit)
    # Leftover drops only happen on a non-increasing stack, so the tail is the smallest part
    return int("".join(stack[:count]))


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
