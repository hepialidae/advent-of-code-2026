# read the file
with open("dec7/dec7.txt", "r", encoding="utf-8") as file:
    puzzle = file.read().splitlines()

locations = {}

for line in puzzle:
    locations[line.split()[0]] = line # X : X is at 1, 2

def get_coords(point : str): # -> [int, int]
    words = locations[point].split()

    if "at" in words:
        return list(map(int, words[3].split(",")))
    elif "between" in words:
        coord1 = get_coords(words[3])
        coord2 = get_coords(words[5])
        return [int((coord1[0] + coord2[0]) // 2), int((coord1[1] + coord2[1]) // 2)]
    elif "from" in words:
        origin = get_coords(words[4])
        to_add = list(map(int, words[2].split(",")))
        return [origin[0] + to_add[0], origin[1] + to_add[1]]
    else:
        raise Exception("There's another case somehow")

print(get_coords("SHOVEL"))