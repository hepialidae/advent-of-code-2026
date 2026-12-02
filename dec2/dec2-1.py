# read the file
with open("dec2/dec2.txt", "r", encoding="utf-8") as file:
    prog = file.read()

# roygbv
colors = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}

# defaults
distance = 0
current_color = "r"

for letter in prog:
    # no default value so it crashes and I can read the output
    new_color = colors.get(letter)
    old_color = colors.get(current_color)

    # no looping, e.g. r -> y
    if new_color > old_color: 
        distance += new_color - old_color
    elif new_color <= old_color: # looping
        distance += (len(colors.keys()) + new_color) - old_color
    else:
        print("how did we get here")
        break

    current_color = letter

print(distance)