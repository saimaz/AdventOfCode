from collections import deque
from typing import List

from z3 import Bool, Not, Or, PbEq, Solver, is_true, sat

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


def build_domains(data, cells, index):
    domains = [
        set(ALL_SHAPES) if data[r][c] == "." else {SHAPES[data[r][c]]}
        for r, c in cells
    ]

    for i, (r, c) in enumerate(cells):
        for direction, (dr, dc) in OFFSETS.items():
            if (r + dr, c + dc) not in index:
                domains[i] = matching(domains[i], direction, False)

    return domains


def propagate(domains, cells, index):
    pending = deque(range(len(cells)))
    queued = set(pending)

    while pending:
        i = pending.popleft()
        queued.discard(i)
        r, c = cells[i]

        for direction, (dr, dc) in OFFSETS.items():
            j = index.get((r + dr, c + dc))
            if j is None:
                continue

            connections = {direction in shape for shape in domains[i]}
            if len(connections) != 1:
                continue

            narrowed = matching(domains[j], OPPOSITE[direction], connections.pop())
            if narrowed != domains[j]:
                domains[j] = narrowed
                if j not in queued:
                    pending.append(j)
                    queued.add(j)


def build_edges(cells, index):
    # South and east only, so each edge is listed once.
    edges = []
    variables = []
    incident = [[] for _ in cells]
    by_direction = {}

    for i, (r, c) in enumerate(cells):
        for direction in ("D", "R"):
            dr, dc = OFFSETS[direction]
            j = index.get((r + dr, c + dc))
            if j is None:
                continue

            k = len(edges)
            edges.append((i, j))
            variables.append(Bool(f"e{k}"))
            incident[i].append(k)
            incident[j].append(k)
            by_direction[i, direction] = k
            by_direction[j, OPPOSITE[direction]] = k

    return edges, variables, incident, by_direction


def find_components(count, edges, chosen):
    adjacency = [[] for _ in range(count)]
    for (a, b), selected in zip(edges, chosen):
        if selected:
            adjacency[a].append(b)
            adjacency[b].append(a)

    seen = [False] * count
    components = []

    for start in range(count):
        if seen[start]:
            continue
        seen[start] = True
        stack = [start]
        component = []

        while stack:
            current = stack.pop()
            component.append(current)
            for neighbor in adjacency[current]:
                if not seen[neighbor]:
                    seen[neighbor] = True
                    stack.append(neighbor)

        components.append(component)

    return components


def find_loop(cells, domains, edges, variables, incident, by_direction):
    solver = Solver()

    for cell_edges in incident:
        solver.add(PbEq([(variables[k], 1) for k in cell_edges], 2))

    for i, domain in enumerate(domains):
        if len(domain) != 1:
            continue
        shape = next(iter(domain))
        for direction in OFFSETS:
            k = by_direction.get((i, direction))
            if k is not None:
                solver.add(variables[k] if direction in shape else Not(variables[k]))

    while True:
        assert solver.check() == sat
        model = solver.model()
        chosen = [is_true(model.eval(variable)) for variable in variables]
        components = find_components(len(cells), edges, chosen)

        if len(components) == 1:
            return chosen

        components.sort(key=len, reverse=True)
        for component in components[1:]:
            inside = set(component)
            crossing = []
            for i in component:
                for k in incident[i]:
                    a, b = edges[k]
                    other = b if a == i else a
                    if other not in inside:
                        crossing.append(variables[k])
            solver.add(Or(crossing))


def solve(data: List[str]):
    cells = [
        (r, c)
        for r, row in enumerate(data)
        for c, tile in enumerate(row)
        if tile != "#"
    ]
    index = {cell: i for i, cell in enumerate(cells)}

    domains = build_domains(data, cells, index)
    propagate(domains, cells, index)
    edges, variables, incident, by_direction = build_edges(cells, index)
    chosen = find_loop(cells, domains, edges, variables, incident, by_direction)

    total = 0
    for i, (r, c) in enumerate(cells):
        connected = frozenset(
            direction
            for direction in OFFSETS
            if (i, direction) in by_direction and chosen[by_direction[i, direction]]
        )
        total += PRINT_TIME[connected] * (1 + r + 1000 * c)

    return total


def get_test_data():
    return """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""
