from enum import Enum
from sys import setrecursionlimit



class DIR(Enum):
    UP = 1
    DOWN = 2
    LEFT = 3
    RIGHT = 4

class MAP:
    def __init__(self, rows, columns, traces, unknown_traces, trace_count):
        self.rows = rows
        self.columns = columns
        self.traces = traces
        self.unknown_traces = unknown_traces
        self.trace_count = trace_count
        
        self.trace_types = {
            "-": [DIR.LEFT, DIR.RIGHT],
            "|": [DIR.UP, DIR.DOWN], 
            "F": [DIR.DOWN, DIR.RIGHT],
            "L": [DIR.UP, DIR.RIGHT],
            "7": [DIR.LEFT, DIR.DOWN],
            "J": [DIR.UP, DIR.LEFT]
        } # includes list of open DIRs




def load_data(fname = "input.txt"):
    with open(fname, "r") as file:
        data = file.read().splitlines()

    R,C = len(data), len(data[0])

    objects = {}
    unknowns = {}
    trace_count = 0
    for i in range(R):
        for j in range(C):
            if data[i][j] != "#": 
                trace_count += 1

            if data[i][j] != ".":
                objects[(i,j)] = data[i][j]
            else:
                unknowns[(i,j)] = True

    return MAP(R, C, objects, unknowns, trace_count)

def get_object(neighbors, map):
    up, down, right, left = neighbors["up"], neighbors["down"], neighbors["right"], neighbors["left"]
    open_dirs = []
    closed_dirs = []
    if up in map.traces:
        if map.traces[up] in ["F", "7", "|"]:
            open_dirs.append(DIR.UP)
        else:
            closed_dirs.append(DIR.UP)
    elif up[0] == -1:
        closed_dirs.append(DIR.UP)

    if down in map.traces:
        if map.traces[down] in ["L", "J", "|"]:
            open_dirs.append(DIR.DOWN)
        else:
            closed_dirs.append(DIR.DOWN)
    elif down[0] == map.rows:
        closed_dirs.append(DIR.DOWN)

    if left in map.traces:
        if map.traces[left] in ["-", "L", "F"]:
            open_dirs.append(DIR.LEFT)
        else:
            closed_dirs.append(DIR.LEFT)
    elif left[1] == -1:
        closed_dirs.append(DIR.LEFT)

    if right in map.traces:
        if map.traces[right] in ["-", "7", "J"]:
            open_dirs.append(DIR.RIGHT)
        else:
            closed_dirs.append(DIR.RIGHT)
    elif right[1] == map.columns:
        closed_dirs.append(DIR.RIGHT)

    if len(open_dirs) == 2:
        if DIR.RIGHT in open_dirs:
            if DIR.LEFT in open_dirs:
                return "-"
            if DIR.UP in open_dirs:
                return "L"
            if DIR.DOWN in open_dirs:
                return "F"
        
        elif DIR.LEFT in open_dirs:
            if DIR.UP in open_dirs:
                return "J"
            if DIR.DOWN in open_dirs:
                return "7"

        elif DIR.UP in open_dirs:
            if DIR.DOWN in open_dirs:
                return "|"

    if len(closed_dirs) == 2:
        if DIR.RIGHT in closed_dirs:
            if DIR.LEFT in closed_dirs:
                return "|"
            if DIR.UP in closed_dirs:
                return "7"
            if DIR.DOWN in closed_dirs:
                return "J"
        
        elif DIR.LEFT in closed_dirs:
            if DIR.UP in closed_dirs:
                return "F"
            if DIR.DOWN in closed_dirs:
                return "L"

        elif DIR.UP in closed_dirs:
            if DIR.DOWN in closed_dirs:
                return "-"
    return None

def get_neighbourhood(coordinate):
    return [
        (coordinate[0], coordinate[1]-1),
        (coordinate[0], coordinate[1]+1),
        (coordinate[0]+1, coordinate[1]),
        (coordinate[0]-1, coordinate[1])
    ]

