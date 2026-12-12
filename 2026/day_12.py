import numpy as np

class ROOM:
    def __init__(self, data):
        self.name = None
        self.map_recursive = []
        self.map_mundane = []
        self.simple_graph = []

        self.dimensions = None

        self.parse_data(data)
        self.build_graph()

    def parse_data(self, data):
        curr_section = 0
        for line in data:
            if len(line) == 0:
                curr_section += 1
            elif curr_section == 0:
                self.name = line[6]
            elif curr_section == 1:
                self.map_recursive.append(line)
            elif curr_section == 2:
                self.map_mundane.append(line)

        self.dimensions = (len(self.map_mundane), len(self.map_mundane[0]))

    def is_valid_node(self, node):
        for i in [0, 1]:
            if node[i] < 0 or node[i] >= self.dimensions[i]:
                return False
        if self.map_mundane[node[0]][node[1]] == "#":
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


    def build_graph(self):
        # Directions: up, down, left, right
        row_mid_ind, col_mid_ind = self.dimensions[0] // 2, self.dimensions[1] // 2
        doors = [
            (0, col_mid_ind),
            (self.dimensions[0] - 1, col_mid_ind),
            (row_mid_ind, 0),
            (row_mid_ind, self.dimensions[1] - 1)
        ]
        graph = []
        for i, origin_door in enumerate(doors):
            graph.append([])
            for target_door in doors:
                graph[i].append(self.get_distance(origin_door, target_door))

        self.graph = graph
            

def get_rooms(data) -> list[ROOM]:
    prev = ""
    room_start_index = 0
    rooms = {}
    for i in range(len(data)):
        curr = data[i]
        if curr == "" and prev == "":
            new_room = ROOM(data[room_start_index:i-1])
            rooms[new_room.name] = new_room
            room_start_index = i + 1
        prev = curr
    new_room = ROOM(data[room_start_index:])
    rooms[new_room.name] = new_room
    return rooms

if __name__ == "__main__":

    test = True
    
    fname = "input.txt" if test else "input_real.txt"
    with open(fname, "r") as file:
        data = file.read().splitlines()

    rooms = get_rooms(data)
    R,C = rooms["T"].dimensions

    # Edges
    R_e = 2 * R + 1
    C_e = C + 1

    matrix = [[0 for _ in range(R_e*C_e)] for _ in range(R_e*C_e)]
    map = rooms["T"].map_recursive

    matrix = np.zeros((R_e*C_e,R_e*C_e))
    
    graph = []
    edge_costs = {}
    for i in range(R):
        for j in range(C):
            top = (C_e * i * 2) + j + 1
            bottom = C_e * (i * 2 + 2)  + j + 1
            left = C_e * (i * 2 + 1) + j
            right = C_e * (i * 2 + 1) + j + 1

            costs = rooms[map[i][j]].graph

            matrix[top,bottom] = costs[0][1]
            matrix[top,left] = costs[0][2]
            matrix[top,right] = costs[0][3]
            matrix[bottom,left] = costs[1][2]
            matrix[bottom,right] = costs[1][3]
            matrix[left,right] = costs[2][3]
    
    matrix = matrix + matrix.T

    # from seaborn import heatmap
    # import matplotlib.pyplot as plt
    # plt.figure()
    # heatmap(matrix)
    # plt.show()

    left_doors = np.array(range(C_e, R_e*C_e,  2*C_e))
    right_doors = np.array(range(2*C_e-1, R_e*C_e, 2*C_e))
    for door in left_doors:
        visited = {door: -1}
        queue = [{"index": door, "cost": -1}]
        while len(queue) > 0:
            curr = queue.pop(0)
            index, cost = curr["index"], curr["cost"]

            edges = np.where(matrix[index,:] != 0)
            if len(edges[0]) == 0:
                continue

            edge_indeces = edges[0]
            for edge_index in edge_indeces:
                new_cost = cost + matrix[index,edge_index]
                if edge_index in visited:
                    if visited[edge_index] <= new_cost:
                        continue
                visited[edge_index] = new_cost
                queue.append({"index": edge_index, "cost": new_cost})
        

        for d in right_doors:
            if d in visited:
                print(f"Solution {door}->{d} with cost {visited[d]}")

    



            
