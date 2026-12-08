from io import StringIO


def make_password(seed, start, length):
    needed_left = calc_needed_left(start)
    fake_length = len(seed)
    seed = bytearray(seed, "ascii")
    last_slice = b""
    slice = b""
    pos = 0
    size = pos + 1
    while fake_length < start + length:
        last_slice = slice

        slice = seed[pos : pos + size][::-1]

        if fake_length < needed_left + length * 2:
            seed += slice

        pos += 1
        size += 1
        fake_length += len(slice)
        from random import randint

        if randint(0, 10000) == 0:
            from math import log10

            print(f"pos: {pos} l:{fake_length} log: {log10(fake_length)}")

    #    print(f"pos: {pos} size: {size}")
    #     print(f"fl: {fake_length} len_slice: {len(slice)} slice: {slice}")
    #
    # print(
    #     f"fl: {fake_length} len_slice: {len(last_slice + slice)} slice: {last_slice + slice}"
    # )
    return (last_slice + slice)[
        fake_length - start - 2 : fake_length - start + length - 2
    ]


def test_make_password():

    password = make_password("abcde", 60, 8)

    assert password == b"dceacbed"


def calc_needed_left(start):
    from math import sqrt, ceil

    return ceil(sqrt(1 + 4 * 2 * start) / 2)


def test_calc_n():

    # start = 10**14
    start = 60
    assert calc_needed_left(start) == 11
    assert calc_needed_left(10**14) == 14142136


if __name__ == "__main__":
    f = open("input", "r")
    seed, start, length = [
        line.strip().split(": ")[1] for line in f.readlines() if ":" in line
    ]

    print(make_password(seed, int(start) + 10**14, int(length)))
