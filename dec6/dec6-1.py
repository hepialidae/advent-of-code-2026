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
        lights[line_components[0]] = line_components[1]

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
    visited.add(list(num_connectors[2])[i])
    just_visited.add(list(num_connectors[2])[i])

    lengths[list(num_connectors[2])[i]].append(0)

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

# find the light with the smallest gap between the maximum and minimum corner distances
for key in lengths.keys():
    if max(lengths[key]) - min(lengths[key]) <= 1:
        print(key)