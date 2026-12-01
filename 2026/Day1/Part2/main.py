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

min_stack = []
temp_stack = []
for id in ids.keys():
    value = ids[id]
    while min_stack and value < min_stack[-1][1]:
        temp_stack.append(min_stack.pop())
    if len(min_stack) < 3:
        min_stack.append((id, value))
    while temp_stack and len(min_stack) < 3:
        min_stack.append(temp_stack.pop())
    temp_stack = []

print(min_stack[0][0] * min_stack[1][0] * min_stack[2][0])