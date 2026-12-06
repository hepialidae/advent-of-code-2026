"""This solution uses a simple Breadth-First-Search algorithm, where each button is pressed once with the input 0, then
this is repeated on the outputs until three distinct sets are created, with the outputs of the first, second, and third
button presses. At the end, the three sets are combined and any non-unique elements discarded, then summed for the final
result."""

# functions!!
def oct(num : int):
    if num <= 0:
        return 0
    else:
        remainders = []
        while num > 0:
            rem = int(num % 8)
            remainders.append(rem)
            num = (num - rem) / 8

        remainders = list(map(str, remainders))
        output = ""
        while remainders:
            output += remainders.pop()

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
    return num * 10 + to_add

def multiply(num : int, to_mul : int):
    return int(num * to_mul)

def divide(num : int, to_div : int):
    return int(num // to_div)

# read the file
with open("dec5/dec5.txt", "r", encoding="utf-8") as file:
    puzzle = file.read()

# add all the buttons in dec5.txt to the buttons list
buttons = []
puzzle = puzzle.split(" ")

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

one_press = set()
two_press = set()
three_press = set()

# press one button
for button in buttons:
    one_press.add(button(0))

# press two buttons
for num in one_press:
    for button in buttons:
        two_press.add(button(num))

# press three buttons
for num in two_press:
    for button in buttons:
        three_press.add(button(num))

# add all the unique elements in the three sets to one set
total = one_press | two_press | three_press

# sum the combined set!
print(sum(total))