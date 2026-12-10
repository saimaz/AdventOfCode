from typing import List
from collections import deque
import heapq
import math

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def parse_regions(data: List[str]):
    return [region.splitlines() for region in "\n".join(data).split("\n\n") if region.strip()]


def open_components(grid):
    seen = set()
    components = []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == '#' or (r, c) in seen:
                continue
            seen.add((r, c))
            queue = deque([(r, c)])
            cells = []
            while queue:
                x, y = queue.popleft()
                cells.append((x, y))
                for dx, dy in DIRECTIONS:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < len(grid) and 0 <= ny < len(grid[nx]):
                        if grid[nx][ny] != '#' and (nx, ny) not in seen:
                            seen.add((nx, ny))
                            queue.append((nx, ny))
            components.append(sorted(cells))
    return components


def build_robot(grid, cells):
    index = {cell: i for i, cell in enumerate(cells)}
    start = next(index[(r, c)] for r, c in cells if grid[r][c] == '@')
    goal = next(index[(r, c)] for r, c in cells if grid[r][c] == 'S')
    moves = []
    sources = []
    for dx, dy in DIRECTIONS:
        move = [index.get((x + dx, y + dy), i) for i, (x, y) in enumerate(cells)]
        origin = [[] for _ in cells]
        for i, target in enumerate(move):
            origin[target].append(i)
        moves.append(move)
        sources.append(origin)
    return len(cells), moves, sources, start, goal


def single_distances(size, sources, goal):
    dist = [-1] * size
    dist[goal] = 0
    queue = deque([goal])
    while queue:
        state = queue.popleft()
        for origin in sources:
            for previous in origin[state]:
                if dist[previous] < 0:
                    dist[previous] = dist[state] + 1
                    queue.append(previous)
    return dist


def pair_distances(size_a, size_b, sources_a, sources_b, goal_a, goal_b):
    goal = goal_a * size_b + goal_b
    dist = [-1] * (size_a * size_b)
    dist[goal] = 0
    queue = deque([goal])
    while queue:
        state = queue.popleft()
        a, b = divmod(state, size_b)
        for origin_a, origin_b in zip(sources_a, sources_b):
            for previous_a in origin_a[a]:
                for previous_b in origin_b[b]:
                    previous = previous_a * size_b + previous_b
                    if dist[previous] < 0:
                        dist[previous] = dist[state] + 1
                        queue.append(previous)
    return dist


def shortest_instructions(grid):
    robots = [build_robot(grid, cells) for cells in open_components(grid)]
    sizes = [robot[0] for robot in robots]
    count = len(robots)

    def encode(states):
        code = 0
        for size, state in zip(reversed(sizes), reversed(states)):
            code = code * size + state
        return code

    def decode(code):
        states = []
        for size in sizes:
            code, state = divmod(code, size)
            states.append(state)
        return states

    start = encode([robot[3] for robot in robots])
    goal = encode([robot[4] for robot in robots])

    # The longest shortest word of any single pair of robots never overestimates the full answer
    pair_tables = [
        (i, j, sizes[j], pair_distances(sizes[i], sizes[j], robots[i][2], robots[j][2], robots[i][4], robots[j][4]))
        for i in range(count) for j in range(i + 1, count)
    ]
    single_table = single_distances(sizes[0], robots[0][2], robots[0][4]) if count == 1 else None

    def estimate(states):
        best = max((table[states[i] * size_j + states[j]] for i, j, size_j, table in pair_tables), default=0)
        if single_table:
            best = max(best, single_table[states[0]])
        return best

    if start == goal:
        return 0

    cheapest = {start: 0}
    heap = [(estimate(decode(start)), 0, start)]
    while heap:
        _, steps, code = heapq.heappop(heap)
        if cheapest[code] < steps:
            continue
        if code == goal:
            return steps
        states = decode(code)
        for direction in range(len(DIRECTIONS)):
            following = encode([robot[1][direction][state] for robot, state in zip(robots, states)])
            if cheapest.get(following, math.inf) <= steps + 1:
                continue
            cheapest[following] = steps + 1
            heapq.heappush(heap, (steps + 1 + estimate(decode(following)), steps + 1, following))


def solve(data: List[str]):
    answer = 1
    for grid in parse_regions(data):
        answer *= shortest_instructions(grid)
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
