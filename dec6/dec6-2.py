import math
import random

# read the file
with open("dec6/dec6.txt", "r", encoding="utf-8") as file:
    puzzle = file.read().splitlines()

lights = {}
num_connectors = {}

# input everything into lights first
for line in puzzle:
    line_components = line.split("-")
    if "," in line_components[1]:
        temp_lst = line_components[1].split(",")
        new_set = set()
        for item in temp_lst:
            new_set.add(item)
        line_components[1] = new_set
    else:
        new_set = set()
        new_set.add(line_components[1])
        line_components[1] = new_set

    if lights.get(line_components[0], 999) == 999:
        lights[line_components[0]] = set()
        lights[line_components[0]].update(item for item in line_components[1])
    else:
        lights[line_components[0]].update(item for item in line_components[1])

# add connectors where they're needed
extra = {}
for key in lights.keys():
    for connection in lights[key]:
        try:
            lights[connection].add(key)
        except KeyError:
            if extra.get(connection, 0) == 0:
                extra[connection] = set()
            extra[connection].add(key)
lights.update(extra)

# sort them based on number of connectors
for key in lights.keys():
    num = len(lights[key])
    if num_connectors.get(num, 999) == 999:
        num_connectors[num] = set()
    num_connectors[num].add(key)

corners = list(num_connectors[2])

# make a dictionary to hold the distances between lights and the four corners
lengths = {}
for key in lights.keys():
    lengths[key] = []

# go by corner
for i in range(4):
    steps = 0

    # initialize sets
    visited = set()
    just_visited = set()
    visited.add(corners[i])
    just_visited.add(corners[i])

    lengths[corners[i]].append(0)

    while len(visited) < len(lights.keys()): # while not all lights have been visited
        temp_set = set() # holds just_visited values for next iteration
        steps += 1 # take a step

        for num in just_visited:
            connects = lights[num] # find the connecting lights
            for con in connects:
                if con not in visited:
                    temp_set.add(con)
                    lengths[con].append(steps) # append their distance from the corner to lengths
                visited.add(con)
        just_visited = temp_set

# create coordinate grid
grid_len = int(math.sqrt(len(lights.keys())))
grid = [[None for _ in range(grid_len)] for _ in range(grid_len)]
# grid:
#       r0 r1 r2
# c0 [ [l, l, l],
# c1   [l, l, l],
# c2   [l, l, l] ]
# to query the grid, grid[c][r] where c = column and r = row

# set down 2 adjacent corner lights
first_corner = corners[0]
grid[0][0] = first_corner
if lengths[first_corner][1] == grid_len - 1:
    grid[0][grid_len - 1] = corners[1] # coordinates for 41x41: (0, 40)
    chosen_corner_index = 1
elif lengths[first_corner][2] == grid_len - 1:
    grid[0][grid_len - 1] = corners[2]
    chosen_corner_index = 2
else: # should never happen
    raise Exception(f"No corner with distance {grid_len - 1} from first corner ({first_corner}).")

# math time!!
# distance_from_first_corner = row + column --- (1)
# distance_from_second_corner = (N - 1 - row) + column --- (2)
# (1) + (2):
# distance_from_first_corner + distance_from_second_corner = N - 1 + 2column
#                                                 -2column = N - 1 - (distance_from_first_corner + distance_from_second_corner)
#                                                   column = (1 - N + distance_from_first_corner + distance_from_second_corner) / 2
# sub into (1):
# row = distance_from_first_corner - column

for light, distances in lengths.items():
    if light != first_corner and light != corners[chosen_corner_index]: # if not first or second corners
        c = int((1 - grid_len + distances[0] + distances[chosen_corner_index]) // 2)
        r = distances[0] - c
        grid[c][r] = light

# functions for grids wowee
def find_light(light : str, input_grid : list):
    for i in range(len(input_grid)):
        if light in input_grid[i]:
            return (input_grid[i].index(light), i)

def reflect_horizontally(input_grid):
    input_len = len(input_grid)
    new_grid = [[None for _ in range(input_len)] for _ in range(input_len)]

    for c in range(input_len):
        for r in range(input_len):
            new_grid[c][input_len - 1 - r] = input_grid[c][r]

    return new_grid

def reflect_vertically(input_grid):
    input_len = len(input_grid)
    new_grid = [[None for _ in range(input_len)] for _ in range(input_len)]

    for c in range(input_len):
        for r in range(input_len):
            new_grid[input_len - 1 - c][r] = input_grid[c][r]

    return new_grid

def rotate(input_grid):
    return [list(row) for row in zip(*input_grid[::-1])]

def translate(value_hor : int, value_vert : int, input_coords : tuple):
    to_add = (value_hor, value_vert)
    return tuple(a + b for a, b in zip(input_coords, to_add))

# x, y
target_1 = (47, 30)
target_2 = (29, 59)
target_3 = (56, 35)

diff_1_2 = (target_2[0] - target_1[0], target_2[1] - target_1[1]) # (-18, 29)
diff_1_3 = (target_3[0] - target_1[0], target_3[1] - target_1[1]) # (9, 5)

for i in range(2): # horizontal reflect
    edit_grid = grid
    if (i == 1):
        edit_grid = reflect_horizontally(grid)
    for j in range(2): # vertical reflect
        if (j == 1):
            edit_grid = reflect_vertically(edit_grid)
        for k in range(4): # rotation
            edit_grid = rotate(edit_grid)

            p1 = find_light("1", edit_grid)
            p2 = find_light("2", edit_grid)
            p3 = find_light("3", edit_grid)
            
            if ((p2[0] - p1[0], p2[1] - p1[1]) == diff_1_2 and 
                (p3[0] - p1[0], p3[1] - p1[1]) == diff_1_3):
                    offset = (target_1[0] - p1[0], target_1[1] - p1[1])
                    print(translate(offset[0], offset[1], find_light("2026", edit_grid)))