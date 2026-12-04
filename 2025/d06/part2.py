from typing import List
import math


def calculate(numbers: List[int], operator: str) -> int:
    return sum(numbers) if operator == '+' else math.prod(numbers)


def solve(data: List[str]):
    width = max(len(row) for row in data)
    rows = [row.ljust(width) for row in data]
    number_rows = rows[:-1]
    operator_row = rows[-1]

    total = 0
    numbers = []
    operator = None

    for col in range(width):
        digits = ''.join(row[col] for row in number_rows).strip()
        if not digits and operator_row[col] == ' ':
            if numbers:
                total += calculate(numbers, operator)
            numbers = []
            operator = None
            continue
        if operator_row[col] in '+*':
            operator = operator_row[col]
        if digits:
            numbers.append(int(digits))

    if numbers:
        total += calculate(numbers, operator)
    return total


def get_test_data():
    return """
123 328  51 64
 45 64  387 23
  6 98  215 314
*   +   *   +
"""
