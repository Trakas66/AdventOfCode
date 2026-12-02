filename = '../input.txt'

with open(filename, "r") as file:
    program = file.read()

pos = {
    'r':0,
    'o':1,
    'y':2,
    'g':3,
    'b':4,
    'v':5
}

dist = 0
cur = 0
for char in program:
    new_pos = pos[char]
    if new_pos == cur:
        dist += 6
    elif new_pos > cur:
        dist += new_pos - cur
        cur = new_pos
    else:
        dist += 6 - cur + new_pos
        cur = new_pos

print(dist)