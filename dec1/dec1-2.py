from heapq import nsmallest

# get the file and read the contents
with open("dec1/dec1.txt", "r", encoding="utf-8") as file:
    input = file.read()

# make everything an int
ids = map(int, input.split(f"\n"))

# map everything into a dictionary
id_dict = {}
for id in ids:
    if (id in id_dict.keys()):
        id_dict[id] += 1
    else:
        id_dict[id] = 1;

# find the smallest numbers
smallest = nsmallest(3, id_dict, key=id_dict.get)

# multiply everyting together
output = 1
for num in smallest:
    output *= num

# yay!
print(output)