# Modifies the passed map directly, no need to return
def fill_certain_traces(map: MAP, store_diff = False, new_trace = None):
    # Silver level: only fill those unknown traces
    # where we know exactly what trace is missing
    diff = []

    if new_trace:
        diff.append(new_trace)
        while True:
            traces_to_check = {}
            for filled_trace in diff:
                neighbourhood = get_neighbourhood(filled_trace)
                for nbr in neighbourhood:
                    traces_to_check[nbr] = True
            print(traces_to_check)
            prev = len(map.traces)
            for coordinate in traces_to_check:
                if coordinate not in map.unknown_traces: continue
                neighbor_coordinates = {
                    "left":  (coordinate[0], coordinate[1] - 1),
                    "right": (coordinate[0], coordinate[1] + 1),
                    "up":    (coordinate[0] - 1, coordinate[1]),
                    "down":  (coordinate[0] + 1, coordinate[1])
                }
                ret = get_object(neighbor_coordinates, map)
                if ret:
                    map.traces[coordinate] = ret
                    diff.append(coordinate)
                    del map.unknown_traces[coordinate]
            if len(map.traces) == prev:
                break

    else:
        while True:
            prev = len(map.traces)
            for coordinate in list(map.unknown_traces):
                neighbors = {
                    "left":  (coordinate[0], coordinate[1] - 1),
                    "right": (coordinate[0], coordinate[1] + 1),
                    "up":    (coordinate[0] - 1, coordinate[1]),
                    "down":  (coordinate[0] + 1, coordinate[1])
                }
                ret = get_object(neighbors, map)
                if ret:
                    map.traces[coordinate] = ret
                    diff.append(coordinate)
                    del map.unknown_traces[coordinate]
            if len(map.traces) == prev:
                break

    if store_diff: return diff

    return
    

def calculate_time(map):
    base_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }

    print_time = 0
    for i in range(map.rows):
        for j in range(map.columns):
            if (i,j) in map.traces:
                trace = map.traces[(i,j)]
                if trace == "#": continue
                multiplier = (1 + i + 1000 *j)
                print_time += multiplier * base_times[map.traces[(i,j)]]

    return print_time

def get_opposite_direction(dir: DIR):
    if dir == DIR.LEFT: return DIR.RIGHT
    if dir == DIR.RIGHT: return DIR.LEFT
    if dir == DIR.UP: return DIR.DOWN
    if dir == DIR.DOWN: return DIR.UP

def travel_loop(map: MAP, start_trace: tuple = (0,0), start_from_dir: DIR = DIR.LEFT):
    curr = start_trace
    curr_from_dir = start_from_dir
    loop_length = 1
    loop_info = {"length": None, "unknown_coordinate": None, "unknown_from_direction": None}
    while True:
        curr_trace = map.traces[curr]
        for dir in map.trace_types[curr_trace]:
            if curr_from_dir == dir: continue

            if dir == DIR.LEFT:
                new = (curr[0], curr[1] - 1)
            elif dir == DIR.RIGHT:
                new = (curr[0], curr[1] + 1)
            elif dir == DIR.UP:
                new = (curr[0] - 1, curr[1])
            elif dir == DIR.DOWN:
                new = (curr[0] + 1, curr[1])

            if new == start_trace: # back to beginning
                loop_info["length"] = loop_length
                return loop_info
            if new in map.traces:
                curr = new
                curr_from_dir = get_opposite_direction(dir)
                loop_length += 1
                break
            else:
                if new[0] == -1: print(new, dir, curr, map.traces[curr])
                loop_info["length"] = loop_length
                loop_info["unknown_coordinate"] = new
                loop_info["unknown_from_direction"] = get_opposite_direction(dir)
                return loop_info

