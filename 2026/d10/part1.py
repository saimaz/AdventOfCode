from typing import List
from collections import deque
import math


def parse_regions(data: List[str]):
    return [region.splitlines() for region in "\n".join(data).split("\n\n") if region.strip()]


def find_cells(grid, symbol):
    return [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == symbol]


def walk_distances(grid, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]):
                if grid[nr][nc] != '#' and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))
    return dist


def min_total_walk(grid):
    robots = find_cells(grid, '@')
    shelters = find_cells(grid, 'S')
    costs = []
    for robot in robots:
        dist = walk_distances(grid, robot)
        costs.append([dist.get(shelter, math.inf) for shelter in shelters])

    best = [math.inf] * (1 << len(shelters))
    best[0] = 0
    for taken, total in enumerate(best):
        robot = bin(taken).count('1')
        if total == math.inf or robot >= len(robots):
            continue
        for j in range(len(shelters)):
            if not taken >> j & 1:
                after = taken | 1 << j
                best[after] = min(best[after], total + costs[robot][j])
    return best[-1]


def solve(data: List[str]):
    answer = 1
    for grid in parse_regions(data):
        answer *= min_total_walk(grid)
    return answer


def get_test_data():
    return """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""
