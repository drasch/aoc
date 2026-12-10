from collections import deque, defaultdict
DIRS = ((-1,0),(0,1), (1, 0), (0, -1))


COSTS = {"|": 2 , "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


EXIT_DATA = ((".", (0,1,2,3)),
         ("#", tuple()),
         ("|", (0,2)),
         ("-", (1,3)),
         ("J", (0,3)),
         ("L", (0,1)),
         ("7", (2,3)),
         ("F", (1,2))
)

#CONNECT_BY_TRACE = dict(EXIT_DATA) | {".": ()}   # only '.' differs

EXIT_BY_TRACE = dict(EXIT_DATA)

def pos_add(pos1, pos2):
    return (pos1[0]+pos2[0], pos1[1]+pos2[1])

class Grid:
    grid: list[str]
    rows: int
    cols: int

    candidates: deque[tuple[int,int]]

    def __init__(self, lines):
        self.grid = [list(line.strip()) for line in lines]

        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

        self.candidates = deque()

    def __getitem__(self, pos):
        return self.grid[pos[0]][pos[1]]

    def __setitem__(self, pos, value):
        self.grid[pos[0]][pos[1]] = value

    def degree(self, pos):
        self.grid[pos]

    def surrounding_connections(self, pos):
        [dir for dir in range(len(DIRS)) if not self.blocked(pos, dir) and self.connection(pos, dir)]


    def surrounding_open(self, pos):
        return [dir for dir in self.surrounding_pos(pos) if self[dir] == "."]

    def surrounding_pos(self, pos):
        return [pos_add(dir, pos) for dir in DIRS if pos_add(dir, pos) in self]

    def surrounding_dirs(self, pos):
        return [dir for dir,delt in enumerate(DIRS) if pos_add(delt, pos) in self   ]

    def neighbor_connections(self, pos, dir):
        trace = self.neighbor_trace(pos, dir)

        if trace is None or trace == ".":
            return []
        
        exits = EXIT_BY_TRACE[trace]
        return exits

    def neighbor_exits(self, pos, dir):
        trace = self.neighbor_trace(pos, dir)
        if trace is None:
            return []
        
        exits = EXIT_BY_TRACE[trace]
        return exits

    def neighbor_trace(self, pos, dir):
        if dir not in self.surrounding_dirs(pos):
            return None

        to_pos = pos_add(DIRS[dir], pos)

        trace = self[to_pos]
        return trace


    def blocked(self, pos, dir):
        exits = self.neighbor_exits(pos, dir)
        
        rev_dir = dir ^ 2

        return rev_dir not in exits

    def connection(self, pos, dir):
        trace = self.neighbor_trace(pos, dir)
        return trace not in (None, ".") and (dir ^ 2) in EXIT_BY_TRACE[trace]



    def __contains__(self, pos):
        return pos[0] in range(self.rows) and pos[1] in range(self.cols)

    def check_neighbors(self):
        pass

    def is_inferrable(self, pos):
        dirs_not_blocked = [dir for dir in range(len(DIRS)) if not self.blocked(pos, dir)]
        dirs_connectable = [dir for dir in range(len(DIRS)) if self.connection(pos, dir)]
        return self[pos] == "." and (len(dirs_not_blocked) == 2 or len(dirs_connectable)==2)

    def find_inferrable(self):
        """ find any square that has only two exits and threfore can infer which trace could go there """
        for r in range(self.rows):
            for c in range(self.cols):
                pos = (r,c)
                if self[pos] != "." or pos in self.candidates:
                    continue

                if self.is_inferrable(pos):
                    self.candidates.append(pos)



    def fill_inferrable(self):

        if len(self.candidates):
            pos = self.candidates.popleft()
                    
            dirs = [dir for dir in range(len(DIRS)) if self.connection(pos, dir)]
            if len(dirs) != 2:
                # no forced pair: fall back to the two unblocked sides
                dirs = [dir for dir in range(len(DIRS)) if not self.blocked(pos, dir)]

            for s, exits in EXIT_DATA:
                if exits == tuple(dirs):
                    self[pos] = s

                    for other_pos in self.surrounding_open(pos):
                        if self.is_inferrable(other_pos) and other_pos not in self.candidates:
                            self.candidates.append(other_pos)

    def fill(self):
        self.find_inferrable()
        while len(self.candidates)>0:
            self.fill_inferrable()

    def cost(self):
        costs = defaultdict(int, COSTS)

        return sum([costs[self[(r,c)]] * (1+ r + 1000*c) for r in range(self.rows) for c in range(self.cols)])




if __name__=="__main__":
    f = open("input", "r")
    g = Grid(f.readlines())
