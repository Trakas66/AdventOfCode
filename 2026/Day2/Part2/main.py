filename = '../input.txt'

with open(filename, "r") as file:
    program = file.read()

count = {
    'r':0,
    'o':0,
    'y':0,
    'g':0,
    'b':0,
    'v':0
}

for char in program:
    count[char] += 1

counts = [count['r'], count['v'], count['b'], count['g'], count['y'], count['o']]
dist = counts[0]*6
prev = 0
for i in range(1, 6):
    if counts[i] == 0:
        continue
    dist += 6 - i + prev
    dist += (counts[i]-1)*6
    prev = i

print(dist)