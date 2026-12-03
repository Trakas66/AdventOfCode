filename = "../input.txt"

with open(filename, "r") as file:
    grid = file.readlines()

bottom = len(grid)-1
right = len(grid[0])-1
total = 0
for i, line in enumerate(grid):
    max_side = bottom - i
    for j, char in enumerate(line):
        max_down = j
        if char == '.':
            continue
        k = j+1
        while k <= right and k-j <= max_side:
            l = 0
            while l+i <= bottom and l <= max_down and l+k-j <= max_side:
                if grid[i+l][k] == '#':
                    if grid[i+l+k-j][k-l] == '#':
                        if grid[i+k-j][j-l] == '#':
                            total += 1
                l += 1
            k += 1

print(total)