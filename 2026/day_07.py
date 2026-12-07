# Imagine using symbolic libraries for Gaussing

# Current solution very slow (+1 minute for the .rref()),
# but it works...

import numpy as np
import sympy as sp

with open("input.txt", "r") as file:
    data = file.read().splitlines()

def get_variable_indeces(data):
    variable_indeces = {}
    curr_index = 0
    for line in data:
        temp = line.split()
        if temp[0] not in variable_indeces:
            variable_indeces[temp[0]] = curr_index
            curr_index += 1
        if "from" in line:
            if temp[4] not in variable_indeces:
                variable_indeces[temp[4]] = curr_index
                curr_index += 1
        if "between" in line:
            if temp[3] not in variable_indeces:
                variable_indeces[temp[3]] = curr_index
                curr_index += 1
            if temp[5] not in variable_indeces:
                    variable_indeces[temp[5]] = curr_index
                    curr_index += 1
    return variable_indeces

def get_solution(data, variable_indeces):
    N = len(variable_indeces)
    R = len(data)
    Ax = np.zeros((N,N))
    bx = np.zeros((N,1))
    Ay = np.zeros((N,N))
    by = np.zeros((N,1))

    for i,line in enumerate(data):
        temp = line.split()
        root_index = variable_indeces[temp[0]]
        if "at" in line:
            values = [int(x) for x in temp[3].split(",")]
            Ax[i,root_index], Ay[i,root_index] = 1, 1
            bx[i], by[i] = values
        elif "from" in line:
            target_index = variable_indeces[temp[4]]
            values = [int(x) for x in temp[2].split(",")]
            Ax[i,root_index], Ay[i,root_index] = 1, 1
            Ax[i,target_index], Ay[i,target_index] = -1, -1
            bx[i], by[i] = values
        elif "between" in line:
            target_index_1 = variable_indeces[temp[3]]
            target_index_2 = variable_indeces[temp[5]]
            Ax[i,root_index], Ay[i,root_index] = 2, 2
            Ax[i,target_index_1], Ay[i,target_index_1] = -1, -1
            Ax[i,target_index_2], Ay[i,target_index_2] = -1, -1

    shovel_id = variable_indeces["SHOVEL"]
    x_id = variable_indeces["X"]
    sol_x = np.matrix(sp.Matrix(np.hstack([Ax, bx])).rref(normalize_last=False)[0])
    sol_y = np.matrix(sp.Matrix(np.hstack([Ay, by])).rref(normalize_last=False)[0])

    for i in range(np.shape(sol_x)[0]):
        if np.sum(sol_x[i,:-1]) == 1 and sol_x[i,shovel_id] == 1:
            row = i
            break

    print(f"Silver: {round(sol_x[row,-1])},{round(sol_y[row,-1])}")
    
    for i in range(np.shape(sol_x)[0]):
        if np.sum(sol_x[i,:-1]) == 1 and sol_x[i,x_id] == 1:
            row = i
            break

    print(f"Gold: {round(sol_x[row,-1])},{round(sol_y[row,-1])}")

    





variable_indeces = get_variable_indeces(data)
get_solution(data, variable_indeces)



