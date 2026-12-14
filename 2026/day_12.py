import numpy as np

class ROOM:
    def __init__(self, data, room_indices, size):
        self.name = None
        self.map_recursive = np.zeros((size,size), dtype=np.int64)
        self.map_mundane = np.zeros((size,size), dtype=np.int64)
        self.edges = np.zeros((4,4), dtype=np.int64)
        self.size = size

        self.parse_data(data, room_indices)
        self.get_edges()

    def parse_data(self, data, room_indices):
        curr_section = 0
        row_index = 0
        for line in data:
            if len(line) == 0:
                curr_section += 1
                row_index = 0
            elif curr_section == 0:
                self.index = room_indices[line[6]]
            elif curr_section == 1:
                for j, c in enumerate(line):
                    self.map_recursive[row_index,j] = room_indices[c]
                row_index += 1
            elif curr_section == 2:
                for j, c in enumerate(line):
                    self.map_mundane[row_index,j] = 1 if c == "." else 0
                row_index += 1

    def is_valid_node(self, node):
        for i in [0, 1]:
            if node[i] < 0 or node[i] >= self.size:
                return False
        if self.map_mundane[node[0], node[1]] == 0:
            return False
        return True

    def get_neighbors(self, node):
        valid_neighbors = []
        for node in [
            (node[0]-1, node[1]),
            (node[0]+1, node[1]),
            (node[0], node[1]-1),
            (node[0], node[1]+1)
        ]:
            if self.is_valid_node(node):
                valid_neighbors.append(node)
        return valid_neighbors

    def get_distance(self, origin, target):
        if origin == target: return 0
        visited = {}
        queue = [target]
        curr_dist = 1
        while True:
            for node in list(queue):
                visited[node] = True
                for neighbor in self.get_neighbors(node):
                    if neighbor == origin:
                        return curr_dist + 1
                    if neighbor not in visited:
                        queue.append(neighbor)
                queue.pop(0)
            
            curr_dist += 1

            if len(queue) == 0: break
        return 0

    def get_edges(self):
        # Directions: up, down, left, right
        row_mid_ind, col_mid_ind = self.size // 2, self.size // 2
        doors = [
            (0, col_mid_ind),
            (self.size - 1, col_mid_ind),
            (row_mid_ind, 0),
            (row_mid_ind, self.size - 1)
        ]
        for i, origin_door in enumerate(doors):
            for j, target_door in enumerate(doors):
                self.edges[i,j] = self.get_distance(origin_door, target_door)

def get_rooms(data, room_indices) -> tuple[list[ROOM], int]:
    prev = ""
    size = None
    room_start_index = 0
    rooms = {}
    for i in range(len(data)):
        curr = data[i]
        if curr == "" and prev == "":
            if not size:
                size = (i - room_start_index - 4) // 2
            new_room = ROOM(data[room_start_index:i-1], room_indices, size)
            rooms[new_room.index] = new_room
            room_start_index = i + 1
        prev = curr
    new_room = ROOM(data[room_start_index:], room_indices, size)
    rooms[new_room.index] = new_room
    return rooms, size

def is_valid_index(i, j, size):
    if i >= size or j >= size:
        return False
    if i < 0 or j < 0:
        return False
    return True

def dijktra(start, i, j, rooms, curr_room, doors, door_links):
    # start: door index to start with
    # i,j: map node to go through first

    visited = {}
    size = rooms[0].size
    queue = [{"index":(start, i, j), "cost": 0}]
    while len(queue) > 0:
        curr = queue.pop(0)
        index, cost = curr["index"], curr["cost"]

        if not is_valid_index(index[1], index[2], size):
            continue

        # What room we need to go through and what options there are
        room = rooms[curr_room].map_recursive[index[1],index[2]]

        valid_edges = np.where(rooms[room].edges[index[0]] != 0)[0]
        
        for edge in valid_edges:
            new_i, new_j = index[1], index[2]
            if edge in doors[0]: new_i -= 1
            elif edge in doors[1]: new_i += 1
            elif edge in doors[2]: new_j -= 1
            elif edge in doors[3]: new_j += 1
            new_index = (door_links[edge], new_i, new_j)
            new_cost = cost + rooms[room].edges[index[0],edge]
            if new_index in visited:
                if visited[new_index] <= new_cost: continue
            visited[new_index] = new_cost
            queue.append({"index": new_index, "cost": new_cost})

    return visited

def exit_check(v, size):
    if v[1] == -1 and v[0] == 1: # top edge
        return True
    elif v[1] == size and v[0] == 0:
        return True
    elif v[2] == -1 and v[0] == 3:
        return True
    elif v[2] == size and v[0] == 2:
        return True
    return False



