from enum import Enum

class TYPE(Enum):
    EXACT = 0 # coordinates are given
    BETWEEN = 1 # node is between the linked nodes
    TWICE = 2 # node = node 1 + 2(node2 - node 1)
    DELTA = 3 # difference from another node is given

class COORDINATE():
    def __init__(self, x, y):
        self.x = x
        self.y = y

class INSTRUCTION():
    def __init__(self, type: TYPE, root_node: str, linked_nodes: list[str] = None, parameters: COORDINATE = None):
        self.type = type
        self.root_node = root_node
        self.linked_nodes = linked_nodes
        self.parameters = parameters

# Gets all the INSTRUCTION entities from one line
def parse_instructions(line) -> list[INSTRUCTION]:
    temp = line.split()
    if "at" in line:
        coords = temp[3].split(",")
        return [INSTRUCTION(
            type=TYPE.EXACT, 
            root_node=temp[0], 
            parameters=COORDINATE(x=int(coords[0]), y=int(coords[1])))
        ]
    elif "from" in line:
        diffs = temp[2].split(",")
        return [INSTRUCTION(
            type=TYPE.DELTA, 
            root_node=temp[0], 
            linked_nodes=[temp[4]],
            parameters=COORDINATE(x=int(diffs[0]), y=int(diffs[1]))
        ), 
        INSTRUCTION(
            type=TYPE.DELTA, 
            root_node=temp[4], 
            linked_nodes=[temp[0]],
            parameters=COORDINATE(x=-1*int(diffs[0]), y=-1*int(diffs[1])))
        ]
    elif "between" in line:
        return [
            INSTRUCTION(type=TYPE.BETWEEN, root_node=temp[0], linked_nodes=[temp[3], temp[5]]),
            INSTRUCTION(type=TYPE.TWICE, root_node=temp[3], linked_nodes=[temp[5], temp[0]]),
            INSTRUCTION(type=TYPE.TWICE, root_node=temp[5], linked_nodes=[temp[3], temp[0]])
        ]

def get_middle(node_1, node_2):
    x_diff = (node_2.x - node_1.x) // 2
    y_diff = (node_2.y - node_1.y) // 2
    middle_point = COORDINATE(x = node_1.x + x_diff, y = node_1.y + y_diff)
    return middle_point

def get_twice_distance(node_1, node_2):
    x_diff = (node_2.x - node_1.x) * 2
    y_diff = (node_2.y - node_1.y) * 2
    twice_point = COORDINATE(x = node_1.x + x_diff, y = node_1.y + y_diff)
    return twice_point

def get_delta(node, delta):
    delta_node = COORDINATE(x=node.x+delta.x, y=node.y+delta.y)
    return delta_node

def try_to_solve(instruction, coordinates):
    if instruction.type == TYPE.EXACT:
        return instruction.parameters
    elif instruction.type == TYPE.DELTA:
        reference_node = instruction.linked_nodes[0]
        if reference_node in coordinates:
            delta = instruction.parameters
            return get_delta(coordinates[reference_node], delta)
    elif instruction.type == TYPE.BETWEEN:
        node_1, node_2 = instruction.linked_nodes
        if node_1 in coordinates and node_2 in coordinates:
            return get_middle(coordinates[node_1], coordinates[node_2])
    elif instruction.type == TYPE.TWICE:
        node_1, node_2 = instruction.linked_nodes
        if node_1 in coordinates and node_2 in coordinates:
            return get_twice_distance(coordinates[node_1], coordinates[node_2])
    return None

if __name__ == "__main__":
    with open("2026/input.txt", "r") as file:
        data = file.read().splitlines()

    instructions: list[INSTRUCTION] = []
    for line in data:
        for inst in parse_instructions(line):
            instructions.append(inst)

    node_instructions: dict[str, list[INSTRUCTION]] = {}
    for inst in instructions:
        if inst.root_node not in node_instructions:
            node_instructions[inst.root_node] = [inst]
        else:
            node_instructions[inst.root_node].append(inst)

    coordinates: dict[str, COORDINATE] = {}
    for i in range(50):
        for node in list(node_instructions):
            for instruction in node_instructions[node]:
                new_coordinates = try_to_solve(instruction, coordinates)
                if new_coordinates:
                    coordinates[node] = new_coordinates
                    del node_instructions[node]
                    break

    silver = coordinates["SHOVEL"]
    print(f"Silver: {silver.x},{silver.y}")



