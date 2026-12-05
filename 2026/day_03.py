file = open("input.txt", "r")
data = file.read().replace("#", "1").replace(".", "0").splitlines()
file.close()
R, C = len(data), len(data[0])

# Build data matrix with 0s and 1s (1 = tree)
matrix = []
for i in range(R):
    matrix.append([])
    for j in range(C):
        matrix[i].append(int(data[i][j]))

def matrix_cell_is_one(i, j):
    if i < 0 or j < 0: return False
    if i >= R or j >= C: return False
    return matrix[i][j] == 1

def check_normal_squares(i, j):
    squares_for_corner = 0
    max_side_length = min(R-i, C-j)
    for side_length in range(1, max_side_length):
        if not matrix_cell_is_one(i + side_length, j): continue
        if not matrix_cell_is_one(i, j + side_length): continue
        if not matrix_cell_is_one(i + side_length, j + side_length): continue
        squares_for_corner += 1
    return squares_for_corner

def check_rotated_squares(i, j):
    squares_for_corner = 0
    max_side_y, max_side_x = R - i, C - j
    for x_delta in range(1, max_side_x):
        for y_delta in range(1, max_side_y):
            if not matrix_cell_is_one(i + y_delta, j + x_delta): continue
            if not matrix_cell_is_one(i + y_delta + x_delta, j + x_delta - y_delta): continue
            if not matrix_cell_is_one(i + x_delta, j - y_delta): continue
            squares_for_corner += 1
    return squares_for_corner

squares, r_squares = 0, 0
for i in range(R-1):
    for j in range(C-1):
        if not matrix_cell_is_one(i, j): continue
        squares += check_normal_squares(i, j)
        r_squares += check_rotated_squares(i, j)
total_squares = squares + r_squares

print("Silver:",squares)
print("Gold:", total_squares)






