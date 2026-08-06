fname = "day11.txt"
file = open(fname, 'r')
data = file.read().splitlines()
file.close()

devices = {}

for row in data:
    entries = row.split()
    source = entries[0][:-1]
    devices[source] = entries[1:]

start_device = "svr"
out_device = "out"

devices_in_path = {}
paths_from_device = {}

def find_paths(device, devices_in_path):
    paths_from_device[device] = 0
    for output in devices[device]:
        if output == out_device: paths_from_device[device] += 1
        else:
            if output in paths_from_device:
                paths_from_device[device] += paths_from_device[output]
            else:
                if output not in devices_in_path:
                    devices_in_path[device] = True
                    paths_from_device[device] += find_paths(output, devices_in_path)

    return paths_from_device[device]

paths_from_device[start_device] = find_paths(start_device, {})

print("Silver:", paths_from_device[start_device])


## PART 2

devices = {}

for row in data:
    entries = row.split()
    source = entries[0][:-1]
    devices[source] = entries[1:]

start_device = "svr"
out_device = "out"

devices_in_path = {}
paths_from_device = {}

def find_paths(device, devices_in_path, dac, fft):
    paths_from_device[device] = 0
    for output in devices[device]:
        if output == out_device: 
            paths_from_device[device] += 1
        else:
            if output not in devices_in_path:
                devices_in_path[device] = True
                paths_from_device[device] += find_paths(output, devices_in_path.copy())
    return paths_from_device[device]

paths_from_device[start_device] = find_paths(start_device, {}, 0, 0)

print("Gold:", paths_from_device[start_device])