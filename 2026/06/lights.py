from collections import defaultdict
from functools import reduce


def find_middle(edges, corners, borders):
    width = (2 * len(corners) + len(borders)) // 4
    print(width)

    middle = width - 1  # // 2

    radius_nodes = dict(zip(list(corners), [{c} for c in corners]))
    visited = defaultdict(set)

    for start in radius_nodes.keys():
        for _ in range(middle):
            # print(nodes)
            # print(visited)
            next_nodes = {
                next_node
                for node in iter(radius_nodes[start])
                for next_node in edges[node]
                if next_node not in visited[start]  # and next_node not in corners
            }
            visited[start] |= next_nodes
            radius_nodes[start] = next_nodes

    result = reduce(lambda x, y: x & y, radius_nodes.values())
    # print(result)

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


def test_find_border():
    edges = parse_input(INPUT.split())
    corners, borders = preprocess_graph((edges))
    nodes = find_middle(edges, corners, borders)
    assert nodes == {6}


if __name__ == "__main__":
    f = open("input", "r")
    edges = parse_input(map(lambda ll: ll.strip(), f.readlines()))
    corners, borders = preprocess_graph((edges))
    result = find_middle(edges, corners, borders)
    print(result)
