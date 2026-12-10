from collections import deque

lines = open("input.txt").read().splitlines()

# lines = [
#     "###################",
#     "#@#...#@....#@....#",
#     "#.#.#.#.###.#.#####",
#     "#...#.#.#.#.#.#...#",
#     "#.#####.#.#.#.#.#.#",
#     "#....S#...#S#...#S#",
#     "###################",
#     "",
#     "#########################",
#     "#@..#.#@....#@..#.#@....#",
#     "#.###.#.#####.#.#.#####.#",
#     "#.....#.#...#.#.#.#.#...#",
#     "#####.#.#.###.###.#.#.###",
#     "#....S#....S#....S#....S#",
#     "#########################",
#     "",
#     "#########################",
#     "#@..#...#@....#.#@......#",
#     "#.#.#.#.#.#####.#.#.#####",
#     "#.#...#.#.#.....#.#.....#",
#     "#.#######.#.###.#.#####.#",
#     "#...#...#.#...#.#.#...#.#",
#     "#.#.#.###.###.#.#.###.#.#",
#     "#.#....S#.....#S#...#..S#",
#     "#########################",
# ]

def decode_regions(lines):
    regions = []
    region = []
    for line in lines: 
        if line == "":
            regions.append(region)
            region = []
        else:
            region.append(line)
    regions.append(region)
    return regions


regions = decode_regions(lines)

up = (0, -1)
down = (0, 1)
left = (-1, 0)
right = (1, 0)

directions = [up, down, left, right]

class Region:
    def __init__(self):
        self.walkable = set([".", "S"])
        self.grid = []
        self.size = (0, 0)
        self.shelters: list[tuple[int, int]] = []
        self.robots: list[tuple[int, int]] = []

    def get(self, x, y):
        if x < 0 or y < 0 or y >= self.size[1] or x >= self.size[0]:
            return "#"
        return self.grid[y][x]

    def find_all(self, tile):
        return [
            (x, y)
            for y, row in enumerate(self.grid)
            for x, cell in enumerate(row)
            if cell == tile
        ]

    def load(self, lines: list[str]):
        self.grid = lines.copy()
        self.size = (len(lines[0]), len(lines))
        self.robots = self.find_all("@")
        self.shelters = self.find_all("S")

    def print(self):
        for line in self.grid:
            print(line)

    def distance(self, a: tuple[int, int], b: tuple[int, int]):
        return abs(a[0] - b[0]) + abs(a[1] - b[1]) # Manhattan good enough

    def closest(self, a: tuple[int, int], cords: list[tuple[int, int]]):
        return min(cords, key=lambda b: self.distance(a, b))

    def is_walkable(self, x, y):
        return self.get(x, y) in self.walkable

    def neighbors(self, x, y):
        return [(x + dx, y + dy) for dx, dy in directions if self.is_walkable(x + dx, y + dy)]

    def path(self, a: tuple[int, int], b: tuple[int, int]):
        queue = deque([(a, [a])])
        visited = set()
        while queue:
            (x, y), path = queue.popleft()
            if (x, y) == b:
                return path
            if (x, y) in visited:
                continue
            visited.add((x, y))
            for nx, ny in self.neighbors(x, y):
                if (nx, ny) not in visited:
                    queue.append(((nx, ny), path + [(nx, ny)]))
        return None

_commands = {
    (0, -1): "U",
    (0, 1): "D",
    (-1, 0): "L",
    (1, 0): "R"
}
def path_to_command(path: list[tuple[int, int]]):
    commands = ""
    for (x1, y1), (x2, y2) in zip(path, path[1:]):
        dx, dy = x2 - x1, y2 - y1
        commands += _commands[(dx, dy)]
    return commands

total_cost = 1
for lines in regions:
    region = Region()
    region.load(lines)
    region.print()

    cost = 0
    for robot in region.robots:
        for shelter in region.shelters:
            path = region.path(robot, shelter)
            if path:
                commands = path_to_command(path)
                print(commands)
                print(f"Cost: {len(commands)}")
                cost += len(commands)

    print(f"Region cost: {cost}")
    total_cost *= cost
    pass

print(f"Total cost: {total_cost}")
pass