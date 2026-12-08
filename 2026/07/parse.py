from points import Point


def calc(symbols, target, func):
    target = str(target)

    def memoize():
        if "value" not in symbols[target]:
            # print(f"calculating {target}")
            symbols[target]["value"] = func()

        # print(f" sourcing {target} == {symbols[target]['value']}")
        return symbols[target]["value"]

    return memoize


def parse_input(lines):
    raw_symbols = {}

    for line in lines:
        symbol, command = line.split(" is ")
        raw_symbols[symbol] = {"command": command}

    return raw_symbols


def define_at(symbols, symbol, data):
    _, point = data["command"].split("at ")
    pointx, pointy = point.split(",")
    # symbols[symbol]["value"] = Point(int(pointx), int(pointy))
    symbols[symbol]["calc"] = calc(
        symbols, symbol, lambda: Point(int(pointx), int(pointy))
    )


def define_from(symbols, symbol, data):
    point, source = data["command"].split(" from ")
    pointx, pointy = point.split(",")
    symbols[symbol]["calc"] = calc(
        symbols,
        symbol,
        lambda: symbols[source]["calc"]() + Point(int(pointx), int(pointy)),
    )


def define_between(symbols, symbol, data):
    _, sources = data["command"].split("between ")
    sourcea, sourceb = sources.split(" and ")
    symbols[symbol]["calc"] = calc(
        symbols,
        symbol,
        lambda: symbols[sourcea]["calc"]().between(symbols[sourceb]["calc"]()),
    )


def build_commands(symbols):
    for symbol, data in symbols.items():
        if "at" in data["command"]:
            define_at(symbols, symbol, data)

        elif "from" in data["command"]:
            define_from(symbols, symbol, data)

        elif "between" in data["command"]:
            define_between(symbols, symbol, data)


def test_raw_symbol():
    symbols = parse_input(["A is at 10606,13707", "B is +17,-161 from A"])
    assert len(symbols) == 2
    assert symbols["A"]["command"] == "at 10606,13707"


def test_values():
    symbols = parse_input(["A is at 10606,13707", "B is +17,-161 from A"])
    build_commands(symbols)
    symbols["A"]["calc"]()
    assert symbols["A"]["value"] == Point(10606, 13707)


def test_calc():
    symbols = parse_input(["A is at 10606,13707", "B is +17,-161 from A"])
    build_commands(symbols)
    assert symbols["B"]["calc"]() == Point(10623, 13546)


def test_between():
    symbols = parse_input(
        ["A is at 10606,13707", "B is +17,-161 from A", "C is between A and B"]
    )
    build_commands(symbols)
    symbols["B"]["value"] = symbols["B"]["calc"]()
    assert symbols["C"]["calc"]() == Point(10614, 13626)


if __name__ == "__main__":
    with open("input", "r") as f:
        symbols = parse_input(line.strip() for line in f.readlines())
        build_commands(symbols)
        print(symbols["SHOVEL"]["calc"]())
        print(symbols["X"]["calc"]())
