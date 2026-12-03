filename = "../input.txt"

with open(filename, "r") as file:
    grid = file.readlines()

bottom = len(grid)-1
right = len(grid[0])-1
total = 0
for i, line in enumerate(grid):
    max_side = bottom - i
    for j, char in enumerate(line):
        if char == '.':
            continue
        k = j+1
        while k <= right and k-j <= max_side:
            if line[k] == '#':
                if grid[i+k-j][j] == '#' and grid[i+k-j][k] == '#':
                    total += 1
            k += 1

print(total)