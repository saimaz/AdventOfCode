from typing import List


def solve(data: List[str]):
    grid = [row.strip() for row in data if row.strip()]
    trees = [
        (row, col)
        for row, line in enumerate(grid)
        for col, ch in enumerate(line)
        if ch == "#"
    ]
    tree_set = set(trees)
    total = 0

    # A square is fixed by either of its diagonals, so each one is found twice
    for i, (r1, c1) in enumerate(trees):
        for r2, c2 in trees[i + 1:]:
            sum_r, sum_c = r1 + r2, c1 + c2
            dr, dc = r2 - r1, c2 - c1
            corners = [
                (sum_r - dc, sum_c + dr),
                (sum_r + dc, sum_c - dr),
            ]
            if any(r % 2 or c % 2 for r, c in corners):
                continue
            if all((r // 2, c // 2) in tree_set for r, c in corners):
                total += 1

    return total // 2


def get_test_data():
    return """
#######
#######
#######
#######
#######
#######
#######
"""
