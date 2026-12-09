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

        self.target_loop = sum(1 for cands in self.board.values() if cands != {"#"})

    def clone(self):
        # Faster then copy.deepcopy
        new_board = Board()
        new_board.size = self.size
        new_board.board = {pos: candidate.copy() for pos, candidate in self.board.items()}
        new_board.target_loop = self.target_loop
        return new_board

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

    def progress(self):
        return sum(1 for cands in self.board.values() if len(cands) == 1)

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

        loop_size = self.loop(x, y, candidate)
        if loop_size is not None and loop_size < self.target_loop:
            return False
        return True

    def reduce(self, x, y):
        candidates = self.get(x, y)
        if len(candidates) == 1:
            return False

        new_candidates = {candidate for candidate in candidates if self.is_valid(x, y, candidate)}
        if not new_candidates:
            return None

        if new_candidates != candidates:
            self.set(x, y, new_candidates)
            return True
        return False

    def deduct(self, x, y):
        candidates = self.get(x, y)
        if len(candidates) == 1:
            return False

        new_candidates = set()
        for candidate in candidates: # try each candidate on a cloned board, eliminate not solvable ones
            test_board = self.clone()
            test_board.set(x, y, set({candidate}))
            if test_board.solve():
                 new_candidates.add(candidate)

        if new_candidates != candidates:
            self.set(x, y, new_candidates)
            return True

        return False

    def loop(self, x, y, candidate: str):
        visited = {(x, y)}
        stack = [(x + dx, y + dy) for dx, dy in connections[candidate]]

        while stack:
            pos = stack.pop()
            if pos in visited:
                continue

            if len(self.get(*pos)) > 1:
                return None

            visited.add(pos)
            for dx, dy in connections[self.get_char(*pos)]:
                stack.append((pos[0] + dx, pos[1] + dy))

        return len(visited)

    def solve(self):
        changed = True
        while changed:
            changed = False
            for x, y in self.board:
                result = self.reduce(x, y)
                if result is None:
                    return False
                changed |= result
            pass
        return True

    def solve_deduction(self):
        changed = True
        while changed:
            changed = False
            for x, y in self.board:
                if self.deduct(x, y):
                    changed = True
                    self.solve()
                    self.print()
                    print(f"Progress {self.progress()} / {len(self.board)}\n")
            pass

board = Board()
board.load(lines)

# Star 2
board.solve()
board.solve_deduction()
board.print()
print(board.cost())

pass