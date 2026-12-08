import pandas as pd
import numpy as np
from collections import Counter, defaultdict
from copy import copy


def parse_input(lines):
    raw_symbols = defaultdict(lambda: defaultdict(list))

    for line in lines:
        symbol, command = line.split(" is ")
        raw_symbols[symbol]["commands"].append(command)
        if "command" not in raw_symbols[symbol]:
            raw_symbols[symbol]["command"] = command

    return raw_symbols


def define_at(symbols, symbol, data):
    _, point = data["command"].split("at ")
    pointx, pointy = point.split(",")

    return [({symbol + "x": 1}, int(pointx)), ({symbol + "y": 1}, int(pointy))]


def define_from(symbols, symbol, data):
    point, source = data["command"].split(" from ")
    pointx, pointy = point.split(",")

    symbols[symbol]["deps"].append(source)
    symbols[source]["provides"].append(symbol)

    return [
        ({symbol + "x": 1, source + "x": -1}, int(pointx)),
        ({symbol + "y": 1, source + "y": -1}, int(pointy)),
    ]


def define_between(symbols, symbol, data):
    _, sources = data["command"].split("between ")
    sourcea, sourceb = sources.split(" and ")

    symbols[symbol]["deps"] += [sourcea, sourceb]
    symbols[sourcea]["provides"].append(symbol)
    symbols[sourceb]["provides"].append(symbol)

    return [
        ({symbol + "x": -1, sourcea + "x": 0.5, sourceb + "x": 0.5}, 0),
        ({symbol + "y": -1, sourcea + "y": 0.5, sourceb + "y": 0.5}, 0),
    ]


def build_commands(symbols):
    lines = []
    for symbol, data in copy(symbols).items():
        for command in data["commands"]:
            if "at" in command:
                new_lines = define_at(symbols, symbol, {"command": command})

            elif "from" in command:
                new_lines = define_from(symbols, symbol, {"command": command})

            elif "between" in command:
                new_lines = define_between(symbols, symbol, {"command": command})

            lines += new_lines

    return lines


def make_matrix(lines):
    vars = {k for A, b in lines for k in A.keys()}

    vars = [var for var in iter(vars)]
    vars_lookup = {var: num for num, var in enumerate(vars)}

    A = []
    cols = len(vars)
    b = []

    for Av, b_i in lines:
        Arow = [0] * cols
        b.append(b_i)

        for k, v in Av.items():
            Arow[vars_lookup[k]] = v

        A.append(Arow)

    print(f"(rows = {len(lines)} cols = {len(vars)} ) ")
    A = np.array(A)
    b = np.array(b)

    print(f"(rows = {A.shape} cols = {len(vars)} ) ")

    return A, b, vars


def solve(A, b, vars, targets):

    x, res, rank, s = np.linalg.lstsq(A, b, rcond=None)
    solutions = [x[vars.index(t)] for t in targets]

    return dict(zip(targets, solutions))


def test_raw_symbol():
    symbols = parse_input(["A is at 10606,13707", "B is +17,-161 from A"])
    assert len(symbols) == 2
    assert symbols["A"]["command"] == "at 10606,13707"


def test_values():
    symbols = parse_input(["A is at 10606,13707", "B is +17,-161 from A"])
    commands = build_commands(symbols)
    left, right = commands[0]
    assert left == {"Ax": 1}
    assert right == 10606
    left, right = commands[1]
    assert left == {"Ay": 1}
    assert right == 13707


def test_between():
    symbols = parse_input(
        ["A is at 10606,13707", "B is +17,-161 from A", "C is between A and B"]
    )
    commands = build_commands(symbols)
    left, right = commands[-2]
    assert left["Cx"] == -1
    assert left["Ax"] == 0.5
    assert left["Bx"] == 0.5
    assert right == 0
    left, right = commands[-1]
    assert left["Cy"] == -1
    assert left["Ay"] == 0.5
    assert left["By"] == 0.5
    assert right == 0


def test_input():
    f = open("input_test", "r")
    symbols = parse_input(line.strip() for line in f.readlines())
    commands = build_commands(symbols)
    A, b, vars = make_matrix(commands)

    assert A.shape == (16, 18)
    assert len(A) == len(commands)
    assert len(b) == len(commands)
    assert len(vars) == len(A[0])


def test_var_count():
    f = open("input", "r")
    # symbols = parse_input(line.strip() for line in f.readlines() if "G" not in line)
    symbols = parse_input(line.strip() for line in f.readlines())
    commands = build_commands(symbols)

    counts = Counter([v for c, _ in commands for v, _ in c.items()])

    vars = [v for v, c in counts.items() if c == 1]
    vars_left = len(set([v for v, c in counts.items() if c > 1]))

    commands_left = [
        c
        for c, _ in commands
        if len({v for v, _ in c.items() if v not in set(vars)}) > 0
    ]
    print(vars)
    assert len(vars) == 104
    assert (vars_left, len(commands_left)) == (1670, 1582)


def test_solve():
    f = open("input_test", "r")
    symbols = parse_input(line.strip() for line in f.readlines() if "G" not in line)
    commands = build_commands(symbols)
    A, b, vars = make_matrix(commands)

    result = solve(A, b, vars, ["SHOVELx", "SHOVELy"])
    assert round(result["SHOVELx"]) == 10185
    assert round(result["SHOVELy"]) == 13797


if __name__ == "__main__":
    with open("input", "r") as f:
        symbols = parse_input(line.strip() for line in f.readlines())
        commands = build_commands(symbols)

        A, b, vars = make_matrix(commands)

        for k, v in solve(A, b, vars, ["Xx", "Xy", "SHOVELx", "SHOVELy"]).items():
            print(k, int(round(v)))
