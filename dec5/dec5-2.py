"""Originally, I considered using a brute force method where I'd run through known numbers 10 times. 
The solution wasn't satisfying enough for me, though. In the end, I settled on checking that the length of the set
changed."""

# functions!!
def oct(num : int):
    if num <= 0:
        return 0
    else:
        n = num
        remainders = []
        while n > 0:
            rem = int(n % 8)
            remainders.append(rem)
            n = (n - rem) / 8

        remainders = list(map(str, remainders))
        output = ""
        while remainders:
            output += remainders.pop()

        if len(str(output)) > 4:
            return num
        else:
            return int(output)

def bksp(num : int):
    if num <= 9:
        return 0
    else:
        digits = list(str(num))
        digits.pop()
        return int("".join(digits))

def replace(num : int, digit_in : int, digit_out : int):
    digits = list(str(num))

    for i in range(len(digits)):
        if digits[i] == str(digit_in):
            digits[i] = str(digit_out)

    return int("".join(digits))

def add(num : int, to_add : int):
    output = num * 10 + to_add
    if len(str(output)) > 4:
        return num
    else: 
        return output

def multiply(num : int, to_mul : int):
    output = int(num * to_mul)
    if len(str(output)) > 4:
        return num
    else: 
        return output

def divide(num : int, to_div : int):
    return int(num // to_div)

# read the file
with open("dec5/dec5.txt", "r", encoding="utf-8") as file:
    puzzle = file.read()

# add all the buttons in dec5.txt to the buttons list
buttons = []
puzzle = puzzle.strip().split(" ")

for btn in puzzle:
    if btn == "[oct]":
        buttons.append(oct)
    elif btn == "[bksp]":
        buttons.append(bksp)
    elif "->" in btn:
        buttons.append(lambda x, b1=int(btn[1]), b4=int(btn[4]) : replace(x, b1, b4))
    elif "*" in btn:
        buttons.append(lambda x, b2=int(btn[2]) : multiply(x, b2))
    elif "/" in btn:
        buttons.append(lambda x, b2=int(btn[2]) : divide(x, b2))
    else:
        buttons.append(lambda x, b1=int(btn[1]) : add(x, b1))

# create a set of known numbers
known = set()
known.add(0)

# use buttons on every known number until no new numbers can be found
no_new_numbers = 0
while no_new_numbers < 2:
    old_len = len(known)

    for button in buttons:
        to_add = set()
        for num in known:
            to_add.add(button(num))
        known = known | to_add

    if len(known) == old_len:
        no_new_numbers += 1
    else:
        no_new_numbers = 0

print(sum(known))