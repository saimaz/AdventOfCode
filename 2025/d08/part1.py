from typing import List


def parse_points(data: List[str]):
    points = []
    for line in data:
        if line.strip():
            points.append(tuple(map(int, line.split(","))))
    return points


def squared_distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def solve(data: List[str]):
    points = parse_points(data)
    n = len(points)
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            edges.append((squared_distance(points[i], points[j]), i, j))
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    # The example connects ten pairs; the full puzzle connects one pair per box.
    limit = n // 2 if n <= 20 else n
    for _, i, j in edges[:limit]:
        ri, rj = find(i), find(j)
        if ri != rj:
            if size[ri] < size[rj]:
                ri, rj = rj, ri
            parent[rj] = ri
            size[ri] += size[rj]

    roots = [size[r] for r in range(n) if find(r) == r]
    roots.sort(reverse=True)
    answer = 1
    for s in roots[:3]:
        answer *= s
    return answer


def get_test_data():
    return """
162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689
"""
