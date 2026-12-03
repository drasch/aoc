from collections import defaultdict, deque


class GridException(BaseException):
    pass


DISTINCT = True  # change for part 1 or part 2


class Grid:
    grid: list[list[int | None]]
    width: int
    pos: tuple[int, int]

    def __init__(self, data_iter):
        self.grid = []
        for line in data_iter:
            line = line.strip()
            if not line or not len(line):
                break

            if not hasattr(self, "width"):
                self.width = len(line)

            assert self.width == len(line)

            self.grid.append(list(map(lambda x: None if x == "." else int(x), line)))

        print(self)

    def height_of(self, pos):
        return self.grid[pos[0]][pos[1]]

    @property
    def depth(self) -> int:
        return len(self.grid)

    def pos_in_bounds(self, pos):
        return pos[0] in range(0, self.depth) and pos[1] in range(0, self.width)

    def dfs(self, path, found, level=0):
        if level == 9:
            if distinct or path[-1] not in found:
                print(path)
                found.add(path[-1])
                return 1
            else:
                return 0

        level += 1
        search = ((-1, 0), (0, 1), (0, -1), (1, 0))

        score = 0

        for pos in search:
            new_pos = (path[-1][0] - pos[0], path[-1][1] - pos[1])
            if self.pos_in_bounds(new_pos):
                if self.height_of(new_pos) == level:
                    score += self.dfs(path + ((new_pos),), found, level)
        return score

    def run(self):
        score = 0
        for head_row in range(self.depth):
            for head_col in (i for i, h in enumerate(self.grid[head_row]) if h == 0):
                print((head_row, head_col))
                score += self.dfs(((head_row, head_col),), set())

        return score

    def __repr__(self):
        return f"<Grid height={self.depth} width={self.width}>"

    def print_grid(self):
        for i in range(self.depth):
            print(self.grid[i])


grid_data_test = """
89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732
""".split()

grid_data_test2 = """
10..9..
2...8..
3...7..
4567654
...8..3
...9..2
.....01
""".split()


def test_grid_loader():
    grid_sample = Grid(grid_data_test)
    assert grid_sample.grid[4][4] == 8


def test_grid_counter():
    grid_sample = Grid(grid_data_test)
    assert grid_sample.run() == 36


def test_grid_counter2():
    grid_sample = Grid(grid_data_test2)
    assert grid_sample.run() == 3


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
