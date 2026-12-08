def make_password(seed, start, length):

    pos = 0
    while len(seed) < start + length:
        size = pos + 1

        if pos == 0:
            slice = seed[pos + size - 1 :: -1]
        else:
            slice = seed[pos + size - 1 : pos - 1 : -1]

        pos += 1
        seed += slice

    return seed[start - 1 : start + length - 1]


def test_make_password():

    password = make_password("abcde", 60, 8)

    assert password == "dceacbed"


if __name__ == "__main__":
    f = open("input", "r")
    seed, start, length = [
        line.strip().split(": ")[1] for line in f.readlines() if ":" in line
    ]

    print(make_password(seed, int(start), int(length)))
