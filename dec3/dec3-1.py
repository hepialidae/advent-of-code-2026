"""The algorithm first considers the size of the square, running through every possible square from length 1 to length
141. Then, it checks every grid for a tree, plots the size of the potential square, and the respective grids for a tree.
In hindsight, this is pretty inefficient."""

# read the file
with open("dec3/dec3.txt", "r", encoding="utf-8") as file:
    puzzle = file.read()

# split input into a 141x141 matrix
trees = [list(line) for line in puzzle.splitlines()]

squares = 0
for size in range(1, 141): # go by square size
    # check every grid
    for i in range(len(trees)):
        for j in range(len(trees[i])):
            # if a grid is a tree and the index is in range
            if trees[i][j] == "#" and i + size < 141 and j + size < 141:
                # check for square
                if trees[i + size][j] == "#" and trees[i][j + size] == "#" and trees[i + size][j + size] == "#":
                    squares += 1

print(squares)