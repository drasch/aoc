from collections.abc import Sequence
from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int

    @classmethod
    def from_tuple(cls, s: Sequence):
        return cls(x=s[0], y=s[1])

    def __neg__(self):
        return Point(-self.x, -self.y)

    def __add__(self, other):
        if isinstance(other, Point):
            return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if isinstance(other, Point):
            return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            return Point(self.x * other, self.y * other)

    def __floordiv__(self, other):
        if isinstance(other, int):
            return Point(self.x // other, self.y // other)

    def between(self, other):
        diff = other - self
        return self + diff // 2


def test_point():
    assert Point(4, 3) + Point(8, 9) == Point(12, 12)
    assert Point(4, 3) - Point(8, 9) == Point(-4, -6)


def test_point_transform():
    assert Point(4, 3) // 2 == Point(2, 1)
    assert Point(4, 3) * 2 == Point(8, 6)


def test_point_between():
    assert Point(123, 456).between(Point(121, 464)) == Point(122, 460)
