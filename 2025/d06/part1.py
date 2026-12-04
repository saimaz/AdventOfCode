from typing import List
import math


def is_blank_column(rows: List[str], col: int) -> bool:
    return all(row[col] == ' ' for row in rows)


def find_groups(rows: List[str]) -> List[range]:
    groups = []
    col = 0
    width = len(rows[0])
    while col < width:
        if is_blank_column(rows, col):
            col += 1
            continue
        start = col
        while col < width and not is_blank_column(rows, col):
            col += 1
        groups.append(range(start, col))
    return groups


def solve(data: List[str]):
    width = max(len(row) for row in data)
    rows = [row.ljust(width) for row in data]
    number_rows = rows[:-1]
    operator_row = rows[-1]

    total = 0
    for group in find_groups(rows):
        numbers = [int(row[group.start:group.stop]) for row in number_rows if row[group.start:group.stop].strip()]
        operator = operator_row[group.start:group.stop].strip()
        total += sum(numbers) if operator == '+' else math.prod(numbers)
    return total


def get_test_data():
    return """
123 328  51 64
 45 64  387 23
  6 98  215 314
*   +   *   +
"""
