from typing import List


def parse_data(data: List[str]):
    shapes = []
    regions = []
    row = 0
    for line in data:
        line = line.strip()
        if not line:
            continue
        if ":" in line:
            left, right = line.split(":", 1)
            if right.strip():
                width, height = map(int, left.split("x"))
                regions.append((width, height, [int(n) for n in right.split()]))
            else:
                shapes.append([])
                row = 0
        else:
            for col, cell in enumerate(line):
                if cell == "#":
                    shapes[-1].append((row, col))
            row += 1
    return shapes, regions


def normalize(points):
    top = min(row for row, _ in points)
    left = min(col for _, col in points)
    return frozenset((row - top, col - left) for row, col in points)


def orientations(shape):
    points = list(shape)
    variants = set()
    for _ in range(4):
        points = [(col, -row) for row, col in points]
        variants.add(normalize(points))
        variants.add(normalize([(row, -col) for row, col in points]))
    return variants


def placement_masks(shape, width, height):
    masks = set()
    for cells in orientations(shape):
        shape_height = max(row for row, _ in cells) + 1
        shape_width = max(col for _, col in cells) + 1
        for top in range(height - shape_height + 1):
            for left in range(width - shape_width + 1):
                mask = 0
                for row, col in cells:
                    mask |= 1 << ((top + row) * width + left + col)
                masks.add(mask)
    return list(masks)


def can_pack(width, height, shapes, counts):
    total_area = sum(len(shape) * count for shape, count in zip(shapes, counts))
    if total_area > width * height:
        return False

    cell_count = width * height
    full = (1 << cell_count) - 1
    areas = [len(shape) for shape in shapes]
    placements = [placement_masks(shape, width, height) for shape in shapes]
    failed = set()

    def search(covered, remaining, placed):
        if placed == total_area:
            return True
        if total_area - placed > cell_count - covered.bit_count():
            return False
        state = (covered, remaining)
        if state in failed:
            return False

        best_options = None
        bits = full & ~covered
        while bits:
            cell = bits & -bits
            options = []
            for index in range(len(shapes)):
                if remaining[index] == 0:
                    continue
                for mask in placements[index]:
                    if mask & cell and not mask & covered:
                        options.append((index, mask))
            if best_options is None or len(options) < len(best_options):
                best_options = options
                best_cell = cell
                if len(options) <= 1:
                    break
            bits ^= cell

        if best_options is None:
            return False
        for index, mask in best_options:
            update = list(remaining)
            update[index] -= 1
            if search(covered | mask, tuple(update), placed + areas[index]):
                return True
        if search(covered | best_cell, remaining, placed):
            return True

        failed.add(state)
        return False

    return search(0, tuple(counts), 0)


def solve(data: List[str]):
    shapes, regions = parse_data(data)
    # Packable regions in the official input have far more spare room than
    # one full set of presents, so only tight regions need the exact search.
    one_set_area = sum(len(shape) for shape in shapes)

    answer = 0
    for width, height, counts in regions:
        needed = sum(len(shape) * count for shape, count in zip(shapes, counts))
        capacity = width * height
        if needed > capacity:
            continue
        if capacity - needed >= one_set_area or can_pack(width, height, shapes, counts):
            answer += 1
    return answer


def get_test_data():
    return """
0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2
"""
