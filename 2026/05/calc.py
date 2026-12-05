from itertools import product
from functools import reduce
from typing import LiteralString, Collection


def calc(value: int, button: str):
    raw_button = button.strip("[]")

    new_value = None
    if raw_button.isnumeric():
        new_value = str(value) + raw_button
    elif raw_button[0] == "*":
        mult = int(raw_button[1:])
        new_value = value * mult
    elif raw_button[0] == "/":
        div = int(raw_button[1:])
        new_value = value // div
    elif "->" in raw_button:
        old, new = raw_button.split("->")
        new_value = str(value).replace(old, new)
    elif "oct" == raw_button:
        new_value = int(oct(value)[2:])
    elif "bksp" == raw_button:
        new_value = int("0" + str(value)[:-1])

    if new_value is None:
        raise Exception(f"invalid button {button}")

    if len(str(new_value)) > 4:
        new_value = value

    return int(new_value)


def run_pushes(pushes: Collection[LiteralString | str]):
    return reduce(lambda value, button: calc(value, button), pushes, 0)


def reachables(buttons: list[LiteralString], presses: int | None = 3):
    if presses is None:
        presses = 3
    reachable = set([0])
    old_size = 0
    for i in range(1, presses + 1):
        reachable |= {run_pushes(pushes) for pushes in product(buttons, repeat=i)}
        if old_size == len(reachable):
            break

        old_size = len(reachable)
    return reachable


def reachables2(buttons: list[LiteralString], presses: int | None = 3):
    if presses is None:
        presses = 3
    reachable = set([0])
    old_size = 0
    while True:
        new_reachable = set()
        for button in buttons:
            for num in reachable:
                new_reachable.add(calc(num, button))

        reachable |= new_reachable

        if old_size == len(reachable):
            break
        old_size = len(reachable)

        # presses -= 1
        # if presses == 0:
        #     break

    return reachable


def run_input(input, presses=None):
    buttons = input.split()
    reachable = reachables(buttons, presses)
    return sum(reachable)


def run_input2(input, presses=None):
    buttons = input.split()
    reachable = reachables2(buttons, presses)
    return sum(reachable)


def test_append():
    assert 59 == calc(5, "[9]")
    assert 9 == calc(0, "[9]")


def test_mult():
    assert 1353 == calc(123, "[*11]")
    assert 0 == calc(0, "[*11]")


def test_div():
    assert 16 == calc(118, "[/7]")
    assert 2 == calc(16, "[/7]")


def test_replace():
    assert 808 == calc(101, "[1->8]")
    assert 8 == calc(0, "[0->8]")


def test_oct():
    assert 173 == calc(123, "[oct]")
    assert 255 == calc(173, "[oct]")


def test_bksp():
    assert 2 == calc(26, "[bksp]")
    assert 0 == calc(2, "[bksp]")


def test_run_pushes():
    assert 0 == run_pushes([])
    assert 1 == run_pushes("9 oct bksp".split())
    assert 2 == run_pushes("9 /2 /2".split())
    assert 2 == run_pushes("[9] [/2] [/2]".split())


def test_reachables():
    assert {
        0,
        1,
        2,
        4,
        5,
        8,
        9,
        11,
        13,
        36,
        40,
        49,
        81,
        89,
        99,
        119,
        121,
        143,
        729,
        819,
        891,
        999,
    } == reachables("[9] [*9] [/2] [1->9] [oct] [bksp]".split())
    assert {
        0,
        1,
        2,
        4,
        5,
        8,
        9,
        11,
        13,
        36,
        40,
        49,
        81,
        89,
        99,
        119,
        121,
        143,
        729,
        819,
        891,
        999,
    } == reachables2("[9] [*9] [/2] [1->9] [oct] [bksp]".split())


if __name__ == "__main__":
    with open("input", "r") as f:
        buttons = f.read().strip()
        print(run_input(buttons))
        print(run_input2("[9] [*9] [/2] [1->9] [oct] [bksp]", 50))
        print(run_input2(buttons, 50))
