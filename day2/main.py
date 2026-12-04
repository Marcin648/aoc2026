
#program = "roygbvroygbvroygbv"
program = open("input.txt", "r").readline().strip()
waypoints = "roygbv"


# Star 1
def program_exe(program: str, waypoints):
    position = 0
    for search in program:
        while(True):
            position+=1
            current = waypoints[position % len(waypoints)]
            if current == search:
                break

    return position

print(program_exe(program, waypoints))

# Star 2
def rearrange(program: str, waypoints):
    waypoints = waypoints[1:] + waypoints[0]
    return "".join(sorted(program, key=lambda c: waypoints.find(c), reverse=True))

program_rearranged = rearrange(program, waypoints)
print(program_exe(program_rearranged, waypoints))


pass