from points import Point


def parse_input(lines):
    raw_symbols = {}

    for line in lines:
        symbol, command = line.split(" is ")
        raw_symbols[symbol] = {"command": command}

    return raw_symbols


def build_commands(symbols):
    for symbol, data in symbols.items():
        print(data)
        if "at" in data["command"]:
            _, point = data["command"].split("at ")
            pointx, pointy = point.split(",")
            symbols[symbol]["value"] = Point(int(pointx), int(pointy))

        elif "from" in data["command"]:
            print(data["command"])
            point, source = data["command"].split(" from ")
            pointx, pointy = point.split(",")
            symbols[symbol]["calc"] = lambda: (
                symbols[source]["value"] + Point(int(pointx), int(pointy))
            )


def test_raw_symbol():
    symbols = parse_input(["A is at 10606,13707", "B is +17,-161 from A"])
    assert len(symbols) == 2
    assert symbols["A"]["command"] == "at 10606,13707"


def test_values():
    symbols = parse_input(["A is at 10606,13707", "B is +17,-161 from A"])
    build_commands(symbols)
    assert symbols["A"]["value"] == Point(10606, 13707)


def test_calc():
    symbols = parse_input(["A is at 10606,13707", "B is +17,-161 from A"])
    build_commands(symbols)
    assert symbols["B"]["calc"]() == Point(10623, 13546)


if __name__ == "__main__":
    with open("input_test", "r") as f:
        parse_input(f.readlines())
