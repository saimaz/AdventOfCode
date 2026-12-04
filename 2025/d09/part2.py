from typing import List
from bisect import bisect_right


def parse_points(data: List[str]):
    points = []
    for line in data:
        if line.strip():
            points.append(tuple(map(int, line.split(","))))
    return points


def sample_coords(values):
    # One sample per vertex coordinate plus one inside each gap, so that
    # consecutive samples cover every coordinate a rectangle can span.
    distinct = sorted(set(values))
    samples = []
    for a, b in zip(distinct, distinct[1:]):
        samples.append(a)
        if b - a > 1:
            samples.append(a + 1)
    samples.append(distinct[-1])
    return samples


def polygon_boundary(points):
    vertical = []
    horizontal = {}
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        if x1 == x2:
            vertical.append((x1, min(y1, y2), max(y1, y2)))
        else:
            horizontal.setdefault(y1, []).append((min(x1, x2), max(x1, x2)))
    return vertical, horizontal


def row_cells(py, xsamp, vertical, horizontal):
    crossings = sorted(x for x, lo, hi in vertical if lo <= py < hi)
    spans = horizontal.get(py, ())
    on_vertical = {x for x, lo, hi in vertical if lo <= py <= hi}
    cells = []
    for px in xsamp:
        if px in on_vertical or any(lo <= px <= hi for lo, hi in spans):
            cells.append(1)
        else:
            cells.append((len(crossings) - bisect_right(crossings, px)) % 2)
    return cells


def prefix_sums(grid):
    height = len(grid)
    width = len(grid[0])
    pref = [[0] * (width + 1) for _ in range(height + 1)]
    for j, row in enumerate(grid):
        run = 0
        for i, value in enumerate(row):
            run += value
            pref[j + 1][i + 1] = pref[j][i + 1] + run
    return pref


def solve(data: List[str]):
    points = parse_points(data)
    xsamp = sample_coords(x for x, _ in points)
    ysamp = sample_coords(y for _, y in points)
    vertical, horizontal = polygon_boundary(points)
    grid = [row_cells(py, xsamp, vertical, horizontal) for py in ysamp]
    pref = prefix_sums(grid)

    xindex = {x: i for i, x in enumerate(xsamp)}
    yindex = {y: i for i, y in enumerate(ysamp)}

    answer = 0
    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i + 1:]:
            area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
            if area <= answer:
                continue
            a, b = sorted((xindex[x1], xindex[x2]))
            c, d = sorted((yindex[y1], yindex[y2]))
            filled = (pref[d + 1][b + 1] - pref[c][b + 1]
                      - pref[d + 1][a] + pref[c][a])
            if filled == (b - a + 1) * (d - c + 1):
                answer = area
    return answer


def get_test_data():
    return """
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""
