from enum import Enum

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
        self.robot_simultaneous_path_lenght_to_shelters = None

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
        self.find_paths_to_shelter(robots_only=True)
        self.find_robot_paths_to_shelter()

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

    def get_neighbours(self, loc):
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
                neigbours = self.get_neighbours(curr)
                for n in neigbours:
                    if n in self.shelters:
                        # Shelter found, we can stop
                        self.valid_path_distances_to_shelter[location] = curr_path_length + 1
                        stop_flag = True
                        break
                    if n in self.valid_paths:
                        if n not in visited:
                            # Valid new path, add to queue
                            queue.append((n, curr_path_length + 1))
                queue.pop(0)
                if stop_flag: break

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
for r in regions:
    result *= sum(r.robot_path_lengths_to_shelter)
    if r.robot_simultaneous_path_lenght_to_shelters:
        print(len(r.best_solution))


print("Silver:", result)