if __name__ == "__main__":
    fname = "input_real.txt"
    with open(fname, "r") as file:
        data = file.read().splitlines()

    room_names = []
    for line in data:
        if "Room " in line:
            room_names.append(line[6])

    room_indices = {}
    for i in range(len(room_names)):
        room_indices[room_names[i]] = i

    rooms, size = get_rooms(data, room_indices)

    doors = [[x] for x in range(4)]

    recursions = 8
    for recursion_round in range(recursions+1):
        door_links = {}
        for i in range(4):
            alt = i+1 if i%2 == 0 else i-1
            for j in range(len(doors[i])):
                door_links[doors[i][j]] = doors[alt][j]
        
        new_edges_per_room = {}
        for r in rooms:
            new_edges = {}
            # Left entries
            j = 0
            for door in doors[2]:
                for i in range(size):
                    visited = dijktra(door, i, j, rooms, r, doors, door_links)
                    for v in visited:
                        if exit_check(v, size):
                            new_edges[(door,i,j, v[0], v[1], v[2])] = visited[v]

            # Right entries            
            j = size - 1
            for door in doors[3]:
                for i in range(size):
                    visited = dijktra(door, i, j, rooms, r, doors, door_links)
                    for v in visited:
                        if exit_check(v, size):
                            new_edges[(door,i,j, v[0], v[1], v[2])] = visited[v]

            # Up entries
            i = 0
            for door in doors[0]:
                for j in range(size):
                    visited = dijktra(door, i, j, rooms, r, doors, door_links)
                    for v in visited:
                        if exit_check(v, size):
                            new_edges[(door,i,j, v[0], v[1], v[2])] = visited[v]

            # Bottom entries
            i = size - 1
            for door in doors[1]:
                for j in range(size):
                    visited = dijktra(door, i, j, rooms, r, doors, door_links)
                    for v in visited:
                        if exit_check(v, size):
                            new_edges[(door,i,j, v[0], v[1], v[2])] = visited[v]

            new_edges_per_room[r] = new_edges

        new_doors = [[] for _ in range(4)]
        fixed_edges = {}
        for r in rooms:
            for edge in new_edges_per_room[r]:
                new_entry_edge, new_target_edge = 0, 0
                if edge[0] in doors[0]:
                    new_entry_edge = len(doors[0]) * edge[2]
                    if new_entry_edge not in new_doors[0]:
                        new_doors[0].append(new_entry_edge)
                elif edge[0] in doors[1]:
                    new_entry_edge = len(doors[1]) * edge[2] + len(doors[0]) * size
                    if new_entry_edge not in new_doors[1]:
                        new_doors[1].append(new_entry_edge)
                elif edge[0] in doors[2]:
                    new_entry_edge = len(doors[2]) * edge[1] + len(doors[0]) * size + len(doors[1]) * size
                    if new_entry_edge not in new_doors[2]:
                        new_doors[2].append(new_entry_edge)
                elif edge[0] in doors[3]:
                    new_entry_edge = len(doors[3]) * edge[1] + len(doors[0]) * size + len(doors[1]) * size + len(doors[2]) * size
                    if new_entry_edge not in new_doors[3]:
                        new_doors[3].append(new_entry_edge)

                target_edge = (edge[3], edge[4], edge[5])
                cost = new_edges_per_room[r][edge]
                if door_links[target_edge[0]] in doors[0]:
                    new_target_edge = len(doors[0]) * target_edge[2]
                elif door_links[target_edge[0]] in doors[1]:
                    new_target_edge = len(doors[1]) * target_edge[2] + len(doors[0]) * size
                elif door_links[target_edge[0]] in doors[2]:
                    new_target_edge = len(doors[2]) * target_edge[1] + len(doors[0]) * size + len(doors[1]) * size
                elif door_links[target_edge[0]] in doors[3]:
                    new_target_edge = len(doors[3]) * target_edge[1] + len(doors[0]) * size + len(doors[1]) * size + len(doors[2]) * size

                fixed_edges[(r, new_entry_edge, new_target_edge)] = cost
            if r == 35:
                pass
        
        door_names = []
        doors = [[] for _ in range(4)]
        ctr = 0
        for i, dg in enumerate(new_doors):
            for door in dg:
                door_names.append(door)
                doors[i].append(ctr)
                ctr += 1
        new_door_size = ctr

        simplified_edges = {}
        for e in fixed_edges:
            simplified_edges[(e[0], door_names.index(e[1]), door_names.index(e[2]))] = fixed_edges[e]

        # Reset room edges for next recursion
        for r in rooms:
            rooms[r].edges = np.zeros((new_door_size, new_door_size), dtype=np.int64)

        for e in simplified_edges:
            e_room = e[0]
            e_from = e[1]
            e_to = e[2]
            e_cost = simplified_edges[e]
            rooms[e_room].edges[e_from, e_to] = e_cost

    path_costs = []
    for start_door in doors[2]:
        for end_door in doors[3]:
            path_costs.append(rooms[room_indices["T"]].edges[start_door, end_door])

    START_OFFSET = 1 # we start on the first block of the first maze
    print("Silver:", min(path_costs) - START_OFFSET)

