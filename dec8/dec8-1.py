# read the file
with open("dec8/dec8.txt", "r", encoding="utf-8") as file:
    puzzle = file.read().splitlines()

password = puzzle[0].split()[1]
password_start = int(puzzle[1].split()[2])
password_len = int(puzzle[2].split()[2])

n = 1
while len(password) < (password_start + password_len):
    # get letters
    start_index = n - 1
    end_index = start_index + n
    letters = password[start_index:end_index] # in python, end_index is exclusive!

    # reverse the letters
    letters = letters[::-1]

    # add the letters to the password
    password += letters

    n += 1

print(password[password_start-1:password_start-1+password_len])