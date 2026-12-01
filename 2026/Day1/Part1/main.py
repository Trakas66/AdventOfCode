filename = "../input.txt"

with open(filename, "r") as file:
    input = file.readlines()

ids = {}
for line in input:
    id = int(line)
    if id in ids:
        ids[id] += 1
    else:
        ids[id] = 1

max_stack = []
temp_stack = []
for id in ids.keys():
    value = ids[id]
    while max_stack and value > max_stack[-1][1]:
        temp_stack.append(max_stack.pop())
    if len(max_stack) < 3:
        max_stack.append((id, value))
    while temp_stack and len(max_stack) < 3:
        max_stack.append(temp_stack.pop())
    temp_stack = []

print(max_stack[0][0] * max_stack[1][0] * max_stack[2][0])