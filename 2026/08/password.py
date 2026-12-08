def next_password(buf, pos, size):
    if pos == 0:
        slice = buf[pos + size - 1 :: -1]
    else:
        slice = buf[pos + size - 1 : pos - 1 : -1]
    return buf + slice


def make_password_seed(seed, start, length):

    pos = 0
    while len(seed) < start + length:
        seed = next_password(seed, pos, pos + 1)
        pos += 1

    return seed


def make_password(seed, start, length):
    return make_password_seed(seed, start, length)[start - 1 : start + length - 1]


def test_next_password():

    pass2 = next_password("abcde", 0, 1)
    assert pass2 == "abcdea"

    pass3 = next_password(pass2, 1, 2)
    assert pass3 == "abcdeacb"

    pass4 = next_password(pass3, 2, 3)
    assert pass4 == "abcdeacbedc"


def test_make_seed():

    seed = make_password_seed("abcde", 60, 8)

    assert (
        seed
        == "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"
    )


def test_make_password():

    password = make_password("abcde", 60, 8)

    assert password == "dceacbed"


if __name__ == "__main__":
    f = open("input", "r")
    seed, start, length = [
        line.strip().split(": ")[1] for line in f.readlines() if ":" in line
    ]

    print(make_password(seed, int(start), int(length)))
