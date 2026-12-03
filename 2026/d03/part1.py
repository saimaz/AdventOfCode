from typing import List


def solve(data: List[str]):
    grid = [row.strip() for row in data if row.strip()]
    tree_cols = [{col for col, ch in enumerate(row) if ch == "#"} for row in grid]
    squares = 0

    for top, top_cols in enumerate(tree_cols):
        for bottom in range(top + 1, len(grid)):
            side = bottom - top
            shared = top_cols & tree_cols[bottom]
            squares += sum(col + side in shared for col in shared)

    return squares


def get_test_data():
    return """
#####
#####
#####
#####
#####
"""
