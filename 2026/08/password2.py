from math import sqrt, ceil


def calc_end_pos(seed, steps):
    return int(seed + steps * (steps + 1) / 2 - 1)


def calc_steps(seed, pos):
    b = 0.5
    a = 0.5
    c = seed - pos - 1

    discriminant = b**2 - 4 * a * c
    root1 = (-b + sqrt(discriminant)) / (2 * a)
    root2 = (-b - sqrt(discriminant)) / (2 * a)
    return max(root1, root2)


def test_calc_steps():
    assert calc_steps(5, 14) == 4
    assert calc_steps(5, 19) == 5
    assert calc_steps(5, 25) == 6
    assert calc_steps(5, 32) == 7
    assert calc_steps(5, 40) == 8
    assert calc_steps(5, 49) == 9
    assert calc_end_pos(5, 9) == 49
    assert calc_end_pos(5, 3) == 10


def calc_letter(seed, pos):

    size = calc_steps(len(seed), pos)
    offset = calc_end_pos(len(seed), ceil(size)) - pos

    new_pos = ceil(size) + offset - 1

    # print(f"<size={size} offset={offset} new_pos={new_pos}>")

    if new_pos < len(seed):
        return seed[new_pos]

    return calc_letter(seed, new_pos)


def test_calc_next_spot():
    assert calc_letter("abcde", 49) == "e"


if __name__ == "__main__":
    f = open("input", "r")
    seed, start, length = [
        line.strip().split(": ")[1] for line in f.readlines() if ":" in line
    ]

    make = ""
    for i in range(int(length)):
        pos = i + int(start) + 10**14 - 1
        make += calc_letter(seed, pos)
    print(make)
