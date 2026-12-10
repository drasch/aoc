from circuit import DIRS, Grid, pos_add

LINES = """
..#
.#.
#..
""".split()


TEST_GRID1 = """
...#..
......
F...F.
L..7..
......
...#..
""".split()

TEST_GRID1_FILLED="""
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
""".split()

TEST_GRID2 ="""
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""".split()

TEST_GRID2_FILLED="""
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
""".split()

def make():
    return Grid(LINES)

def make1():
    return Grid(TEST_GRID1)

def test_dirs_are_four_orthogonal_steps():
    assert set(DIRS) == {(1, 0), (0, 1), (-1, 0), (0, -1)}
    assert DIRS == ((-1, 0), (0, 1), (1, 0), (0, -1))  # up, right, down, left


def test_pos_add():
    assert pos_add((1, 2), (-1, 3)) == (0, 5)


def test_dimensions_and_line_stripping():
    g = make()
    assert (g.rows, g.cols) == (3, 3)
    assert "".join(g.grid[0]) == "..#"


def test_getitem_is_row_then_col():
    g = Grid(["abc", "def"])
    assert g[(0, 2)] == "c"
    assert g[(1, 0)] == "d"


def test_contains_bounds():
    g = Grid(["abc", "def"])  
    assert (1, 2) in g
    assert (0, 0) in g
    assert (2, 0) not in g
    assert (0, 3) not in g
    assert (-1, 0) not in g
    assert (0, -1) not in g


def test_surrounding_pos_center_has_four():
    assert set(make().surrounding_pos((1, 1))) == {(0, 1), (2, 1), (1, 0), (1, 2)}


def test_surrounding_pos_corner_clipped():
    assert set(make().surrounding_pos((0, 0))) == {(1, 0), (0, 1)}


def test_surrounding_open_only_dots():
    # neighbors of (1,1): (0,1)='.', (2,1)='.', (1,0)='.', (1,2)='.'
    assert set(make().surrounding_open((1, 1))) == {(0, 1), (2, 1), (1, 0), (1, 2)}
    # neighbors of (0,1): (1,1)='#', (0,0)='.', (0,2)='#'
    assert set(make().surrounding_open((0, 1))) == {(0, 0)}


# DIRS index: 0=up (-1,0), 1=right (0,1), 2=down (1,0), 3=left (0,-1)
UP, RIGHT, DOWN, LEFT = range(4)


def test_blocked_out_of_bounds():
    g = make()
    assert g.blocked((0, 0), UP)
    assert g.blocked((0, 0), LEFT)
    assert g.blocked((2, 2), DOWN)
    assert g.blocked((2, 2), RIGHT)


def test_blocked_by_wall():
    g = make()
    assert g.blocked((0, 1), RIGHT)  # (0,2) is '#'
    assert g.blocked((1, 0), RIGHT)  # (1,1) is '#'


def test_not_blocked_by_open_neighbor():
    g = make()
    assert not g.blocked((0, 0), DOWN)  # (1,0) is '.'
    assert not g.blocked((1, 2), DOWN)  # (2,2) is '.'


def test_blocked_checks_neighbor_exit_facing_back():
    # neighbor must have an exit pointing back at pos
    # row 0: pos (0,1) in the middle; neighbors: left '|', right '-'
    g = Grid(["|.-"])
    assert g.blocked((0, 1), LEFT)  # '|' exits up/down only


def test_blocked_pipe_connections():
    # vertical: pos (1,0), above 'F'? build 3x1 column
    g = Grid(["|", ".", "|"])
    assert not g.blocked((1, 0), UP)  # '|' has exit down (toward pos)
    assert not g.blocked((1, 0), DOWN)  # '|' has exit up (toward pos)

    g = Grid(["-", ".", "-"])
    assert g.blocked((1, 0), UP)  # '-' has no vertical exits
    assert g.blocked((1, 0), DOWN)

    g = Grid(["-.-"])
    assert not g.blocked((0, 1), LEFT)
    assert not g.blocked((0, 1), RIGHT)

    g = Grid(["|.|"])
    assert g.blocked((0, 1), LEFT)
    assert g.blocked((0, 1), RIGHT)


