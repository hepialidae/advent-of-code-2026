def find_distance(old_letter, new_letter):
    colors = {
        "r" : 0,
        "o" : 1,
        "y" : 2,
        "g" : 3,
        "b" : 4,
        "v" : 5
    }

    new_color = colors.get(new_letter)
    old_color = colors.get(old_letter)

    if new_color > old_color: 
        return new_color - old_color
    elif new_color <= old_color:
        return (len(colors.keys()) + new_color) - old_color
    else:
        return 0

# read the file
with open("dec2/dec2.txt", "r", encoding="utf-8") as file:
    prog = file.read()

programs = {} # stores how many times each program (letter) occurs
for letter in prog:
    programs[letter] = programs.get(letter, 0) + 1

# re-order the program
current_letter = "r"
furthest_letter = None
new_prog = ""

for i in range(len(programs.keys())):
    # set furthest_letter based on current state of programs
    for key in programs.keys():
        if furthest_letter == None:
            furthest_letter = key
        elif find_distance(current_letter, key) > find_distance(current_letter, furthest_letter):
            furthest_letter = key

    new_prog += (furthest_letter * programs.get(furthest_letter)) # default should be 0 but crashing will let me know
    del programs[furthest_letter]

    # reset the state of the loop
    current_letter = furthest_letter
    furthest_letter = None

# find the distance of new_prog using the find_distance function
distance = 0
current_color = "r"

for color in new_prog:
    distance += find_distance(current_color, color)

    current_color = color

print(distance)