def get_possible_traces(map, curr, curr_from_direction):
    neighbors = {
        "left":  (curr[0], curr[1] - 1),
        "right": (curr[0], curr[1] + 1),
        "up":    (curr[0] - 1, curr[1]),
        "down":  (curr[0] + 1, curr[1])
    }

    # Check if we can get a certain trace
    trace = get_object(neighbors, map)
    if trace: return [trace]

    # If not, list the possible ones
    possible_traces = []

    if curr_from_direction == DIR.LEFT:
        if neighbors["right"] in map.traces:
            if map.traces[neighbors["right"]] in ["7", "-", "J"]:
                possible_traces.append("-")
        elif neighbors["right"][1] < map.columns: 
            possible_traces.append("-")

        if neighbors["up"] in map.traces:
            if map.traces[neighbors["up"]] in ["7", "|", "F"]:
                possible_traces.append("J")
        elif neighbors["up"][0] > -1: 
            possible_traces.append("J")

        if neighbors["down"] in map.traces:
            if map.traces[neighbors["down"]] in ["L", "|", "J"]:
                possible_traces.append("7")
        elif neighbors["down"][0] < map.rows:  
            possible_traces.append("7")

    if curr_from_direction == DIR.RIGHT:
        if neighbors["left"] in map.traces:
            if map.traces[neighbors["left"]] in ["F", "-", "L"]:
                possible_traces.append("-")
        elif neighbors["left"][1] > -1: 
            possible_traces.append("-")

        if neighbors["up"] in map.traces:
            if map.traces[neighbors["up"]] in ["7", "|", "F"]:
                possible_traces.append("L")
        elif neighbors["up"][0] > -1:
            possible_traces.append("L")

        if neighbors["down"] in map.traces:
            if map.traces[neighbors["down"]] in ["L", "|", "J"]:
                possible_traces.append("F")
        elif neighbors["down"][0] < map.rows:
            possible_traces.append("F")

    if curr_from_direction == DIR.UP:
        if neighbors["left"] in map.traces:
            if map.traces[neighbors["left"]] in ["F", "-", "L"]:
                possible_traces.append("J")
        elif neighbors["left"][1] > -1: 
            possible_traces.append("J")

        if neighbors["right"] in map.traces:
            if map.traces[neighbors["right"]] in ["-", "7", "J"]:
                possible_traces.append("L")
        elif neighbors["right"][1] < map.columns: 
            possible_traces.append("L")

        if neighbors["down"] in map.traces:
            if map.traces[neighbors["down"]] in ["L", "|", "J"]:
                possible_traces.append("|")
        elif neighbors["down"][0] < map.rows:
            possible_traces.append("|")

    if curr_from_direction == DIR.DOWN:
        if neighbors["left"] in map.traces:
            if map.traces[neighbors["left"]] in ["F", "-", "L"]:
                possible_traces.append("7")
        elif neighbors["left"][1] > -1:
            possible_traces.append("7")

        if neighbors["right"] in map.traces:
            if map.traces[neighbors["right"]] in ["-", "7", "J"]:
                possible_traces.append("F")
        elif neighbors["right"][1] < map.columns: 
            possible_traces.append("F")

        if neighbors["up"] in map.traces:
            if map.traces[neighbors["up"]] in ["7", "|", "F"]:
                possible_traces.append("|")
        elif neighbors["up"][0] > -1: 
            possible_traces.append("|")

    return possible_traces


def test_path(map, curr, curr_from_direction):
    possible_traces = get_possible_traces(map, curr, curr_from_direction)

    for trace in possible_traces:
        map.traces[curr] = trace
        del map.unknown_traces[curr]

        # Check if new trace can fill new certain ones
        diff = fill_certain_traces(map, store_diff = True, new_trace = curr)

        bad_flag = False
        for new_trace in diff:
            loop_info = travel_loop(map, new_trace)
            if loop_info["length"] == map.trace_count:
                return True
            if not loop_info["unknown_coordinate"]:
                bad_flag = True
                break

        if bad_flag:
            for filled_trace in diff:
                del map.traces[filled_trace] 
                map.unknown_traces[filled_trace] = True
            continue

        loop_info = travel_loop(map, curr, curr_from_direction)
        if loop_info["length"] == map.trace_count:
            return True
        elif loop_info["unknown_coordinate"]:
            if test_path(map, loop_info["unknown_coordinate"], loop_info["unknown_from_direction"]):
                return True
            del map.traces[curr]
            map.unknown_traces[curr] = True
            continue
        else:
            del map.traces[curr]
            map.unknown_traces[curr] = True
            return False
    return False


if __name__ == "__main__":
    setrecursionlimit(2000)
    map: MAP = load_data()
    fill_certain_traces(map)
    print("Silver:", calculate_time(map))
    
    loop_info = travel_loop(map)
    start = loop_info["unknown_coordinate"]
    start_from_direction = loop_info["unknown_from_direction"]

    print(test_path(map, start, start_from_direction))
    print(travel_loop(map))
    print("Gold:", calculate_time(map))