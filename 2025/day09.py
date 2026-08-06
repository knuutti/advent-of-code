import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("day09.csv", header=None).to_numpy()

N,_ = np.shape(data)

areas = {}

for i in range(N-1):
    for j in range(i+1,N):
        areas[(i,j)] = abs(data[i,0]-data[j,0]+1) * abs(data[i,1]-data[j,1]+1)

print("Silver:", areas[sorted(areas, key=lambda x: areas[x])[-1]])

# plan for part 2: remove those pairs whose area goes outside the filled area, then repeat the same

def get_path(path, start, end):
    if start[0] == end[0]:
        if start[1] > end[1]:
            for y in range(end[1]+1, start[1]+1):
                path.append([start[0], y])
        else:
            for y in range(start[1], end[1]):
                path.append([start[0], y])
    else:
        if start[0] > end[0]:
            for x in range(end[0]+1, start[0]+1):
                path.append([x, start[1]])
        else:
            for x in range(start[0],end[0]):
                path.append([x, start[1]])
    return path


path = []
curr = data[0,:]
for i in range(N-1):
    start, end = curr, data[i+1,:]
    path = get_path(path, start, end)
    curr = data[i+1,:]
path = get_path(path, curr, data[0,:])

path = np.array(path)

for a in areas:
    p1, p2 = data[a[0]], data[a[1]]
    x_limits = (min(p1[0], p2[0]), max(p1[0], p2[0]))
    y_limits = (min(p1[1], p2[1]), max(p1[1], p2[1]))
    if (len(path[np.where(path[x_limits[0]:x_limits[1]+1,y_limits[0]:y_limits[1]+1])])) > 0