from collections import deque
from typing import List

OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
OFFSETS = {"U": (-1, 0), "R": (0, 1), "D": (1, 0), "L": (0, -1)}
SHAPES = {
    "|": frozenset(("U", "D")),
    "-": frozenset(("L", "R")),
    "F": frozenset(("D", "R")),
    "7": frozenset(("D", "L")),
    "L": frozenset(("U", "R")),
    "J": frozenset(("U", "L")),
}
PRINT_TIME = {
    frozenset(("U", "D")): 2,
    frozenset(("L", "R")): 3,
    frozenset(("D", "R")): 5,
    frozenset(("D", "L")): 7,
    frozenset(("U", "R")): 11,
    frozenset(("U", "L")): 13,
}
ALL_SHAPES = set(SHAPES.values())


def matching(domain, direction, connected):
    return {shape for shape in domain if (direction in shape) == connected}


def solve(data: List[str]):
    height = len(data)
    width = len(data[0])
    domains = []

    for row in data:
        domain_row = []
        for tile in row:
            if tile == "#":
                domain_row.append(set())
            elif tile == ".":
                domain_row.append(set(ALL_SHAPES))
            else:
                domain_row.append({SHAPES[tile]})
        domains.append(domain_row)

    def inside(r, c):
        return 0 <= r < height and 0 <= c < width

    for r in range(height):
        for c in range(width):
            if data[r][c] == "#":
                continue
            for direction, (dr, dc) in OFFSETS.items():
                nr, nc = r + dr, c + dc
                if not inside(nr, nc) or data[nr][nc] == "#":
                    domains[r][c] = matching(domains[r][c], direction, False)

    pending = deque(
        (r, c) for r in range(height) for c in range(width) if data[r][c] != "#"
    )
    queued = set(pending)

    while pending:
        r, c = pending.popleft()
        queued.discard((r, c))

        for direction, (dr, dc) in OFFSETS.items():
            nr, nc = r + dr, c + dc
            if not inside(nr, nc) or data[nr][nc] == "#":
                continue

            connections = {direction in shape for shape in domains[r][c]}
            if len(connections) != 1:
                continue

            narrowed = matching(domains[nr][nc], OPPOSITE[direction], connections.pop())
            if narrowed != domains[nr][nc]:
                domains[nr][nc] = narrowed
                if (nr, nc) not in queued:
                    pending.append((nr, nc))
                    queued.add((nr, nc))

    answer = 0
    for r in range(height):
        for c in range(width):
            if len(domains[r][c]) == 1:
                shape = next(iter(domains[r][c]))
                answer += PRINT_TIME[shape] * (1 + r + 1000 * c)

    return answer


def get_test_data():
    return """
...#..
......
F...F.
L..7..
......
...#..
"""
