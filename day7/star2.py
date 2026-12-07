import re

lines = set(open("input.txt", "r").read().splitlines())
world = {}
seen = {}
offsets = {}
betweens = set()

def cmd_at(name, x, y):
    world[name] = (int(x), int(y))
    return True

def cmd_offset(a, dx, dy, b):
    dx = int(dx)
    dy = int(dy)
    if b in world:
        world[a] = (world[b][0] + dx, world[b][1] + dy)
        return True

    if a in world:
        world[b] = (world[a][0] - dx, world[a][1] - dy)
        return True

    offsets[(b, a)] = (dx, dy)
    offsets[(a, b)] = (-dx, -dy)

    other = seen.setdefault(("from", b, dx, dy), a)
    if other != a:
        lines.add(f"{a} is +0,+0 from {other}")

    other = seen.setdefault(("to", a, dx, dy), b)
    if other != b:
        lines.add(f"{b} is +0,+0 from {other}")
    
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

    other = seen.setdefault(("bc", frozenset((b, c))), a)
    if other != a:
        lines.add(f"{a} is +0,+0 from {other}")

    other = seen.setdefault(("ab", a, b), c)
    if other != c:
        lines.add(f"{c} is +0,+0 from {other}")

    other = seen.setdefault(("ab", a, c), b)
    if other != b:
        lines.add(f"{b} is +0,+0 from {other}")

    for a2, b2, c2 in betweens:
        if a != a2:
            shift = offsets.get((b2, b))
            if shift and shift == offsets.get((c2, c)):
                lines.add(f"{a} is {shift[0]},{shift[1]} from {a2}")

            shift = offsets.get((c2, b))
            if shift and shift == offsets.get((b2, c)):
                lines.add(f"{a} is {shift[0]},{shift[1]} from {a2}")

    betweens.add((a, b, c))
        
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
        for line in list(lines):
            world_exec(line)

# Star 1
world_solve()
print(world["X"] if "X" in world else None)
