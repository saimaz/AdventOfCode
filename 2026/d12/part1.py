from typing import List
from collections import deque
import heapq
import math

# Door order is west, east, north, south.
OPPOSITE = (1, 0, 3, 2)
STEP = ((0, -1), (0, 1), (-1, 0), (1, 0))


def read_section(lines, index):
    while index < len(lines) and not lines[index]:
        index += 1
    start = index
    while index < len(lines) and lines[index]:
        index += 1
    return lines[start:index], index


def parse_rooms(data: List[str]):
    rooms = {}
    index = 0
    while index < len(data):
        if not data[index].startswith("Room"):
            index += 1
            continue
        name = data[index].split('"')[1]
        pattern, index = read_section(data, index + 1)
        layout, index = read_section(data, index)
        rooms[name] = (pattern, layout)
    return rooms


def door_distances(layout):
    size = len(layout)
    mid = size // 2
    doors = ((mid, 0), (mid, size - 1), (0, mid), (size - 1, mid))
    distances = [[math.inf] * 4 for _ in range(4)]

    for start, (sr, sc) in enumerate(doors):
        steps = {(sr, sc): 0}
        queue = deque([(sr, sc)])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < size and 0 <= nc < size and layout[nr][nc] == ".":
                    if (nr, nc) not in steps:
                        steps[(nr, nc)] = steps[(r, c)] + 1
                        queue.append((nr, nc))
        for end, door in enumerate(doors):
            distances[start][end] = steps.get(door, math.inf)
    return distances


def combine(pattern, distances):
    size = len(pattern)
    mid = size // 2
    doors = ((mid, 0), (mid, size - 1), (0, mid), (size - 1, mid))
    result = [[math.inf] * 4 for _ in range(4)]

    for start, (sr, sc) in enumerate(doors):
        best = {(sr, sc, start): 0}
        queue = [(0, sr, sc, start)]
        while queue:
            cost, r, c, door = heapq.heappop(queue)
            if cost > best[(r, c, door)]:
                continue
            for next_door, weight in enumerate(distances[pattern[r][c]][door]):
                if cost + weight < best.get((r, c, next_door), math.inf):
                    best[(r, c, next_door)] = cost + weight
                    heapq.heappush(queue, (cost + weight, r, c, next_door))
            dr, dc = STEP[door]
            nr, nc = r + dr, c + dc
            if 0 <= nr < size and 0 <= nc < size:
                next_door = OPPOSITE[door]
                if cost + 1 < best.get((nr, nc, next_door), math.inf):
                    best[(nr, nc, next_door)] = cost + 1
                    heapq.heappush(queue, (cost + 1, nr, nc, next_door))
        for end, (er, ec) in enumerate(doors):
            result[start][end] = best.get((er, ec, end), math.inf)
    return result


def solve(data: List[str]) -> int:
    rooms = parse_rooms(data)
    level = {name: door_distances(layout) for name, (_, layout) in rooms.items()}

    # T's own diagram plus the eight recursive expansions from the puzzle.
    for _ in range(9):
        level = {name: combine(pattern, level) for name, (pattern, _) in rooms.items()}

    return level["T"][0][1]


def get_test_data():
    return """
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##

Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##

Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##

Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""
