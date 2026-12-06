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


def solve(data: List[str]):
    graph = build_graph(data)

    # The wires form a square grid, so the middle light is the one with the
    # smallest longest distance to any other light.
    return min(graph, key=lambda light: max(distances(graph, light).values()))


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
