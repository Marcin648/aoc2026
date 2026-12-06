from collections import defaultdict

lines = open("input.txt").read().splitlines()
# lines = [
#     "7-8",
#     "6-9,8",
#     "1-4,6",
#     "5-7,6,2",
#     "9-2,4",
#     "3-1",
#     "8-3",
# ]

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


# Find corner
start_node = find_corner()

# Spiral!
# THIS IS TERRIBLE; Look at this comment. So fucking proud of himself for coming up with a "genius" idea. SPOILER: IT WASN'T. ABSOLUTE DOGSHIT APPROACH
# ROW BY ROW IS MUCH SIMPLER..
node = start_node
pos_x = 0
pos_y = 0
delta_x = 1
delta_y = 0
while node not in light_matrix:
    light_matrix.add(pos_x, pos_y, node)
    unvisited = new_connections(node)
    wall = light_matrix.get(pos_x + delta_x, pos_y + delta_y)

    if not unvisited:
        break # end

    if (is_edge(node) and is_corner(node)) or wall: # outer or inner corner
        delta_x, delta_y = -delta_y, delta_x

    if len(unvisited) == 1:
        node = unvisited[0] 
    else:
        side_wall = light_matrix.get(pos_x + delta_x + delta_y, pos_y + delta_y - delta_x) # Not sure this shit have a sense but works. Paint sim confirmed.
        for connection in unvisited:
            if is_edge(node) and is_edge(connection):
                node = connection
                break
            if not is_edge(node) and side_wall in nodes[connection]:
                node = connection
                break

    pos_x += delta_x
    pos_y += delta_y

light_matrix.print()

center = light_matrix.get((light_matrix.min_x + light_matrix.max_x) // 2, (light_matrix.min_y + light_matrix.max_y) // 2)
print(f"Center: {center}")


# Star 2

light_target_1 = (47, 30)
light_target_2 = (29, 59)
light_target_3 = (56, 35)

light_1 = light_matrix.get_pos(1)
light_2 = light_matrix.get_pos(2)
light_3 = light_matrix.get_pos(3)


rotations = [
    lambda dx, dy: (dx, dy),
    lambda dx, dy: (-dy, dx),
    lambda dx, dy: (-dx, -dy),
    lambda dx, dy: (dy, -dx),
    lambda dx, dy: (-dx, dy),
    lambda dx, dy: (dy, dx),
    lambda dx, dy: (dx, -dy),
    lambda dx, dy: (-dy, -dx),
]

rotation = None
offset = (0, 0)

target_vec_2 = (light_target_2[0] - light_target_1[0], light_target_2[1] - light_target_1[1])
target_vec_3 = (light_target_3[0] - light_target_1[0], light_target_3[1] - light_target_1[1])

for r in rotations:
    vec_2 = r(light_2[0] - light_1[0], light_2[1] - light_1[1])
    vec_3 = r(light_3[0] - light_1[0], light_3[1] - light_1[1])

    if vec_2 == target_vec_2 and vec_3 == target_vec_3:
        rotation = r
        offset = (light_target_1[0] - r(*light_1)[0], light_target_1[1] - r(*light_1)[1])
        break

light_2026 = light_matrix.get_pos(2026)
light_2026_target = rotation(*light_2026)
light_2026_pos = (light_2026_target[0] + offset[0], light_2026_target[1] + offset[1])
print(f"2026: {light_2026_pos}")

pass