def test_blocked_corner_pieces():
    # exits per EXIT_DATA: F=(1,2), J=(0,3)
    g = Grid(["F.J"])
    # F is left of pos: needs exit RIGHT(1)->rev of LEFT(3)=1. F has (1,2) -> yes
    assert not g.blocked((0, 1), LEFT)
    # J is right of pos: needs exit LEFT(3). J has (0,3) -> yes
    assert not g.blocked((0, 1), RIGHT)

    g = Grid(["J.F"])
    # J as left neighbor needs exit RIGHT(1): J=(0,3) -> no
    assert g.blocked((0, 1), LEFT)
    # F as right neighbor needs exit LEFT(3): F=(1,2) -> no
    assert g.blocked((0, 1), RIGHT)


# find_inferrable: an open '.' square with exactly two unblocked exits can
# only be one trace, so it is queued in g.candidates.
def inferrable(lines):
    g = Grid(lines)
    g.find_inferrable()
    return set(g.candidates)


def test_inferrable_corner_of_walls():
    # (1,0) can only go up and right; (0,0) and (1,1) have a single exit
    assert inferrable([".#", ".."]) == {(1, 0)}


def test_inferrable_straight_corridor():
    assert inferrable(["#.#", "#.#", "#.#"]) == {(1, 1)}


def test_inferrable_grid_corners_count_edges_as_blocked():
    assert inferrable(LINES) == {(0, 0), (2, 2)}


def test_inferrable_open_cell_with_three_or_four_exits_not_inferrable():
    assert inferrable(["#.#", "...", "#.#"]) == set()


def test_inferrable_skips_squares_already_traced():
    # '|' at (1,0) has two unblocked sides but is not '.'
    assert inferrable(["..", "|."]) == {(0, 0), (0, 1)}


def test_inferrable_no_duplicates_on_repeat_call():
    g = Grid([".#", ".."])
    g.find_inferrable()
    g.find_inferrable()
    assert list(g.candidates) == [(1, 0)]


# fill_inferrable: pop the oldest candidate and write the trace whose exits
# match the square's two unblocked directions.
def prepared(lines):
    g = Grid(lines)
    g.find_inferrable()
    return g


def test_fill_sets_corner_trace():
    g = prepared([".#", ".."])  # (1,0) exits up + right
    g.fill_inferrable()
    assert g[(1, 0)] == "L"


def test_fill_sets_straight_trace():
    g = prepared(["#.#", "#.#", "#.#"])  # (1,1) exits up + down
    g.fill_inferrable()
    assert g[(1, 1)] == "|"


def test_fill_horizontal_trace():
    g = prepared(["###", "...", "###"])  # (1,1) exits left + right
    g.fill_inferrable()
    assert g[(1, 1)] == "-"


def test_fill_consumes_oldest_candidate_first():
    g = prepared(LINES)  # candidates (0,0) then (2,2)
    assert list(g.candidates) == [(0, 0), (2, 2)]
    g.fill_inferrable()
    assert g[(0, 0)] == "F"  # right + down
    assert g[(2, 2)] == "."  # untouched
    assert list(g.candidates) == [(2, 2)]


def test_fill_only_changes_the_one_square():
    g = prepared([".#", ".."])
    g.fill_inferrable()
    assert ["".join(r) for r in g.grid] == [".#", "L."]


def test_fill_does_not_enqueue_duplicates():
    g = prepared(["..", ".."])  # all four corners already queued
    g.fill_inferrable()
    assert len(g.candidates) == len(set(g.candidates)) == 3


def test_find1():
    g = make1()
    g.fill()

    assert ["".join(l) for l in g.grid] == [l.strip() for l in TEST_GRID1_FILLED]

def test_find2():
    g = Grid(TEST_GRID2)
    g.fill()

    assert ["".join(l) for l in g.grid] == [l.strip() for l in TEST_GRID2_FILLED]


def test_cost1():
    g = make1()
    g.fill()
    assert g.cost() == 290521


def test_find2():
    g = Grid(TEST_GRID2)
    g.fill()

    assert g.cost() == 1853455