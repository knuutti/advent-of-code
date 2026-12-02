file = open("2026/input.txt", "r")
program = file.readline()

pattern = "roygbv"
pattern_length = len(pattern)

locations = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
counts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}

start_idx = 0
curr_idx = start_idx
total_dist = 0
for target in program:
    counts[target] += 1
    target_loc = locations[target]
    distance = target_loc - curr_idx
    if distance <= 0:
        distance += pattern_length
    curr_idx += distance
    curr_idx %= pattern_length
    total_dist += distance
print("Silver:", total_dist)

# Assumption: there is one of each color in the program
max_distance = pattern_length + (pattern_length - 1) ** 2
for i in range(0, -6, -1):
    max_distance += (counts[pattern[i]]-1) * pattern_length

print("Gold:", max_distance)
    

# curr_idx = 0
# curr_color = pattern[curr_idx]
# max_dist = 0
# temp = 0
# colors_processed = []
# while len(colors_processed) < pattern_length:
#     if curr_color in colors_processed:
#         print("moving, currently at", curr_color)
#         temp = pattern_length
#         while curr_color in colors_processed:
#             curr_idx = (curr_idx - 1) % pattern_length
#             curr_color = pattern[curr_idx]
#             temp -= 1
#         max_dist += temp
#     max_dist += counts[curr_color] * pattern_length
#     colors_processed.append(curr_color)

# print(max_dist)

