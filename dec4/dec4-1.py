"""To figure out the barcode:
First, eliminate the barcodes that can be printed with one instruction. Then, separate the characters in the barcode into
groups of two, and stack them on top of each other. If every letter in one column matches or is "?", the column is 
validated. If every column works, the number of instructions needed to print the barcode is 2. Otherwise, increase the
number of columns and repeat."""

from itertools import batched

# read the file
with open("dec4/dec4.txt", "r", encoding="utf-8") as file:
    puzzle = file.read()

barcodes = puzzle.splitlines()

instructions = 0
for barcode in barcodes:
    chars = list(barcode)

    # count every single character in chars and log them in chars_present
    chars_present = {}
    for char in chars:
        chars_present[char] = chars_present.get(char, 0) + 1

    if (len(chars_present.keys()) == 2 and "?" in chars_present.keys()) or len(chars_present.keys()) == 1:
        instructions += 1
    else:
        should_break_outer = False
        for row_size in range(2, len(chars) + 1):
            # splits the barcodes into rows and columns, e.g. ("?", "r"), ("o", "?") == "or"
            splits = list(batched(chars, row_size)) # to-do: rewrite this myself!

            # stores the value of each column
            columns = {}

            should_break_inner = False;
            for i in range(len(splits)):
                for j in range(row_size):
                    if columns.get(j, "?") == "?": # if the assigned value of the column is empty/unknown, assign self
                        try:
                            columns[j] = splits[i][j]
                        except IndexError:
                            pass
                    else:
                        try: 
                            # check if the column value matches, if not, switch to new row_value
                            if splits[i][j] != columns.get(j) and splits[i][j] != "?":
                                should_break_inner = True
                                break
                        except IndexError:
                            pass
                    
                if should_break_inner:
                    break

                if i == len(splits) - 1 and not should_break_inner: # if i is on the last iteration and hasn't been cancelled
                    instructions += row_size
                    should_break_outer = True
                    break

            if should_break_outer:
                break


print(instructions)