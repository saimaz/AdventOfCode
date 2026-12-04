from typing import List


def parse_points(data: List[str]):
    points = []
    for line in data:
        if line.strip():
            points.append(tuple(map(int, line.split(","))))
    return points


def solve(data: List[str]):
    points = parse_points(data)
    answer = 0
    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i + 1:]:
            area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
            answer = max(answer, area)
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
