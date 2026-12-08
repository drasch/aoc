from collections import defaultdict
from itertools import product
from functools import reduce


def find_row(node, edges, visited, down=False, flip=False):
    choices = edges[node]

    choices = [
        edge for edge in sorted(edges[node], key=lambda n: len(edges[n])) if not visited
    ]

    if down ^ flip:
        return choices[-1]
    else:
        return choices[1]


def find_side(edges, start, visited):
    # print(f"<start={start} visited={visited}>")
    side = [start]
    current_node = start
    while True:
        next_node, *_ = [
            n
            for n in edges[current_node]
            if len(edges[n]) <= 3 and n not in visited and n not in side
        ]
        side.append(next_node)
        current_node = next_node
        if len(edges[current_node]) == 2:
            break

    return side


def find_sides(edges, start):

    top = find_side(edges, start, set())

    left = find_side(edges, top[0], set(top))
    right = find_side(edges, top[-1], set(top))

    return top, left, right


def shortest_path(start, end, edges, width, visited):
    # print(f"start={start}, end={end}, next={edges[start]}, visited={visited}")
    if width == 0:
        return None

    for next_node in edges[start]:
        if next_node in visited:
            continue
        if next_node == end:
            return [start, end]

        path = shortest_path(next_node, end, edges, width - 1, visited | set([start]))

        if path is not None:
            return [start, *path]


def make_grid(edges, corner):
    top, left, right = find_sides(edges, corner)
    rows = [top]

    visited = set(top)
    for i in range(1, len(left)):
        row = [left[i]]
        for j in range(1, len(top)):
            remaining = set(edges[rows[i - 1][j]]) - visited
            assert len(remaining) == 1
            next_node = remaining.pop()
            assert row[-1] in edges[next_node]
            row.append(next_node)
        # row = shortest_path(left[i], right[i], edges, width, visited)
        assert row[-1] == right[i]
        rows.append(row)
        visited |= set(row)

    return rows


def find_middle(edges, corners, borders):
    width = (2 * len(corners) + len(borders)) // 4

    middle = width - 1  # // 2

    radius_nodes = dict(zip(list(corners), [{c} for c in corners]))
    visited = defaultdict(set)

    for start in radius_nodes.keys():
        for _ in range(middle):
            next_nodes = {
                next_node
                for node in iter(radius_nodes[start])
                for next_node in edges[node]
                if next_node not in visited[start]  # and next_node not in corners
            }
            visited[start] |= next_nodes
            radius_nodes[start] = next_nodes

    result = reduce(lambda x, y: x & y, radius_nodes.values())

    return result


def preprocess_graph(edges):
    corners = {n for n, e in edges.items() if len(e) == 2}
    borders = {n for n, e in edges.items() if len(e) == 3}

    return corners, borders


def parse_input(text_edges):
    edges = defaultdict(list)
    for edge_list in text_edges:
        left, rights = edge_list.split("-")
        for right in rights.split(","):
            edges[int(left)].append(int(right))
            edges[int(right)].append(int(left))

    return edges


INPUT = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def test_parse_input():
    edges = parse_input(INPUT.split())
    assert len(edges) == 9
    assert sum([len(e) for e in edges.values()])
    assert 8 in edges[3]
    assert 1 in edges[6]


def test_preprocess_graph():
    edges = parse_input(INPUT.split())
    corners, borders = preprocess_graph((edges))
    assert len(corners) == 4
    assert len(borders) == 4
    for i in (4, 2, 7, 3):
        assert i in corners
    for i in (9, 5, 8, 1):
        assert i in borders


def test_find_middle():
    edges = parse_input(INPUT.split())
    corners, borders = preprocess_graph((edges))
    nodes = find_middle(edges, corners, borders)
    assert nodes == {6}


def test_find_side():
    edges = parse_input(INPUT.split())
    # corners, borders = preprocess_graph((edges))

    side = find_side(edges, 4, set([1]))  # force "right"
    assert side == [4, 9, 2]

    side = find_side(edges, 4, set([9]))  # force "down"
    assert side == [4, 1, 3]

    side = find_side(edges, 2, set([9]))  # force "down"
    assert side == [2, 5, 7]

    top, left, right = find_sides(edges, 4)
    assert top == [4, 1, 3]
    assert left == [4, 9, 2]
    assert right == [3, 8, 7]


def test_make_grid():
    edges = parse_input(INPUT.split())
    corners, _ = preprocess_graph((edges))

    grid = [[2, 5, 7], [9, 6, 8], [4, 1, 3]]
    assert grid == make_grid(edges, list(corners)[0])
    rev_edges = reverse_edges(edges)
    grid = [[2, 9, 4], [5, 6, 1], [7, 8, 3]]
    assert grid == make_grid(rev_edges, list(corners)[0])
    grid = [[3, 1, 4], [8, 6, 9], [7, 5, 2]]
    assert grid == make_grid(edges, list(corners)[1])
    grid = [[4, 1, 3], [9, 6, 8], [2, 5, 7]]
    assert grid == make_grid(edges, list(corners)[2])

    grid = [[4, 9, 2], [1, 6, 5], [3, 8, 7]]
    rev_edges = reverse_edges(edges)
    assert grid == make_grid(rev_edges, list(corners)[2])


def test_find_value():
    edges = parse_input(INPUT.split())
    corners, _ = preprocess_graph((edges))

    grid = make_grid(edges, list(corners)[0])

    assert (2, 1) == find_value(grid, 1)
    assert (0, 0) == find_value(grid, 2)


def find_value(grid, value):
    for r, col in enumerate(grid):
        for c, val in enumerate(col):
            if value == val:
                return r, c


def validate_grid(grid, coordinates):
    coordinates_find = [
        ((r, c), val)
        for val_search in [1, 2, 3]
        for r, col in enumerate(grid)
        for c, val in enumerate(col)
        if val_search == val
    ]

    def calc_diff(coordinates):
        point_1 = coordinates[0][0]
        point_2 = coordinates[1][0]

        print(
            f"point1={point_1} point2={point_2} {(point_1[0] - point_2[0], point_1[1] - point_2[1])}"
        )
        return (point_1[0] - point_2[0], point_1[1] - point_2[1])

    calc_diff(coordinates)
    calc_diff(coordinates_find)

    for (r, c), val in coordinates:
        try:
            if grid[r][c] != val:
                return False
        except IndexError:
            return False

    return True


def reverse_edges(edges):
    rev_edges = {n: list(reversed(e)) for n, e in edges.items()}
    return rev_edges


def search_grid(edges):
    corners, borders = preprocess_graph((edges))
    corners = list(corners)
    width = (2 * len(corners) + len(borders)) // 4
    print(width)

    checks = (((47, 30), 1), ((29, 59), 2), ((56, 35), 3))

    rev_edges = reverse_edges(edges)

    for corner, edges_instance in product(corners, [edges, rev_edges]):
        grid = make_grid(edges_instance, corner)
        if validate_grid(grid, checks):
            return [
                (r, c)
                for r, col in enumerate(grid)
                for c, val in enumerate(col)
                if val == 2026
            ]


if __name__ == "__main__":
    f = open("input", "r")
    edges = parse_input(map(lambda ll: ll.strip(), f.readlines()))
    corners, borders = preprocess_graph((edges))
    result = find_middle(edges, corners, borders)
    print(result)

    print(search_grid(edges))
