"""A large improvement on the algorithm in Part 1. For every tree in the grid, the distance between every tree underneath
and to the right of that tree is calculated, then the square is plotted and grids checked for trees."""

# read the file
with open("dec3/dec3.txt", "r", encoding="utf-8") as file:
    puzzle = file.read()

# split input into a 141x141 matrix
trees = [list(line) for line in puzzle.splitlines()]

squares = 0
# find every tree
for i in range(len(trees)): # vertical
    for j in range(len(trees[i])): # horizontal

        if trees[i][j] == "#":
            # find every tree underneath first tree
            for k in range(i, len(trees)): # vertical 
                for l in range(j + 1, len(trees[i])): # horizontal
                    if trees[k][l] == "#":
                        # calculate distance from first tree to second tree
                        vert = k - i
                        hor = l - j
                        existing_coords = [(i, j), (k, l)] # save existing trees to ensure duplicates don't happen
                        if hor > 0 or vert > 0: # protects against duplicates
                            # ensures indexes aren't out of bounds
                            if 0 <= k + hor < len(trees) and 0 <= l - vert < len(trees[i]) and 0 <= i + hor < len(trees) and 0 <= j - vert < len(trees[i]):
                                if trees[k + hor][l - vert] == "#" and trees[i + hor][j - vert] == "#":
                                    if (k + hor, l - vert) not in existing_coords and (i + hor, j - vert) not in existing_coords:
                                        squares += 1

print(squares)