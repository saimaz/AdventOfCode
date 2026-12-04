from typing import List


def find_start(data: List[str]):
    for r, row in enumerate(data):
        c = row.find('S')
        if c != -1:
            return r, c


def solve(data: List[str]):
    start_r, start_c = find_start(data)
    splits = 0
    beams = {start_c}

    for row in data[start_r + 1:]:
        next_beams = set()
        for c in beams:
            if not 0 <= c < len(row):
                continue
            if row[c] == '^':
                splits += 1
                next_beams.update((c - 1, c + 1))
            else:
                next_beams.add(c)
        beams = next_beams

    return splits


def get_test_data():
    return """
.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............
"""
