from typing import List, Tuple
from collections import deque


def solve(data: List[str]) -> int:
    grid = [list(row) for row in data]
    rows, cols = len(grid), len(grid[0])

    def get_neighbors(r: int, c: int) -> List[Tuple[int, int]]:
        neighbors = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if (dr, dc) != (0, 0) and 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "@":
                    neighbors.append((nr, nc))
        return neighbors

    rolls = {}
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "@":
                rolls[(r, c)] = len(get_neighbors(r, c))
                if rolls[(r, c)] < 4:
                    queue.append((r, c))

    removed = 0
    while queue:
        r, c = queue.popleft()
        grid[r][c] = "."
        removed += 1
        for nr, nc in get_neighbors(r, c):
            rolls[(nr, nc)] -= 1
            if rolls[(nr, nc)] == 3:
                queue.append((nr, nc))

    return removed


def get_test_data():
    return """
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
"""
