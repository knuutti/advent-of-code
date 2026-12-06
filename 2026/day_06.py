# Day 6: The Day of Spaghetti
# will try to clean up later xD
# my initial code for Part 1 was really bad, had to
# rewrite everything for Part 2

# Lot of bugs today, some noteworthy being me assuming list
# remains the same when I pass it to function and process
# it there. It does not. :D

def load_data(fname = "input.txt"):
    with open(fname, "r") as file:
        data = file.read().splitlines()

    nodes = {}
    for line in data:
        values = line.split("-")
        origin = int(values[0])

        if origin not in nodes: nodes[origin] = []
        for node in values[1].split(","):
            target_node = int(node)
            
            nodes[origin].append(target_node)
            if target_node not in nodes: 
                nodes[target_node] = [origin]
            else:
                nodes[target_node].append(origin)
    
    return nodes

class LAYER:
    def __init__(self, layer_order):
        self.layer_order = layer_order
        self.corner_ids = []
        self.edges_ordered = []
        self.next_corner_ids = {}

    def process_edges(self, nodes, starting_corner_id):
        curr = starting_corner_id
        self.corner_ids.append(curr)
        self.edges_ordered.append(curr)

        seen_ids = {curr: True}
        prev_inner_node = None
        while True:
            prev = curr
            for edge in nodes[curr]:
                if edge not in seen_ids :
                    neighbor_count = len(nodes[edge])
                    if 3 == neighbor_count:
                        seen_ids[edge] = True
                        curr = edge
                        self.edges_ordered.append(edge)
                        if prev in self.corner_ids:
                            for inner_edge in nodes[edge]:
                                if len(nodes[inner_edge]) == 4:
                                    self.next_corner_ids[prev] = inner_edge
                                    break
                        break
                    elif 2 == neighbor_count:
                        seen_ids[edge] = True
                        curr = edge
                        self.corner_ids.append(edge)
                        self.next_corner_ids[edge] = prev_inner_node
                        self.edges_ordered.append(edge)
                        break
            if curr == prev: break

def change_orientation(point_og, flip_x, flip_y, rotations):
    point = list(point_og)

    if flip_x: point[1]*=-1
    if flip_y: point[0]*=-1
    for _ in range(rotations):
        point[0], point[1] = -1*point[1],point[0]
    return point

def find_orientation(old, new, target = None):
    N = len(old)
    old_copy = list(old)
    for flip_x in [False, True]:
        for flip_y in [False, True]:
            for rotations in range(1,4):
                temp = list(old_copy)
                #print(temp)
                diffs = {}
                new_temp = []
                for i in range(N):
                    new_temp.append([0,0])
                    #print(temp[i], "becomes", end=" ")
                    new_temp[i] = change_orientation(temp[i], flip_x, flip_y, rotations)
                    #print(temp[i], new[i])
                    diffs[(new_temp[i][0]-new[i][0], new_temp[i][1]-new[i][1])] = True
                if len(diffs) == 1: 
                    diff = list(diffs)[0]
                    new_val = change_orientation(list(target), flip_x, flip_y, rotations)
                    print("Gold: " + str(new_val[0]-diff[0]) + "," + str(new_val[1]-diff[1]))
                    return


if __name__ == "__main__":
    nodes = load_data("input.txt")

    # Finding corner to start with
    for id in nodes:
        if len(nodes[id]) == 2:
            starting_node = id
            break

    layer_id = 1
    layers = []

    while len(nodes) > 1:
        layer = LAYER(layer_id)
        layer.process_edges(nodes, starting_node)

        for node in nodes.copy():
            if node in layer.edges_ordered:
                del nodes[node]
                for cp_node in nodes:
                    if node in nodes[cp_node]:
                        nodes[cp_node].remove(node)

        layer_id += 1
        layers.append(layer)

        starting_node = layer.next_corner_ids[starting_node]

    last_node = list(nodes)
    print("Silver:", last_node[0])

    last_layer = LAYER(layer_id)
    last_layer.corner_ids = last_node
    last_layer.edges_ordered = last_node
    layers.append(last_layer)

    prev_next_corners = layers[0].next_corner_ids
    prev_corners = layers[0].corner_ids
    for j,layer in enumerate(layers[1:-1]):
        for i in range(4):
            if layer.corner_ids[i] != prev_next_corners[prev_corners[i]]: 
                # Wrong order
                temp = layers[j+1].edges_ordered[1:]
                temp.reverse()
                layers[j+1].edges_ordered[1:] = temp
                layers[j+1].edges_ordered[1:].reverse()

                temp = layers[j+1].corner_ids[1:]
                temp.reverse()
                layers[j+1].corner_ids[1:] = temp
                break
        prev_next_corners = layer.next_corner_ids
        prev_corners = layer.corner_ids

    coordinates = {}
    for i, layer in enumerate(layers):
        curr_coordinate = [i,i]
        corners_found = 0
        for edge in layer.edges_ordered:
            coordinates[edge] = curr_coordinate.copy()
            
            if edge in layer.corner_ids: 
                corners_found += 1

            if corners_found < 2: curr_coordinate[0] += 1
            elif corners_found < 3: curr_coordinate[1] += 1
            elif corners_found < 4: curr_coordinate[0] -= 1
            else: curr_coordinate[1] -= 1

    old_coords = []
    for i in range(1,4):
        old_coords.append(coordinates[i])
    new_coods = [
        [47,30],
        [29,59],
        [56,35]
    ]

    find_orientation(old_coords, new_coods, coordinates[2026])

    # nodes = load_data("input.txt")
    # for id in coordinates:
    #     coords = coordinates[id]
    #     nbr_coords = [[coords[0]-1,coords[1]],
    #                    [coords[0]+1,coords[1]],
    #                    [coords[0],coords[1]+1],
    #                    [coords[0],coords[1]-1]]
    #     for node in nodes[id]:
    #         if coordinates[node] not in nbr_coords: 
    #             print("WTF??")
    #             print(node, coordinates[node], id, coordinates[id])

    # # Tarkistus





        


    