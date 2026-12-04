CHARS = {*"roygbv"}

TEST_DATA = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""".split()


def find_possible(barcode, length):
    possible_chars = [
        {barcode[c] for c in range(p, len(barcode), length) if barcode[c] != "?"}
        for p in range(length)
    ]
    return possible_chars


def process_barcode(barcode):
    print(barcode)
    for length in range(1, len(barcode) + 1):
        possibles = find_possible(barcode, length)
        if all([len(s) <= 1 for s in possibles]):
            return length


def test_find_possible():
    possibles = find_possible(TEST_DATA[0], 1)
    assert possibles == [{"b", "r", "g"}]
    possibles = find_possible(TEST_DATA[0], 2)
    assert possibles == [{"b", "r", "g"}, {"r", "b", "g"}]
    possibles = find_possible(TEST_DATA[0], 3)
    assert possibles == [{"r"}, {"g"}, {"b"}]


def test_find_length():
    assert process_barcode(TEST_DATA[0]) == 3
    assert process_barcode(TEST_DATA[1]) == 2
    assert process_barcode(TEST_DATA[2]) == 5
    assert process_barcode(TEST_DATA[3]) == 4
    assert process_barcode(TEST_DATA[4]) == 1
    assert process_barcode(TEST_DATA[5]) == 1


if __name__ == "__main__":
    with open("input", "r") as f:
        print(sum(process_barcode(bc.strip()) for bc in TEST_DATA))
        print(sum(process_barcode(bc.strip()) for bc in f.readlines()))
    with open("input", "r") as f:
        print(process_barcode("".join(f.read().split())))
