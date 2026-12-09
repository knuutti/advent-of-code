from enum import Enum

class DIRECTION(Enum):
    UP = 1
    DOWN = 2
    LEFT = 3
    RIGHT = 4

with open("input.txt", "r") as file:
    data = file.read().splitlines()

R,C = len(data), len(data[0])

objects = {}
unknowns = {}
for i in range(R):
    for j in range(C):
        if data[i][j] != ".":
            objects[(i,j)] = data[i][j]
        else:
            unknowns[(i,j)] = True

def get_object(up, down, left, right, objects, R, C):
    open_dirs = []
    closed_dirs = []
    if up in objects:
        if objects[up] in ["F", "7", "|"]:
            open_dirs.append(DIRECTION.UP)
        else:
            closed_dirs.append(DIRECTION.UP)
    elif up[0] == -1:
        closed_dirs.append(DIRECTION.UP)

    if down in objects:
        if objects[down] in ["L", "J", "|"]:
            open_dirs.append(DIRECTION.DOWN)
        else:
            closed_dirs.append(DIRECTION.DOWN)
    elif down[0] == R:
        closed_dirs.append(DIRECTION.DOWN)

    if left in objects:
        if objects[left] in ["-", "L", "F"]:
            open_dirs.append(DIRECTION.LEFT)
        else:
            closed_dirs.append(DIRECTION.LEFT)
    elif left[1] == -1:
        closed_dirs.append(DIRECTION.LEFT)

    if right in objects:
        if objects[right] in ["-", "7", "J"]:
            open_dirs.append(DIRECTION.RIGHT)
        else:
            closed_dirs.append(DIRECTION.RIGHT)
    elif right[1] == C:
        closed_dirs.append(DIRECTION.RIGHT)

    if len(open_dirs) == 2:
        if DIRECTION.RIGHT in open_dirs:
            if DIRECTION.LEFT in open_dirs:
                return "-"
            if DIRECTION.UP in open_dirs:
                return "L"
            if DIRECTION.DOWN in open_dirs:
                return "F"
        
        elif DIRECTION.LEFT in open_dirs:
            if DIRECTION.UP in open_dirs:
                return "J"
            if DIRECTION.DOWN in open_dirs:
                return "7"

        elif DIRECTION.UP in open_dirs:
            if DIRECTION.DOWN in open_dirs:
                return "|"

    if len(closed_dirs) == 2:
        if DIRECTION.RIGHT in closed_dirs:
            if DIRECTION.LEFT in closed_dirs:
                return "|"
            if DIRECTION.UP in closed_dirs:
                return "7"
            if DIRECTION.DOWN in closed_dirs:
                return "J"
        
        elif DIRECTION.LEFT in closed_dirs:
            if DIRECTION.UP in closed_dirs:
                return "F"
            if DIRECTION.DOWN in closed_dirs:
                return "L"

        elif DIRECTION.UP in closed_dirs:
            if DIRECTION.DOWN in closed_dirs:
                return "-"
    return None

coordinate = (0,1)
up = (coordinate[0]-1, coordinate[1])
down = (coordinate[0]+1, coordinate[1])
left = (coordinate[0], coordinate[1]-1)
right = (coordinate[0], coordinate[1]+1)
ret = get_object(up, down, left, right, objects, R, C)

for _ in range(1000):
    prev = len(objects)
    for coordinate in list(unknowns):
        up = (coordinate[0]-1, coordinate[1])
        down = (coordinate[0]+1, coordinate[1])
        left = (coordinate[0], coordinate[1]-1)
        right = (coordinate[0], coordinate[1]+1)
        ret = get_object(up, down, left, right, objects, R, C)
        if ret:
            objects[coordinate] = ret
            del unknowns[coordinate]
    if len(objects) == prev:
        break

base_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

print_time = 0
for i in range(R):
    for j in range(C):
        if (i,j) in objects:
            trace = objects[(i,j)]
            if trace == "#": continue
            multiplier = (1 + i + 1000 *j)
            print_time += multiplier * base_times[objects[(i,j)]]

print("Silver:", print_time)