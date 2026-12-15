from enum import Enum
from math import sqrt
from collections import defaultdict

class DIR(Enum):
    LEFT = 1
    RIGHT = 2
    DOWN = 3
    UP = 4

class REGION:
    def __init__(self, data):
        self.data = data

        self.cols = None
        self.rows = None
        self.valid_paths = {}
        self.valid_path_distances_to_shelter = {}
        self.robots = []
        self.shelters = []

        self.visited = {}
        self.best_solution = None

        self.robot_path_lengths_to_shelter = []
        self.shortest_simultaneous_paths = None

        self.instruction_to_dir = {
            "R": DIR.RIGHT,
            "D": DIR.DOWN,
            "U": DIR.UP,
            "L": DIR.LEFT
        }

        self.dir_to_instruction = {
            DIR.RIGHT: "R",
            DIR.DOWN: "D",
            DIR.UP: "U",
            DIR.LEFT: "L"
        }

        self.opposite_dir = {
            DIR.RIGHT: DIR.LEFT,
            DIR.DOWN: DIR.UP,
            DIR.UP: DIR.DOWN,
            DIR.LEFT: DIR.RIGHT
        }

        self.directions = [DIR.LEFT, DIR.RIGHT, DIR.UP, DIR.DOWN]

        self.get_dimensions()
        self.analyse_data()
        self.find_paths_to_shelter()
        self.find_robot_paths_to_shelter()
        self.shortest_simultaneous_paths = self.find_shortest_simultaneous_paths()

    def get_heuristic(self, locations):
        dist = 0
        for i in range(len(locations)):
            valid_dis = self.valid_path_distances_to_shelter[locations[i]]
            if valid_dis > dist:
                dist = valid_dis
        return dist

    def get_path_cost(self, instructions):
        return len(instructions)

    def get_dimensions(self):
        self.cols = len(self.data[0])
        self.rows = len(self.data)

    def analyse_data(self):
        for i in range(self.rows):
            for j in range(self.cols):
                if self.data[i][j] in [".", "@", "S"]:
                    self.valid_paths[(i,j)] = self.data[i][j]
        self.robots = list(filter(lambda x: self.valid_paths[x] == "@", self.valid_paths))
        self.shelters = list(filter(lambda x: self.valid_paths[x] == "S", self.valid_paths))

    def get_neighbors(self, loc):
        return [
            (loc[0]-1, loc[1]),
            (loc[0]+1, loc[1]),
            (loc[0], loc[1]-1),
            (loc[0], loc[1]+1)
        ]

    def find_robot_paths_to_shelter(self):
        for robot in self.robots:
            self.robot_path_lengths_to_shelter.append(self.valid_path_distances_to_shelter[robot])

    def find_paths_to_shelter(self, robots_only = False):
        shelter_order = []
        if robots_only:
            locations = self.robots
        else:
            locations = self.valid_paths
        for location in locations:
            if location in self.shelters:
                self.valid_path_distances_to_shelter[location] = 0
                continue
            queue = [(location, 0)]
            visited = {}
            stop_flag = False

            while len(queue) > 0:
                curr = queue[0][0]
                visited[curr] = True
                curr_path_length = queue[0][1] 
                neigbours = self.get_neighbors(curr)
                for n in neigbours:
                    if n in self.shelters:
                        # Shelter found, we can stop
                        if location in self.robots:
                            shelter_order.append(self.shelters.index(n))
                        self.valid_path_distances_to_shelter[location] = curr_path_length + 1
                        stop_flag = True
                        break
                    if n in self.valid_paths:
                        if n not in visited:
                            # Valid new path, add to queue
                            queue.append((n, curr_path_length + 1))
                queue.pop(0)
                if stop_flag: break
        
        # Make sure shelter order matches robots
        new_shelters = []
        for index in shelter_order:
            new_shelters.append(self.shelters[index])
        self.shelters = new_shelters

    def move_robots(self, locations, direction):
        new_locations = []
        for robot in locations:
            if direction == DIR.LEFT and (robot[0], robot[1]-1) in self.valid_paths:
                new_locations.append((robot[0], robot[1]-1))
                continue
            if direction == DIR.RIGHT and (robot[0], robot[1]+1) in self.valid_paths:
                new_locations.append((robot[0], robot[1]+1))
                continue
            if direction == DIR.UP and (robot[0]-1, robot[1]) in self.valid_paths:
                new_locations.append((robot[0]-1, robot[1]))
                continue
            if direction == DIR.DOWN and (robot[0]+1, robot[1]) in self.valid_paths:
                new_locations.append((robot[0]+1, robot[1]))
                continue
            
            new_locations.append(robot)
        return tuple(new_locations)

    def get_cost(self, instructions, locations):
        return self.get_path_cost(instructions) + self.get_heuristic(locations)

    def check_solution(self, locations):
        for loc in locations:
            if loc not in self.shelters:
                return False
        return True

    def reconstruct_path(self, came_from, current):
        total_path = [current]
        while current in came_from:
            current = came_from[current]
            total_path.insert(0, current)
        return total_path

    def find_shortest_simultaneous_paths(self):
        open_set = [self.robots]

        came_from = {}
        
        g_score = defaultdict(lambda: 100000000)
        g_score[tuple(self.robots)] = 0

        f_score = defaultdict(lambda: 100000000)
        f_score[tuple(self.robots)] = self.get_heuristic(self.robots)

        while len(open_set) > 0:

            min_cost, min_index = None, None
            for i in range(len(open_set)):
                val = f_score[tuple(open_set[i])]
                if not min_cost:
                    min_cost = val
                    min_index = i
                else: 
                    if val < min_cost:
                        min_cost = val
                        min_index = i
            current = open_set.pop(min_index)

            if self.check_solution(current):
                return self.reconstruct_path(came_from, tuple(current))

            for dir in self.directions:
                neighbor = self.move_robots(current, dir)
                tentative_g_score = g_score[tuple(current)] + 1
                if tentative_g_score < g_score[neighbor]:
                    came_from[tuple(neighbor)] = tuple(current)
                    g_score[tuple(neighbor)] = tentative_g_score
                    f_score[tuple(neighbor)] = tentative_g_score + self.get_heuristic(neighbor)
                    if neighbor not in open_set:
                        open_set.append(neighbor)

        return False

def get_regions(data):
    curr_region_start_index = 0
    regions = []
    for i in range(len(data)):
        if 0 == len(data[i]):
            regions.append(REGION(data.copy()[curr_region_start_index:i]))
            curr_region_start_index = i+1
    regions.append(REGION(data.copy()[curr_region_start_index:]))
    return regions
            
with open("input.txt", "r") as file:
    data = file.read().splitlines()

regions = get_regions(data)

result = 1
gold = 1
for r in regions:
    result *= sum(r.robot_path_lengths_to_shelter)
    gold *= (len(r.shortest_simultaneous_paths)-1)


print("Silver:", result)
print("Gold:", gold)