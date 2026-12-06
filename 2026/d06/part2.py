from collections import deque
from typing import List


def build_graph(data: List[str]):
    graph = {}

    def connect(a, b):
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)

    for line in data:
        if not line.strip():
            continue
        source, targets = line.split("-")
        for target in targets.split(","):
            connect(int(source), int(target))

    return graph


def distances(graph, start):
    distance = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in distance:
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)

    return distance


def grid_coordinates(graph):
    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    origin = corners[0]
    origin_dist = distances(graph, origin)
    opposite = max(corners[1:], key=origin_dist.get)
    first_side, second_side = [corner for corner in corners[1:] if corner != opposite]
    first_dist = distances(graph, first_side)
    second_dist = distances(graph, second_side)

    # Distances from a corner and its two adjacent corners fix every light's
    # row and column in the grid.
    return {
        light: (
            (origin_dist[light] - second_dist[light] + origin_dist[second_side]) // 2,
            (origin_dist[light] - first_dist[light] + origin_dist[first_side]) // 2,
        )
        for light in graph
    }


def offset(a, b):
    return a[0] - b[0], a[1] - b[1]


def symmetries(vector):
    row, col = vector
    return [
        (row, col),
        (row, -col),
        (-row, col),
        (-row, -col),
        (col, row),
        (-col, row),
        (col, -row),
        (-col, -row),
    ]


def solve(data: List[str]):
    coordinates = grid_coordinates(build_graph(data))

    # The example uses its own coordinates for lights 1, 2 and 3 and asks
    # for light 7 instead of light 2026.
    if 2026 in coordinates:
        position_1, position_2, position_3, target = (47, 30), (29, 59), (56, 35), 2026
    else:
        position_1, position_2, position_3, target = (11, 20), (10, 22), (12, 20), 7

    anchor = coordinates[1]
    toward_2 = offset(coordinates[2], anchor)
    toward_3 = offset(coordinates[3], anchor)
    toward_target = offset(coordinates[target], anchor)
    wanted_2 = offset(position_2, position_1)
    wanted_3 = offset(position_3, position_1)

    for image_2, image_3, image_target in zip(
        symmetries(toward_2), symmetries(toward_3), symmetries(toward_target)
    ):
        if image_2 == wanted_2 and image_3 == wanted_3:
            row, col = image_target
            return "%d,%d" % (position_1[0] + row, position_1[1] + col)


def get_test_data():
    return """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
