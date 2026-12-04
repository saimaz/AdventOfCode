from typing import List, Tuple


def solve(data: List[str]) -> int:
    rows, cols = len(data), len(data[0])

    def get_neighbors(r: int, c: int) -> List[Tuple[int, int]]:
        neighbors = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if (dr, dc) != (0, 0) and 0 <= nr < rows and 0 <= nc < cols:
                    neighbors.append((nr, nc))
        return neighbors

    accessible = 0
    for r in range(rows):
        for c in range(cols):
            if data[r][c] == "@":
                rolls = sum(data[nr][nc] == "@" for nr, nc in get_neighbors(r, c))
                if rolls < 4:
                    accessible += 1

    return accessible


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
