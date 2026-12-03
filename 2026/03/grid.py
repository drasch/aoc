from collections import defaultdict, deque


class GridException(BaseException):
    pass


class Grid:
    grid: list[str]
    width: int

    def __init__(self, data_iter):
        self.grid = []
        for line in data_iter:
            line = line.strip()
            if not line or not len(line):
                break

            if not hasattr(self, "width"):
                self.width = len(line)

            assert self.width == len(line)

            self.grid.append(line)

        print(self)

    @property
    def height(self):
        return len(self.grid)

    def pos_in_bounds(self, pos):
        return pos[0] in range(0, self.height) and pos[1] in range(0, self.width)

    def is_tree(self, pos):
        # print(f"<is_tree? {pos} {self.grid[pos[0]][pos[1]]}>")
        return self.pos_in_bounds(pos) and self.grid[pos[0]][pos[1]] == "#"

    def run(self):
        count = 0
        print(f"{self} <min {min(self.width, self.height)}>")
        for size in range(2, min(self.width, self.height) + 1):
            for startx in range(self.width - size + 1):
                for starty in range(self.height - size + 1):
                    corners = (
                        (starty, startx),
                        (starty + size - 1, startx),
                        (starty, startx + size - 1),
                        (starty + size - 1, startx + size - 1),
                    )
                    # print(corners)
                    if all(
                        map(
                            lambda pos: self.pos_in_bounds(pos) and self.is_tree(pos),
                            corners,
                        )
                    ):
                        count += 1

        return count

    def run_rotations(self):
        count = 0
        print(f"{self} <min {min(self.width, self.height)}>")
        for size in range(2, min(self.width, self.height) + 1):
            # print(f"<size = {size}>")
            for startx in range(self.width - size + 1):
                for starty in range(self.height - size + 1):
                    # print(f"<size = {size} startx={startx} starty={starty}>")
                    for rotate in range(size - 1):
                        corners = (
                            (starty, startx + rotate),
                            (starty + size - 1 - rotate, startx),
                            (starty + rotate, startx + size - 1),
                            (starty + size - 1, startx + size - 1 - rotate),
                        )
                        # print(corners)
                        if all(
                            map(
                                lambda pos: (
                                    self.pos_in_bounds(pos) and self.is_tree(pos)
                                ),
                                corners,
                            )
                        ):
                            count += 1

        return count

    def __repr__(self):
        return f"<Grid height={self.height} width={self.width}>"

    def print_grid(self):
        for i in range(self.height):
            print(self.grid[i])


grid_data_test = """#...#
.....
.....
.....
#...#
""".split()

grid_data_test2 = """#####
#####
#####
#####
#####
""".split()

grid_data_test3 = """#.#.#
.....
#.#.#
.....
#.#.#
""".split()


def test_grid_loader():
    grid_sample = Grid(grid_data_test)
    assert grid_sample.grid[4][4] == "#"


def test_grid_counter():
    grid_sample = Grid(grid_data_test)
    assert grid_sample.run() == 1


def test_grid_counter2():
    grid_sample = Grid(grid_data_test2)
    assert grid_sample.run() == 30


def test_grid_counter3():
    grid_sample = Grid(grid_data_test3)
    assert grid_sample.run() == 5


def test_grid_counter3_rotations():
    grid_sample = Grid(grid_data_test3)
    assert grid_sample.run_rotations() == 6


def file_grid():
    with open("input") as file:
        grid = Grid(file)
        return grid


grid_sample = Grid(grid_data_test)


__all__ = ["grid"]


def gen_grid_sample():
    return Grid(grid_data_test)


if __name__ == "__main__":
    print(grid_sample.run())
    grid = file_grid()
    print(grid.run())
    print(grid.run_rotations())
