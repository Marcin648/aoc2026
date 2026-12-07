from collections import defaultdict

lines = open("input.txt").read().splitlines()
nodes = {int(line.split("-")[0]): [int(value) for value in line.split("-")[1].split(",")] for line in lines}

def nodes_rebuild(nodes):
    output = defaultdict(lambda: set())
    for node in nodes:
        for connection in nodes[node]:
            output[node].add(connection)
            output[connection].add(node)
    return output

nodes = nodes_rebuild(nodes)

class InfGrid:
    def __init__(self):
        self.grid = {}
        self.min_x = 0
        self.max_x = 0
        self.min_y = 0
        self.max_y = 0

    def add(self, x, y, value):
        if not self.grid:
            self.min_x = x
            self.max_x = x
            self.min_y = y
            self.max_y = y
        else:
            self.min_x = min(self.min_x, x)
            self.max_x = max(self.max_x, x)
            self.min_y = min(self.min_y, y)
            self.max_y = max(self.max_y, y)
        self.grid[(x, y)] = value

    def get(self, x, y):
        return self.grid.get((x, y), None)

    def get_pos(self, value):
        for pos, val in self.grid.items():
            if val == value:
                return pos
        return None

    def __contains__(self, value) -> bool:
        return value in self.grid.values()

    def print(self):
        for y in range(self.min_y, self.max_y + 1):
            for x in range(self.min_x, self.max_x + 1):
                value = self.get(x, y)
                print(f"{value:5} " if value else "None  ", end="")
            print("")


# Star 1
light_matrix = InfGrid()

def is_corner(node):
    return len(nodes[node]) == 2

def is_edge(node):
    return len(nodes[node]) < 4

def new_connections(node):
    return [connection for connection in nodes[node] if connection not in light_matrix]

def find_corner():
    for node in nodes:
        if is_corner(node):
            return node
    return None


# First row
node = find_corner()
light_matrix.add(0, 0, node)
x = 0
while True:
    node = min(new_connections(node), key=lambda c: len(new_connections(c)))
    x += 1
    light_matrix.add(x, 0, node)
    if is_corner(node):
        break

# Row by row
y = 1
while new_connections(light_matrix.get(0, y - 1)):
    for x in range(light_matrix.max_x + 1):
        above = light_matrix.get(x, y - 1)
        node = min(new_connections(above), key=lambda c: len(new_connections(c)))
        light_matrix.add(x, y, node)
    y += 1

center = light_matrix.get((light_matrix.min_x + light_matrix.max_x) // 2, (light_matrix.min_y + light_matrix.max_y) // 2)
print(f"Center: {center}")

pass