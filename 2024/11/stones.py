from itertools import chain
from collections import Counter
from typing import Iterable


class Stone:
    value: int
    spent: bool

    def __init__(self, value):
        self.value = int(value)
        self.spent = False

    def tick(self):
        return chain(self.rule1(), self.rule2(), self.rule3())

    def rules(self):
        self.rule1()
        self.rule2()
        self.rule3()

    def rule1(self):
        if self.value == 0:
            yield Stone(1)
            self.spent = True

    def rule2(self):
        if self.spent:
            return
        value_str = str(self.value)
        digits = len(value_str)
        if digits % 2 == 0:
            yield Stone(value_str[: digits // 2])
            yield Stone(value_str[-digits // 2 :])
            self.spent = True

    def rule3(self):
        if not self.spent:
            yield Stone(self.value * 2024)

    def __repr__(self):
        return f"<Stone {self.value}>"


def load(input):
    return list(map(Stone, input.split()))


class Stones2:
    stones: Counter

    def __init__(self, values: Iterable[str]):
        self.stones = Counter(map(int, values))
        print(self.stones)

    def tick(self):
        new_stones = Counter()

        print(self.stones)
        for val, count in self.stones.items():
            print(f"val = {val} count={count}")
            if val == 0:
                new_stones[1] += count
            elif len(str(val)) % 2 == 0:
                print(val)
                value_str = str(val)
                digits = len(value_str) // 2
                new_stones[int(value_str[:digits])] += count
                new_stones[int(value_str[-digits:])] += count
            else:
                new_stones[val * 2024] += count

        self.stones = new_stones
        print(f"unique = {len(self.stones)} count = {self.stones.total()}")

    def run(self):
        for _ in range(75):
            self.tick()

        return self.stones.total()


def compute3(self, values: Iterable[int]):
    stones = Counter(map(int, values))
    transform3(stones, 75)


def transform3(self, stones, blinks):
    new_stones = Counter()

    for val, count in enumerate(self.stones):
        if val == 0:
            new_stones[1] += count
        elif len(str(val)) % 2 == 0:
            value_str = str(val)
            digits = len(value_str) // 2
            new_stones[value_str[: digits // 2]] += count
            new_stones[value_str[-digits // 2 :]] += count
        else:
            new_stones[val * 2024] += count

    self.stones = new_stones


def run(self):
    for _ in range(75):
        self.tick()

    return self.stones.total()


def run1(stones):
    print(stones)
    for _ in range(25):
        stones = list(chain(*map(lambda stone: stone.tick(), stones)))
    print(len(stones))


if __name__ == "__main__":
    run1(load("125 17"))
    # counts = [Stones2(s).run() for s in "0 89741 316108 7641 756 9 7832357 91".split()]
    count = Stones2("0 89741 316108 7641 756 9 7832357 91".split()).run()

    print(count)
