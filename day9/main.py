lines = open("input.txt").read().splitlines()
# lines = [
#     "...#..",
#     "......",
#     "F...F.",
#     "L..7..",
#     "......",
#     "...#..",
# ]

# lines = [
#     "..........",
#     ".|.F..|...",
#     "..|....-..",
#     "...L.F-..J",
#     "L...#...-.",
#     ".....-...|",
#     "..7#L..|..",
#     "|.........",
#     "..||..-.-.",
#     "..........",
# ]

up = (0, -1)
down = (0, 1)
left = (-1, 0)
right = (1, 0)
directions = [up, down, left, right]

connections = {
    "|": {up, down},
    "-": {left, right},
    "F": {down, right},
    "7": {down, left},
    "L": {up, right},
    "J": {up, left},
    "#": set(),
}

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13, 
    ".": 0,
    "#": 0
}

class Board:
    def __init__(self):
        self.size: tuple[int, int] = (0, 0)
        self.board: dict[tuple[int, int], set[str]] = {}

    def load(self, lines: list[str]):
        self.size = (len(lines[0]), len(lines))
        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                if c == ".":
                    self.set(x, y, set("|-F7LJ"))
                else:
                    self.set(x, y, set(c))

    def get(self, x, y):
        return self.board.get((x, y), set("#"))

    def get_char(self, x, y):
        value = self.get(x, y)
        return next(iter(value)) if len(value) == 1 else "."

    def set(self, x, y, value: set[str]):
        self.board[(x, y)] = value

    def neighbors(self, x, y):
        return [((dx, dy), self.get(x + dx, y + dy)) for dx, dy in directions]

    def get_text(self):
        output = []
        for y in range(self.size[1]):
            line = ""
            for x in range(self.size[0]):
                line += self.get_char(x, y)
            output.append(line)
        return output

    def print(self):
        for line in self.get_text():
            print(line)

    def cost(self):
        cost = 0
        for x in range(self.size[0]):
            for y in range(self.size[1]):
                cost += costs[self.get_char(x, y)] * (1 + y + 1000 * x)
        return cost

    def is_valid(self, x, y, candidate: str):
        for (dx, dy), neighbors_candidates in self.neighbors(x, y):
            if not any(((-dx, -dy) in connections[neighbors_candidate]) == ((dx, dy) in connections[candidate]) for neighbors_candidate in neighbors_candidates):
                return False
        return True

    def reduce(self, x, y):
        candidates = self.get(x, y)
        if len(candidates) == 1:
            return False

        new_candidates = {candidate for candidate in candidates if self.is_valid(x, y, candidate)}
        if new_candidates != candidates:
            self.set(x, y, new_candidates)
            return True
        return False

    def solve(self):
        changed = True
        while changed:
            changed = any([self.reduce(x, y) for x, y in self.board])
            # self.print()
            # print()
            pass




board = Board()
board.load(lines)

# Star 1
board.solve()
board.print()
print(board.cost())

pass