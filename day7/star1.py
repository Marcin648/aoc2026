import re

lines = open("input.txt", "r").read().splitlines()
# lines = [
#     "A is at 10606,13707",
#     "B is +17,-161 from A",
#     "C is -91,+60 from D",
#     "E is at 10379,13888",
#     "G is +0,-0 from H",
#     "SHOVEL is between F and C",
#     "F is at 9960,13817",
#     "D is between E and B",
# ]

world = {}

def cmd_at(name, x, y):
    world[name] = (int(x), int(y))
    return True

def cmd_offset(a, dx, dy, b):
    if b in world:
        world[a] = (world[b][0] + int(dx), world[b][1] + int(dy))
        return True

    if a in world:
        world[b] = (world[a][0] - int(dx), world[a][1] - int(dy))
        return True
    
    return False

def cmd_between(a, b, c):
    if b in world and c in world:
        world[a] = ((world[b][0] + world[c][0]) // 2, (world[b][1] + world[c][1]) // 2)
        return True

    if a in world and b in world:
        world[c] = (2 * world[a][0] - world[b][0], 2 * world[a][1] - world[b][1])
        return True

    if a in world and c in world:
        world[b] = (2 * world[a][0] - world[c][0], 2 * world[a][1] - world[c][1])
        return True
    
    return False

def world_exec(cmd):
    patterns = {
            r"(.+) is at (\+?\-?\d+),(\+?\-?\d+)": cmd_at,
            r"(.+) is (\+?\-?\d+),(\+?\-?\d+) from (.+)": cmd_offset,
            r"(.+) is between (.+) and (.+)": cmd_between,
    }

    for pattern in patterns:
        fnc = patterns[pattern]
        match = re.match(pattern, cmd)
        if match:
            return fnc(*match.groups())
    return None

def world_solve():
    change = -1
    while change != len(world):
        change = len(world)
        for line in lines:
            world_exec(line)

# Star 1
world_solve()
print(world["SHOVEL"])
